#!/usr/bin/env python3
"""When an application has to wait: what coroutines change once a request waits for something slow.

Five experiments, on one vCPU, with the database a millisecond away:

  external   every request calls another service first, which takes 100 ms to 2 s; 400 users, who give up after 10 s
  users      the same with a service that takes 2 s and more and more users, until a runner cannot carry them
  isolation  a steady stream of visitors who need the database alone, beside 20 requests a second that call another
             service: while that answers in 20 ms, and while it takes 3 s
  report     a page made from five database queries of 100 ms: one after the other, or at once
  pool       how many database connections a coroutine worker needs: 40 users share 4 to 50 of them

Blocking runners have 8, 32 and 128 workers, PHP-FPM 256 as well, and coroutine runners one.
"""

import argparse
import importlib.util
import json
import os
import pathlib
import resource
import statistics
import subprocess
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'k6' / file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


sweep = load('benchmark_workers', 'run-workers.py')
multicpu, ci, labels, charts = sweep.multicpu, sweep.ci, sweep.labels, sweep.charts
RESULTS = ROOT / 'results/waiting'
FAMILIES = {
    'symfony': ('Symfony', ['symfony-swoole-bundle', 'symfony-swoole-bundle-blocking', 'symfony-frankenphp', 'symfony-fpm']),
    'laravel': ('Laravel', ['laravel-nitromethane', 'laravel-swoole', 'laravel']),
}
WORKERS = {'blocking': (8, 32, 128), 'coroutines': (1,)}


def worker_counts(variant):
    # PHP-FPM is what most PHP applications run on, so it gets the most workers.
    return (8, 32, 128, 256) if variant == 'symfony-fpm' else WORKERS[sweep.RUNNERS[variant][1]]


EXTERNAL_MS, EXTERNAL_USERS, GIVE_UP_S = (100, 500, 1000, 2000), 400, 10
USERS, USERS_MS = (400, 1000, 2000, 3000, 5000), 2000
# A runner carries its users while no request fails and half of them wait at most this much longer than the service.
CARRIED_EXTRA_MS = 500
SLOW_RATE, SLOW_MS = 20, {'fast': 20, 'slow': 3000}
VISITORS = {'symfony': 300, 'laravel': 60}
REPORT_MS, REPORT_USERS = 100, (1, 20)
POOLS = (4, 8, 16, 50)
# What a coroutine worker may do at once here: enough requests for every user, over few database connections.
CONCURRENCY, CONNECTIONS = 1000, 20
DATABASE_US = 1000


def start_zrk(binary, variant, port, path, seconds, connections, output, rate=None):
    command = ['taskset', '-c', multicpu.GENERATOR_CPU, binary, '-t1', f'-c{connections}', '-d', f'{seconds}s',
               '--timeout', f'{GIVE_UP_S}s', '--format', 'json', '-o', str(output), '-H', f'Host: {variant}:8080',
               '-H', 'Accept: application/json', '-H', 'Accept-Encoding: gzip',
               *([f'-R{rate}'] if rate else ['--closed']), f'http://127.0.0.1:{port}{path}']
    output.unlink(missing_ok=True)
    # A connection is a file: thousands of them are more than a process may open by default.
    hard = resource.getrlimit(resource.RLIMIT_NOFILE)[1]
    limit = 20000 if hard == resource.RLIM_INFINITY else min(hard, 20000)
    return subprocess.Popen(command, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT,
                            preexec_fn=lambda: resource.setrlimit(resource.RLIMIT_NOFILE, (limit, hard)))


def read_zrk(output):
    report = json.loads(output.read_text())
    served = report['status_codes'].get('2xx', 0)
    errors = sum(report['errors'].values()) + sum(count for code, count in report['status_codes'].items() if code != '2xx')
    latency = report['latency_us']
    return dict(rps=served / report['duration_s'], served=served, failed=errors,
                failed_percent=100 * errors / max(served + errors, 1),
                p50_ms=latency.get('p50', float('nan')) / 1000, p99_ms=latency.get('p99', float('nan')) / 1000)


def measure(directory, name, streams, app, seconds):
    """Run the streams together; the first one's figures, with the container's CPU and memory."""
    before, started, peak = ci.cpu_usec(app), time.monotonic(), ci.memory_mib(app)
    outputs = [directory / f'{name}-{index}.json' for index in range(len(streams))]
    processes = [start_zrk(**stream, seconds=seconds, output=output) for stream, output in zip(streams, outputs)]
    while any(process.poll() is None for process in processes):
        peak = max(peak, ci.memory_mib(app))
        time.sleep(0.25)
    row = read_zrk(outputs[0])
    row.update(app_cpu_percent=(ci.cpu_usec(app) - before) / 1e4 / (time.monotonic() - started), peak_app_memory_mib=peak)
    return row


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--family', choices=list(FAMILIES), default='symfony')
    parser.add_argument('--duration', type=int, default=30)
    parser.add_argument('--trial', type=int, default=1)
    parser.add_argument('--prebuilt', action='store_true')
    parser.add_argument('--zrk', default='zrk')
    parser.add_argument('--summarize-dir', type=pathlib.Path)
    args = parser.parse_args()
    if args.summarize_dir:
        write_report([row for path in args.summarize_dir.rglob('trials.json') for row in json.loads(path.read_text())],
                     multicpu.machine(args.summarize_dir))
        return
    os.environ.update(SWOOLE_MODE='process', SWOOLE_JIT='tracing', SWOOLE_JIT_BUFFER_SIZE='64M', LARAVEL_JIT='tracing',
                      FRANKENPHP_MAX_REQUESTS='0', SWOOLE_MAX_REQUESTS='0', BENCHMARK_PROJECTION='false', BENCHMARK_PAYLOAD='',
                      # Two scheduler threads for FrankenPHP: with one it stalls when many workers wait (k6/run-workers.py).
                      DELAY_US=str(DATABASE_US), FRANKENPHP_GOMAXPROCS='2')
    os.environ.setdefault('COMPOSE_PROJECT_NAME', 'chirper-multicpu')
    RESULTS.mkdir(parents=True, exist_ok=True)
    (RESULTS / 'environment.txt').write_text(ci.run('lscpu', capture_output=True).stdout + json.dumps(vars(args), default=str) + '\n')
    rows = []
    _, members = FAMILIES[args.family]
    with tempfile.TemporaryDirectory() as temporary:
        override = pathlib.Path(temporary) / 'resources.json'
        ci.COMPOSE = ['docker', 'compose', '-f', str(ROOT / 'compose.yaml'), '-f', str(ROOT / 'compose.latency.yaml'), '-f', str(override)]
        override.write_text(json.dumps({'services': {}}))
        if not args.prebuilt:
            ci.compose('build', *members)
        ci.compose('build', ci.VARIANTS[members[0]][0] + '-latency', 'slow-api')
        try:
            for variant in members:
                variable, kind = sweep.RUNNERS[variant]
                db, port = ci.VARIANTS[variant]
                rest = {'cpuset': multicpu.DATABASE_CPUSET}
                override.write_text(json.dumps({'services': {
                    variant: {'cpus': 1, 'cpuset': multicpu.APPLICATION_CPUSET[1]},
                    db: {'cpus': multicpu.DATABASE_CPUS, **rest}, db + '-latency': rest, 'slow-api': rest}}))
                ci.compose('up', '-d', '--no-build', 'slow-api')
                for workers in worker_counts(variant):
                    rows += run_workers(args, variant, variable, kind, db, port, workers)
                    (RESULTS / 'trials.json').write_text(json.dumps(rows, indent=2) + '\n')
                ci.compose('stop', capture_output=True)
        finally:
            ci.compose('down', '--remove-orphans', capture_output=True)


def run_workers(args, variant, variable, kind, db, port, workers):
    rows, visitors = [], VISITORS[args.family]
    directory = RESULTS / f'{variant}-{workers}w'
    directory.mkdir(exist_ok=True)

    def start(connections=CONNECTIONS, concurrency=CONCURRENCY):
        """A fresh container, warmed up: what one measurement left queued must not wait for the next."""
        os.environ[variable] = str(workers)
        os.environ.update(SWOOLE_BUNDLE_CONCURRENCY=str(concurrency), SWOOLE_BUNDLE_CONNECTIONS=str(connections),
                          NITRO_MAX_CONCURRENT_REQUESTS=str(concurrency), NITRO_POOL_SIZE=str(connections))
        ci.compose('up', '-d', '--no-build', '--force-recreate', '--no-deps', variant, capture_output=True)
        ci.wait_ready(variant, port)
        warm = directory / 'warmup.json'
        start_zrk(args.zrk, variant, port, '/api/v1/chirps', 6, 40, warm).wait()
        start_zrk(args.zrk, variant, port, '/api/v1/chirps/200/external?wait=1', 4, 40, warm).wait()
        return ci.container_cgroup(variant)

    def record(experiment, row, **extra):
        connected = ci.compose('exec', '-T', db, 'mysql', '-ubenchmark', '-pbenchmark', '-N', '-e',
                               "SHOW STATUS LIKE 'Threads_connected'", capture_output=True).stdout.split()
        row.update(experiment=experiment, trial=args.trial, variant=variant, kind=kind, family=args.family, workers=workers,
                   db_connections=int(connected[-1]) - 1, **extra)
        rows.append(row)
        print(json.dumps(row), flush=True)

    def stream(path, connections, rate=None):
        return dict(binary=args.zrk, variant=variant, port=port, path=path, connections=connections, rate=rate)

    try:
        # The database and its proxy come up with the runner the first time.
        os.environ[variable] = str(workers)
        ci.compose('up', '-d', '--no-build', variant)
        ci.wait_ready(variant, port)
        check(variant, port, kind)
        for wait in EXTERNAL_MS:
            app = start()
            record('external', measure(directory, f'external-{wait}', [
                stream(f'/api/v1/chirps/200/external?wait={wait}', EXTERNAL_USERS)], app, args.duration), wait_ms=wait)
        for users in USERS if workers != 8 else ():
            app = start(concurrency=6000)
            record('users', measure(directory, f'users-{users}', [
                stream(f'/api/v1/chirps/200/external?wait={USERS_MS}', users)], app, args.duration), users=users, wait_ms=USERS_MS)
        for state, wait in SLOW_MS.items():
            app = start()
            record('isolation', measure(directory, f'isolation-{state}', [
                stream('/api/v1/chirps', 100, visitors),
                stream(f'/api/v1/chirps/200/external?wait={wait}', 200, SLOW_RATE)], app, args.duration), state=state, rate=visitors)
        if kind == 'coroutines' or workers == 32:
            app = start(connections=100)
            for users in REPORT_USERS:
                record('report', measure(directory, f'report-{users}', [stream(f'/api/v1/report?wait={REPORT_MS}', users)],
                                         app, max(10, args.duration // 2)), users=users)
        if kind == 'coroutines':
            for pool in POOLS:
                app = start(connections=pool, concurrency=50)
                record('pool', measure(directory, f'pool-{pool}', [stream('/api/v1/chirps', 40)], app, args.duration), pool=pool)
    finally:
        (directory / 'application.log').write_text(ci.compose('logs', '--no-color', variant, capture_output=True).stdout[-20000:])
        ci.compose('rm', '-sf', variant, capture_output=True)
    return rows


def check(variant, port, kind):
    """The endpoints wait as long as they say, and a report's queries run at once only with coroutines."""
    started = time.monotonic()
    status, headers, body = ci.fetch(variant, port, '/api/v1/chirps/7/external?wait=300')
    took = time.monotonic() - started
    if status != 200 or headers.get('X-External-Status') != 'ok' or json.loads(body)['id'] != 7 or not 0.3 <= took < 2:
        raise ValueError(f'{variant}: unexpected answer of /external after {took:.2f} s: {status} {body[:200]}')
    started = time.monotonic()
    status, _, body = ci.fetch(variant, port, '/api/v1/report?wait=200')
    took = time.monotonic() - started
    counts = json.loads(body).get('chirps') if status == 200 else None
    if counts != {str(author): 20 for author in range(1, 6)}:
        raise ValueError(f'{variant}: unexpected report: {status} {body[:200]}')
    if (took < 0.8) != (kind == 'coroutines'):
        raise ValueError(f'{variant}: five queries of 200 ms took {took:.2f} s')


def write_report(rows, machine):
    """summary.md for the README and the site, data.json with its medians, and the charts."""
    def pick(**where):
        return [row for row in rows if all(row.get(key) == value for key, value in where.items())]

    def median(selected, metric):
        return statistics.median(row[metric] for row in selected)

    def name(variant):
        return labels.LABELS.get(variant, variant)

    # Nobody can be served before the service has answered once, so that time does not count: with it, 400 users and
    # two seconds would come to 187 requests a second where all 200 were served.
    for row in rows:
        if row['experiment'] in ('external', 'users') and row['served']:
            seconds_measured = row['served'] / row['rps']
            row['rps'] = row['served'] / (seconds_measured - row['wait_ms'] / 1000)

    data = []
    keys = {'external': ('wait_ms', EXTERNAL_MS), 'users': ('users', USERS), 'isolation': ('state', tuple(SLOW_MS)), 'report': ('users', REPORT_USERS), 'pool': ('pool', POOLS)}
    for experiment, (key, values) in keys.items():
        for family, (_, members) in FAMILIES.items():
            for variant in members:
                kind = sweep.RUNNERS[variant][1]
                for workers in worker_counts(variant):
                    for value in values:
                        selected = pick(experiment=experiment, variant=variant, workers=workers, **{key: value})
                        if selected:
                            data.append({'experiment': experiment, 'family': family, 'variant': variant, 'label': name(variant), 'kind': kind,
                                         'workers': workers, key: value, 'rate': selected[0].get('rate'),
                                         **{metric: median(selected, metric) for metric in (
                                             'rps', 'failed_percent', 'p50_ms', 'p99_ms', 'app_cpu_percent', 'peak_app_memory_mib', 'db_connections')}})

    def find(experiment, family=None, **where):
        return [row for row in data if row['experiment'] == experiment and row['family'] == (family or row['family'])
                and all(row[key] == value for key, value in where.items())]

    def runner(row):
        return f'{row["label"]} | {row["workers"]}'

    def seconds(ms):
        return f'{ms / 1000:.1f} s' if ms >= 1000 else f'{ms:.0f} ms'

    lines = ['Most requests of a real application wait: for a payment provider, a search service, an AI model, a slow query. '
             'A blocking worker waits with them and serves nobody else; with coroutines the worker serves other requests '
             'meanwhile. These five experiments measure that, on one vCPU, with the database a millisecond away. Blocking '
             'runners have 8, 32 and 128 workers (PHP-FPM 256 as well), coroutine runners one.', '', machine, '']
    lines += ['The experiments are chosen for what coroutines are for. Where a request hardly waits they gain little: '
              'see the workers against coroutines benchmarks, on the same applications.', '']
    for family, (title, _) in FAMILIES.items():
        if not find('external', family):
            continue
        lines += [f'### {title}', '']
        # In short, from the numbers themselves
        co = find('external', family, wait_ms=1000, kind='coroutines')
        rest = find('external', family, wait_ms=1000, kind='blocking')
        if co and rest:
            best = max(rest, key=lambda row: row['rps'])
            lines += [f'- **Another service takes a second:** one coroutine worker serves {co[0]["rps"]:,.0f} requests a second in '
                      f'{co[0]["peak_app_memory_mib"]:,.0f} MiB. The best blocking setup, {best["label"]} with {best["workers"]} workers, serves '
                      f'{best["rps"]:,.0f} in {best["peak_app_memory_mib"]:,.0f} MiB.']
        carried = {}
        for row in find('users', family):
            fits = row['failed_percent'] < 1 and row['p50_ms'] <= USERS_MS + CARRIED_EXTRA_MS
            carried[row['label'], row['kind'], row['workers']] = max(carried.get((row['label'], row['kind'], row['workers']), 0), row['users'] if fits else 0)
        co = [users for (_, kind, _), users in carried.items() if kind == 'coroutines']
        rest = [(users, label, workers) for (label, kind, workers), users in carried.items() if kind == 'blocking']
        if co and rest:
            users, label, workers = max(rest)
            lines += [f'- **Users one CPU carries while each waits two seconds:** {co[0]:,} with one coroutine worker. ' + (
                f'{users:,} with the best blocking setup, {label} with {workers} workers.' if users else
                f'With blocking workers, however many, not even the {USERS[0]} of the smallest test.')]
        co = find('isolation', family, state='slow', kind='coroutines')
        rest = find('isolation', family, state='slow', kind='blocking')
        if co and rest:
            lines += [f'- **A partner slows down to 3 seconds:** visitors who do not need it wait {seconds(co[0]["p99_ms"])} at the 99th percentile '
                      f'with coroutines. With blocking workers: ' + ', '.join(
                          f'{seconds(row["p99_ms"])} ({row["label"]}, {row["workers"]} workers)' for row in rest) + '.']
        co, rest = find('report', family, users=1, kind='coroutines'), find('report', family, users=1, kind='blocking')
        if co and rest:
            lines += [f'- **A page of five slow queries:** {seconds(co[0]["p50_ms"])} with coroutines, '
                      f'{seconds(min(row["p50_ms"] for row in rest))} without.']
        lines.append('')

        lines += [f'#### {title}: waiting for another service', '',
                  f'{EXTERNAL_USERS} users, each sending the next request when the last one is answered, and giving up after {GIVE_UP_S} seconds. Every '
                  'request first calls a service that takes this long, then reads the database. The most anyone could serve is '
                  f'{EXTERNAL_USERS} divided by the wait: {EXTERNAL_USERS} requests a second at one second, {EXTERNAL_USERS // 2} at two. A runner that '
                  'reaches that has nobody waiting for the application itself; its CPU shows how many more users it could take.', '',
                  '| Runner | Workers | Service takes | Served/s | Failed | p50 | p99 | CPU used | Peak RAM (MiB) | DB connections |',
                  '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
        lines += [f'| {runner(row)} | {seconds(row["wait_ms"])} | {row["rps"]:,.1f} | {row["failed_percent"]:.0f}% | {seconds(row["p50_ms"])} | '
                  f'{seconds(row["p99_ms"])} | {row["app_cpu_percent"]:.0f}% | {row["peak_app_memory_mib"]:,.0f} | {row["db_connections"]:.0f} |'
                  for row in find('external', family)]
        lines += ['', f'![](charts/{family}-external.svg)', '']

        lines += [f'#### {title}: how many waiting users one CPU carries', '',
                  f'Every request calls a service that takes {USERS_MS / 1000:g} seconds, and there are more and more users. "Of" is the most that many users '
                  f'could be served. A runner carries them while no request fails and half of the answers come within {CARRIED_EXTRA_MS / 1000:g} seconds of the service\'s. '
                  'Eight workers are left out: they serve four requests a second.', '',
                  '| Runner | Workers | Users | Served/s | Failed | p50 | p99 | CPU used | Peak RAM (MiB) | DB connections |',
                  '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
        lines += [f'| {runner(row)} | {row["users"]:,} | {row["rps"]:,.0f} of {row["users"] * 1000 / USERS_MS:,.0f} | {row["failed_percent"]:.0f}% | {seconds(row["p50_ms"])} | '
                  f'{seconds(row["p99_ms"])} | {row["app_cpu_percent"]:.0f}% | {row["peak_app_memory_mib"]:,.0f} | {row["db_connections"]:.0f} |'
                  for row in find('users', family)]
        lines += ['', f'![](charts/{family}-users.svg)', '']

        lines += [f'#### {title}: one slow service, everyone else', '',
                  f'{VISITORS[family]} visitors a second open a page that needs the database alone. Beside them, {SLOW_RATE} requests a second call another '
                  f'service, which answers in {SLOW_MS["fast"]} ms, and then slows down to {SLOW_MS["slow"] / 1000:g} seconds. The numbers are the visitors\': '
                  'nothing they asked for became slower.', '',
                  '| Runner | Workers | Service | Visitors served/s | Failed | p50 | p99 | Peak RAM (MiB) |', '|---|---:|---|---:|---:|---:|---:|---:|']
        lines += [f'| {runner(row)} | {"answers in 20 ms" if row["state"] == "fast" else "takes 3 s"} | {row["rps"]:,.0f} of {row["rate"]} | '
                  f'{row["failed_percent"]:.0f}% | {seconds(row["p50_ms"])} | {seconds(row["p99_ms"])} | {row["peak_app_memory_mib"]:,.0f} |'
                  for row in find('isolation', family)]
        lines += ['', f'![](charts/{family}-isolation.svg)', '']

        lines += [f'#### {title}: a page of five slow queries', '',
                  f'A report made from five database queries of {REPORT_MS} ms each. A connection runs one query at a time, so without coroutines they '
                  'run one after the other. With coroutines each has a connection of its own and they run at once. (HTTP calls are different: '
                  'curl can make several at once without coroutines.)', '',
                  '| Runner | Workers | Users | p50 | p99 | Pages/s | DB connections |', '|---|---:|---:|---:|---:|---:|---:|']
        lines += [f'| {runner(row)} | {row["users"]} | {seconds(row["p50_ms"])} | {seconds(row["p99_ms"])} | {row["rps"]:,.1f} | {row["db_connections"]:.0f} |'
                  for row in find('report', family)]
        lines += ['', f'![](charts/{family}-report.svg)', '']

        lines += [f'#### {title}: how many database connections coroutines need', '',
                  'The standard feed, 40 users, one coroutine worker that may open this many connections. A request that needs one while all are in '
                  'use waits for it. So a coroutine worker does not need a connection for each request.', '',
                  '| Runner | Connections allowed | RPS | p50 | p99 | CPU used | Connections open |', '|---|---:|---:|---:|---:|---:|---:|']
        lines += [f'| {row["label"]} | {row["pool"]} | {row["rps"]:,.0f} | {seconds(row["p50_ms"])} | {seconds(row["p99_ms"])} | {row["app_cpu_percent"]:.0f}% | '
                  f'{row["db_connections"]:.0f} |' for row in find('pool', family)]
        lines += ['', f'![](charts/{family}-pool.svg)', '']
    lines.append('Medians of three trials. Failed: the user gave up after 10 seconds, or the server answered with an error or refused the request. Failed requests count in p50 and p99 with the time until they failed, so a server that refuses most requests at once shows a short p50.')
    (RESULTS / 'charts').mkdir(parents=True, exist_ok=True)
    (RESULTS / 'summary.md').write_text('\n'.join(lines) + '\n')
    (RESULTS / 'data.json').write_text(json.dumps({'rows': data}, indent=1) + '\n')
    for file, svg in charts.waiting(data, {family: title for family, (title, _) in FAMILIES.items()}).items():
        (RESULTS / 'charts' / file).write_text(svg)
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
