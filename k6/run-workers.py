#!/usr/bin/env python3
"""Workers against coroutines: what coroutines change, measured on applications that run both ways.

Coroutines serve many requests in one worker; a blocking worker serves one and is idle while it waits for the
database. Three experiments, each on runners that share an application:

  workers  the sweep: 1 to 8 blocking workers a CPU, and coroutines, for throughput and memory
  latency  throughput as the database gets further away: one job a round trip, 0 to 5 ms
  load     the same arrival rate for every runner, 70% of what the coroutine runner of the application can serve:
           which worker counts sustain it and what they cost (memory, processes, database connections), and the
           latencies of those that do

Each runs twice: with the benchmark's standard workload, and with every request also reading half a megabyte from
the database (BENCHMARK_PAYLOAD=heavy), so that a request in flight holds real data in memory.
"""

import argparse
import importlib.util
import json
import os
import pathlib
import resource
import statistics
import subprocess
import sys
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'k6' / file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


multicpu = load('benchmark_multicpu', 'run-multicpu.py')
charts = load('benchmark_charts', 'charts.py')
ci, labels = multicpu.ci, multicpu.labels
RESULTS = pathlib.Path(os.environ.get('WORKERS_RESULTS', ROOT / 'results/workers'))
# variant: the variable its worker count is set with, and how its workers serve requests
RUNNERS = {
    'symfony-swoole-bundle': ('SWOOLE_BUNDLE_WORKERS', 'coroutines'),
    'symfony-swoole-bundle-blocking': ('SWOOLE_WORKERS', 'blocking'),
    'symfony': ('SWOOLE_WORKERS', 'blocking'),
    'symfony-frankenphp': ('FRANKENPHP_WORKERS', 'blocking'),
    'symfony-fpm': ('FPM_WORKERS', 'blocking'),
    'symfony-swoole-bundle-object': ('SWOOLE_BUNDLE_WORKERS', 'coroutines'),
    'symfony-swoole-bundle-blocking-object': ('SWOOLE_WORKERS', 'blocking'),
    'symfony-object': ('SWOOLE_WORKERS', 'blocking'),
    'symfony-frankenphp-object': ('FRANKENPHP_WORKERS', 'blocking'),
    'laravel-nitromethane': ('NITRO_WORKERS', 'coroutines'),
    'laravel-swoole': ('OCTANE_WORKERS', 'blocking'),
    'laravel': ('OCTANE_WORKERS', 'blocking'),
}
# An application's coroutine runner comes first: the load experiment takes its rate from it.
FAMILIES = {
    'Symfony, ORM projections': ['symfony-swoole-bundle', 'symfony-swoole-bundle-blocking', 'symfony', 'symfony-frankenphp', 'symfony-fpm'],
    'Symfony, Doctrine entities (full ORM)': ['symfony-swoole-bundle-object', 'symfony-swoole-bundle-blocking-object', 'symfony-object',
                                              'symfony-frankenphp-object'],
    'Laravel, Eloquent (full ORM)': ['laravel-nitromethane', 'laravel-swoole', 'laravel'],
}
# Workers for each CPU the application has. Two for a coroutine runner show what a second one adds.
PER_CPU = {
    'workers': {'blocking': (1, 2, 4, 8), 'coroutines': (1, 2)},
    'latency': {'blocking': (1, 8), 'coroutines': (1,)},
    'load': {'blocking': (1, 2, 4, 8, 16), 'coroutines': (1,)},
}
LOAD_SHARE = 0.7


def measure(variant, port, cpus, phase, duration, directory, app, db, binary, paths, rate=None):
    """One zrk run: closed loop with 40 connections, or at a fixed arrival rate."""
    output = directory / f'{phase}.json'
    command = ['taskset', '-c', multicpu.GENERATOR_CPU, binary, '-t1', '-c40', '-d', f'{duration}s', '--timeout', '5s',
               '--format', 'json', '-o', str(output), '--script', str(ROOT / 'k6/zrk-workload.lua'),
               '--header', f'Host: {variant}:8080']
    command += [f'-R{rate}'] if rate else ['--closed']
    command += [f'http://127.0.0.1:{port}', *paths]
    before = resource.getrusage(resource.RUSAGE_CHILDREN)
    app_start, started, peak = ci.cpu_usec(app), time.monotonic(), ci.memory_mib(app)
    with (directory / f'{phase}.log').open('w') as log:
        process = subprocess.Popen(command, stdout=log, stderr=subprocess.STDOUT)
        while process.poll() is None:
            peak = max(peak, ci.memory_mib(app))
            time.sleep(0.25)
    if not output.exists():
        raise RuntimeError(f'zrk failed: {directory}/{phase}.log')
    after = resource.getrusage(resource.RUSAGE_CHILDREN)
    report = json.loads(output.read_text())
    elapsed, requests = report['duration_s'], max(report['requests'], 1)
    p95 = next((line.split('=', 1)[1] for line in (directory / f'{phase}.log').read_text().splitlines()
                if line.startswith('p95_us=')), 'nan')
    latency = report.get('latency_us', {})
    app_cpu = ci.cpu_usec(app) - app_start
    failed = report['requests'] - report['status_codes'].get('2xx', 0) + sum(report['errors'].values())
    return dict(variant=variant, app_cpus=cpus, phase=phase, rps=report['achieved_rate'], requests=report['requests'],
                failed=failed, rate=rate, rate_ratio=report.get('rate_ratio'),
                p50_ms=latency.get('p50', float('nan')) / 1000, p95_ms=float(p95) / 1000,
                p99_ms=latency.get('p99', float('nan')) / 1000,
                app_cpu_ms_per_request=app_cpu / 1000 / requests, app_cpu_percent=app_cpu / 1e6 / elapsed * 100,
                generator_cpu_percent=(after.ru_utime + after.ru_stime - before.ru_utime - before.ru_stime) / elapsed * 100,
                peak_app_memory_mib=peak, valid=report['requests'] > 0 and failed == 0)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--experiment', choices=list(PER_CPU), default='workers')
    parser.add_argument('--variants', default='all')
    parser.add_argument('--duration', type=int, default=30)
    parser.add_argument('--db-latency-us', type=multicpu.latencies, default=[0], help='One round trip, or several measured in turn')
    parser.add_argument('--trial', type=int, default=1)
    parser.add_argument('--payload', choices=['light', 'heavy'], default='heavy')
    parser.add_argument('--prebuilt', action='store_true')
    parser.add_argument('--zrk', default='zrk')
    parser.add_argument('--summarize-dir', type=pathlib.Path)
    args = parser.parse_args()
    variants = list(RUNNERS) if args.variants == 'all' else args.variants.split(',')
    if not set(variants) <= RUNNERS.keys():
        parser.error('Select runners of the sweep: ' + ', '.join(RUNNERS))
    if args.summarize_dir:
        write_report([row for path in args.summarize_dir.rglob('trials.json') for row in json.loads(path.read_text())],
                     multicpu.machine(args.summarize_dir))
        return
    if len(args.db_latency_us) > 1:
        # In turn on this machine, starting from another one in each trial.
        turn = args.trial % len(args.db_latency_us)
        for latency in args.db_latency_us[turn:] + args.db_latency_us[:turn]:
            subprocess.run([sys.executable, __file__, '--experiment', args.experiment, '--variants', ','.join(variants),
                            '--duration', str(args.duration), '--db-latency-us', str(latency), '--trial', str(args.trial),
                            '--payload', args.payload, '--zrk', args.zrk, *(['--prebuilt'] if args.prebuilt else [])],
                           check=True, env={**os.environ, 'WORKERS_RESULTS': str(RESULTS / f'{latency}us')})
        return
    [args.db_latency_us] = args.db_latency_us
    # Blocking Swoole workers get their requests from the master process, each to a worker that is idle.
    os.environ.update(SWOOLE_MODE='process', SWOOLE_JIT='tracing', SWOOLE_JIT_BUFFER_SIZE='64M', LARAVEL_JIT='tracing',
                      FRANKENPHP_MAX_REQUESTS='0', SWOOLE_MAX_REQUESTS='0', BENCHMARK_PROJECTION='false',
                      BENCHMARK_PAYLOAD='heavy' if args.payload == 'heavy' else '', DELAY_US=str(args.db_latency_us))
    os.environ.setdefault('COMPOSE_PROJECT_NAME', 'chirper-multicpu')
    RESULTS.mkdir(parents=True, exist_ok=True)
    (RESULTS / 'environment.txt').write_text(ci.run('lscpu', capture_output=True).stdout + json.dumps(vars(args), default=str) + '\n')
    rows = []
    with tempfile.TemporaryDirectory() as temporary:
        override = pathlib.Path(temporary) / 'resources.json'
        files = ['-f', str(ROOT / 'compose.yaml')]
        if args.db_latency_us:
            files += ['-f', str(ROOT / 'compose.latency.yaml')]
        ci.COMPOSE = ['docker', 'compose', *files, '-f', str(override)]
        override.write_text(json.dumps({'services': {}}))
        if not args.prebuilt:
            ci.compose('build', *variants)
        if args.db_latency_us:
            ci.compose('build', ci.VARIANTS[variants[0]][0] + '-latency')
        try:
            for cpus in (1, 2):
                # Go runs one scheduler thread a CPU by default, which stalls FrankenPHP once many of its workers wait: with
                # 16 on one CPU it served 255 requests a second at 16% CPU, and 1,621 with a second thread.
                os.environ['FRANKENPHP_GOMAXPROCS'] = str(2 * cpus)
                # What each application's coroutine runner served, for the load experiment's rate.
                capacity = {}
                for family, members in FAMILIES.items():
                    for variant in [member for member in members if member in variants]:
                        variable, kind = RUNNERS[variant]
                        db, port = ci.VARIANTS[variant]
                        services = {variant: {'cpus': cpus, 'cpuset': multicpu.APPLICATION_CPUSET[cpus]},
                                    db: {'cpus': multicpu.DATABASE_CPUS, 'cpuset': multicpu.DATABASE_CPUSET}}
                        if args.db_latency_us:
                            services[db + '-latency'] = {'cpuset': multicpu.DATABASE_CPUSET}
                        override.write_text(json.dumps({'services': services}))
                        for index, per_cpu in enumerate(PER_CPU[args.experiment][kind]):
                            workers = per_cpu * cpus
                            os.environ[variable] = str(workers)
                            directory = RESULTS / f'{cpus}cpu-{variant}-{workers}w'
                            directory.mkdir(exist_ok=True)
                            try:
                                ci.compose('up', '-d', '--no-build', variant)
                                ci.wait_ready(variant, port)
                                if index == 0:
                                    ci.verify_contract(variant, port, directory)
                                _, _, first = ci.fetch(variant, port, '/api/v1/chirps')
                                _, _, second = ci.fetch(variant, port, '/api/v1/chirps?page=2')
                                paths = [multicpu.page_path(json.loads(first), 'next_page_url', variant, 2),
                                         multicpu.page_path(json.loads(second), 'prev_page_url', variant, 1)]
                                app, database = ci.container_cgroup(variant), ci.container_cgroup(db)
                                phases = [('warmup', None), ('capacity', None)]
                                if args.experiment == 'load':
                                    phases.append(('load', 'rate'))
                                for phase, fixed in phases:
                                    rate = None
                                    if fixed:
                                        if family not in capacity:
                                            break
                                        rate = max(1, int(capacity[family] * LOAD_SHARE))
                                    row = measure(variant, port, cpus, phase, 15 if phase == 'warmup' else args.duration,
                                                  directory, app, database, args.zrk, paths, rate)
                                    if phase == 'capacity' and kind == 'coroutines':
                                        capacity.setdefault(family, row['rps'])
                                    if phase != 'warmup':
                                        connected = ci.compose('exec', '-T', db, 'mysql', '-ubenchmark', '-pbenchmark', '-N', '-e',
                                                               "SHOW STATUS LIKE 'Threads_connected'", capture_output=True).stdout.split()
                                        row.update(experiment=args.experiment, trial=args.trial, duration_seconds=args.duration,
                                                   db_latency_us=args.db_latency_us, workers=workers, workers_per_cpu=per_cpu,
                                                   kind=kind, family=family, payload=args.payload,
                                                   db_connections=int(connected[-1]) - 1 if connected else None)
                                        rows.append(row)
                                        print(json.dumps(row), flush=True)
                                        (RESULTS / 'trials.json').write_text(json.dumps(rows, indent=2) + '\n')
                            finally:
                                (directory / 'application.log').write_text(
                                    ci.compose('logs', '--no-color', variant, capture_output=True).stdout[-20000:])
                                ci.compose('rm', '-sf', variant, capture_output=True)
                        ci.compose('stop', capture_output=True)
        finally:
            ci.compose('down', '--remove-orphans', capture_output=True)


def name(variant):
    return labels.LABELS.get(variant, variant)


def write_report(rows, measured_on=''):
    """summary.md for the README, and data.json for the charts of the site."""
    def pick(**where):
        return [row for row in rows if all(row.get(key) == value for key, value in where.items())]

    def median(selected, metric):
        values = [row[metric] for row in selected if row.get(metric) is not None]
        return statistics.median(values) if values else float('nan')

    def pair(metric, precision, **where):
        return ' / '.join(f'{median(pick(app_cpus=cpus, **where), metric):.{precision}f}' for cpus in (1, 2))

    def mark(**where):
        return '' if all(row['valid'] for row in pick(**where)) else ' ⚠'

    lines = ['What coroutines change, measured on applications that run with blocking workers and with coroutines. '
             'A blocking worker serves one request at a time and is idle while it waits for the database; a coroutine '
             'worker serves many, so one worker for each CPU is all it needs. Each experiment runs twice: with the '
             "benchmark's standard workload, and with every request also reading half a megabyte from MySQL. Paired "
             "values are **1 vCPU / 2 vCPU**; peak RAM is the application container's. " + measured_on, '']
    data = {'workers': [], 'latency': [], 'load': []}
    all_rows = rows
    for payload, heading, about in (
            ('light', 'Standard workload', 'Three small SELECTs a request and an UPDATE in one request of ten: a request holds '
             'a few kilobytes, so memory is mostly what a worker itself takes.'),
            ('heavy', 'Half a megabyte a request', 'The same requests, each also reading 0.5 MB from MySQL (64 rows of 8 KiB) '
             'and answering with its size and checksum: every request in flight holds that data, in a blocking worker '
             'and in a coroutine alike.')):
        rows = [row for row in all_rows if row.get('payload', 'heavy') == payload]
        if not rows:
            continue
        lines += [f'### {heading}', '', about, '']
        image = lambda file: f'![](charts/{payload}-{file})'
        # 1. The sweep
        sweep = pick(experiment='workers', phase='capacity')
        for latency in sorted({row['db_latency_us'] for row in sweep}):
            for family, members in FAMILIES.items():
                table = []
                for variant in members:
                    for per_cpu in PER_CPU['workers'][RUNNERS[variant][1]]:
                        where = dict(experiment='workers', phase='capacity', variant=variant, workers_per_cpu=per_cpu, db_latency_us=latency)
                        if not pick(app_cpus=1, **where) or not pick(app_cpus=2, **where):
                            continue
                        table.append(f'| {name(variant)}{mark(**where)} | {RUNNERS[variant][1]} | {per_cpu} | {pair("rps", 1, **where)} | '
                                     f'{pair("p50_ms", 2, **where)} | {pair("p99_ms", 2, **where)} | {pair("app_cpu_percent", 0, **where)} | '
                                     f'{pair("app_cpu_ms_per_request", 3, **where)} | {pair("peak_app_memory_mib", 1, **where)} |')
                        for cpus in (1, 2):
                            selected = pick(app_cpus=cpus, **where)
                            data['workers'].append(dict(family=family, variant=variant, label=name(variant), kind=RUNNERS[variant][1],
                                                        payload=payload, latency=latency, cpus=cpus, per_cpu=per_cpu, rps=median(selected, 'rps'),
                                                        p50=median(selected, 'p50_ms'), p99=median(selected, 'p99_ms'),
                                                        ram=median(selected, 'peak_app_memory_mib'),
                                                        cpu=median(selected, 'app_cpu_percent')))
                if table:
                    lines += [f'#### Workers: {family}' + (f', {latency} µs database round trip' if latency else ''), '',
                              'With as many workers as the coroutine runner has (1 per CPU), the difference in throughput is '
                              'what coroutines do; further down the rows, blocking workers are added until the CPUs are busy, '
                              'and the difference moves to memory and to the p99.' if latency else
                              'With the database on the same host a query costs almost no waiting, so blocking workers keep '
                              'a CPU busy with few of them: this is the case coroutines gain least in.', '',
                              '| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |',
                              '|---|---|---:|---:|---:|---:|---:|---:|---:|', *table, '',
                              image(f'{charts.slug(family)}-workers-{latency}us.svg'), '']

        # 2. Throughput as the database gets further away
        curve = pick(experiment='latency', phase='capacity')
        latencies = sorted({row['db_latency_us'] for row in curve})
        for family, members in FAMILIES.items():
            table = []
            for variant in members:
                for per_cpu in PER_CPU['latency'][RUNNERS[variant][1]]:
                    where = dict(experiment='latency', phase='capacity', variant=variant, workers_per_cpu=per_cpu)
                    if not pick(**where):
                        continue
                    cells = [pair('rps', 0, db_latency_us=latency, **where) for latency in latencies]
                    table.append(f'| {name(variant)}{mark(**where)} | {per_cpu} | ' + ' | '.join(cells) + ' |')
                    for latency in latencies:
                        for cpus in (1, 2):
                            selected = pick(app_cpus=cpus, db_latency_us=latency, **where)
                            if selected:
                                data['latency'].append(dict(family=family, variant=variant, label=name(variant), kind=RUNNERS[variant][1],
                                                            payload=payload, latency=latency, cpus=cpus, per_cpu=per_cpu, rps=median(selected, 'rps'),
                                                            p50=median(selected, 'p50_ms'), p99=median(selected, 'p99_ms'),
                                                            ram=median(selected, 'peak_app_memory_mib')))
            if table:
                lines += [f'#### Database latency: {family}', '',
                          'Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same '
                          'availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking '
                          'worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.', '',
                          '| Runner | Workers per CPU | ' + ' | '.join(f'{latency / 1000:g} ms' for latency in latencies) + ' |',
                          '|---|---:|' + '---:|' * len(latencies), *table, '', image(f'{charts.slug(family)}-latency.svg'), '']

        # 3 and 4. The same arrival rate for every runner of an application
        for latency in sorted({row['db_latency_us'] for row in pick(experiment='load', phase='load')}):
            for family, members in FAMILIES.items():
                table = []
                for variant in members:
                    for per_cpu in PER_CPU['load'][RUNNERS[variant][1]]:
                        where = dict(experiment='load', phase='load', variant=variant, workers_per_cpu=per_cpu, db_latency_us=latency)
                        if not pick(app_cpus=1, **where) or not pick(app_cpus=2, **where):
                            continue

                        def sustained(cpus):
                            selected = pick(app_cpus=cpus, **where)
                            return all(row['valid'] and (row['rate_ratio'] or 0) >= 0.98 for row in selected)

                        table.append(f'| {name(variant)} | {per_cpu} | {pair("rate", 0, **where)} | '
                                     + ' / '.join('yes' if sustained(cpus) else 'no' for cpus in (1, 2))
                                     + f' | {pair("p50_ms", 1, **where)} | {pair("p95_ms", 1, **where)} | {pair("p99_ms", 1, **where)} | '
                                     f'{pair("peak_app_memory_mib", 1, **where)} | {pair("db_connections", 0, **where)} |')
                        for cpus in (1, 2):
                            selected = pick(app_cpus=cpus, **where)
                            data['load'].append(dict(family=family, variant=variant, label=name(variant), kind=RUNNERS[variant][1],
                                                     payload=payload, latency=latency, cpus=cpus, per_cpu=per_cpu, workers=per_cpu * cpus,
                                                     rate=median(selected, 'rate'), sustained=sustained(cpus),
                                                     p50=median(selected, 'p50_ms'), p95=median(selected, 'p95_ms'),
                                                     p99=median(selected, 'p99_ms'), ram=median(selected, 'peak_app_memory_mib'),
                                                     connections=median(selected, 'db_connections')))
                if table:
                    lines += [f'#### Same load: {family}, {latency / 1000:g} ms database round trip', '',
                              f'Every runner gets the same arrival rate, {LOAD_SHARE:.0%} of what the coroutine runner served: '
                              'which worker counts sustain it, how long requests take, and what it costs.', '',
                              '| Runner | Workers per CPU | Requests/s asked | Sustained | p50 (ms) | p95 (ms) | p99 (ms) | Peak RAM (MiB) | DB connections |',
                              '|---|---:|---:|---|---:|---:|---:|---:|---:|', *table, '',
                              image(f'{charts.slug(family)}-load.svg'), '']
    lines.append('⚠ A trial had failed requests or errors.')
    RESULTS.mkdir(parents=True, exist_ok=True)
    (RESULTS / 'summary.md').write_text('\n'.join(lines) + '\n')
    (RESULTS / 'data.json').write_text(json.dumps(data, indent=1) + '\n')
    (RESULTS / 'charts').mkdir(exist_ok=True)
    for file, svg in charts.charts(data).items():
        (RESULTS / 'charts' / file).write_text(svg)
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
