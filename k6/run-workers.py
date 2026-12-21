#!/usr/bin/env python3
"""Workers against coroutines: the same applications with 1 to 8 blocking workers a CPU, and with coroutines.

Coroutines serve many requests in one worker; a blocking worker serves one and is idle while it waits for the
database. So this measures each pair of runners that share an application at several worker counts, for throughput
and for memory: with as many workers as the coroutine runner has, and with as many as it takes to keep the CPUs busy.
"""

import argparse
import importlib.util
import json
import os
import pathlib
import statistics
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'k6' / file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


multicpu = load('benchmark_multicpu', 'run-multicpu.py')
ci, labels = multicpu.ci, multicpu.labels
RESULTS = ROOT / 'results/workers'
# variant: the variable its worker count is set with, and how its workers serve requests
RUNNERS = {
    'symfony': ('SWOOLE_WORKERS', 'blocking'),
    'symfony-frankenphp': ('FRANKENPHP_WORKERS', 'blocking'),
    'symfony-swoole-bundle-blocking': ('SWOOLE_WORKERS', 'blocking'),
    'symfony-swoole-bundle': ('SWOOLE_BUNDLE_WORKERS', 'coroutines'),
    'laravel': ('OCTANE_WORKERS', 'blocking'),
    'laravel-swoole': ('OCTANE_WORKERS', 'blocking'),
    'laravel-nitromethane': ('NITRO_WORKERS', 'coroutines'),
}
FAMILIES = {
    'Symfony, ORM projections': ['symfony', 'symfony-frankenphp', 'symfony-swoole-bundle-blocking', 'symfony-swoole-bundle'],
    'Laravel, Eloquent': ['laravel', 'laravel-swoole', 'laravel-nitromethane'],
}
# Workers for each CPU the application has. Two for a coroutine runner show what a second one adds.
PER_CPU = {'blocking': (1, 2, 4, 8), 'coroutines': (1, 2)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--variants', default='all')
    parser.add_argument('--duration', type=int, default=30)
    parser.add_argument('--db-latency-us', type=int, default=0)
    parser.add_argument('--trial', type=int, default=1)
    parser.add_argument('--prebuilt', action='store_true')
    parser.add_argument('--zrk', default='zrk')
    parser.add_argument('--summarize-dir', type=pathlib.Path)
    args = parser.parse_args()
    variants = list(RUNNERS) if args.variants == 'all' else args.variants.split(',')
    if not set(variants) <= RUNNERS.keys():
        parser.error('Select runners of the sweep: ' + ', '.join(RUNNERS))
    if args.summarize_dir:
        rows = [row for path in args.summarize_dir.rglob('trials.json') for row in json.loads(path.read_text())]
        write_report(rows)
        return
    os.environ.update(SWOOLE_MODE='base', SWOOLE_JIT='tracing', SWOOLE_JIT_BUFFER_SIZE='64M', LARAVEL_JIT='tracing',
                      FRANKENPHP_MAX_REQUESTS='0', SWOOLE_MAX_REQUESTS='0', BENCHMARK_PROJECTION='false',
                      DELAY_US=str(args.db_latency_us))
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
                order = variants[args.trial % len(variants):] + variants[:args.trial % len(variants)]
                for variant in order:
                    variable, kind = RUNNERS[variant]
                    db, port = ci.VARIANTS[variant]
                    services = {variant: {'cpus': cpus, 'cpuset': '0' if cpus == 1 else '0,1'},
                                db: {'cpus': multicpu.DATABASE_CPUS, 'cpuset': multicpu.DATABASE_CPUSET}}
                    if args.db_latency_us:
                        services[db + '-latency'] = {'cpuset': multicpu.DATABASE_CPUSET}
                    override.write_text(json.dumps({'services': services}))
                    for index, per_cpu in enumerate(PER_CPU[kind]):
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
                            for phase, duration in [('warmup', 15), ('capacity', args.duration)]:
                                row = multicpu.measure(variant, port, cpus, phase, duration, directory, app, database, args.zrk, paths)
                                if phase != 'warmup':
                                    row.update(trial=args.trial, duration_seconds=duration, db_latency_us=args.db_latency_us,
                                               workers=workers, workers_per_cpu=per_cpu, kind=kind)
                                    rows.append(row)
                                    (RESULTS / 'trials.json').write_text(json.dumps(rows, indent=2) + '\n')
                        finally:
                            (directory / 'application.log').write_text(
                                ci.compose('logs', '--no-color', variant, capture_output=True).stdout[-20000:])
                            ci.compose('rm', '-sf', variant, capture_output=True)
                    ci.compose('stop', capture_output=True)
        finally:
            ci.compose('down', '--remove-orphans', capture_output=True)


def write_report(rows):
    def median(selected, metric):
        return statistics.median(row[metric] for row in selected)

    lines = ['Workers against coroutines: the same application with blocking workers and with coroutines, by how many '
             'workers each CPU has. All paired values are **1 vCPU / 2 vCPU**; peak RAM is the application container\'s.', '']
    for latency in sorted({row['db_latency_us'] for row in rows}):
        for family, members in FAMILIES.items():
            title = f'### {family}' + (f', {latency} µs database round trip' if latency else '')
            table = []
            for variant in members:
                for per_cpu in PER_CPU[RUNNERS[variant][1]]:
                    pair = [[row for row in rows if row['variant'] == variant and row['workers_per_cpu'] == per_cpu
                             and row['app_cpus'] == cpus and row['db_latency_us'] == latency] for cpus in (1, 2)]
                    if not all(pair):
                        continue
                    valid = all(row['valid'] for selected in pair for row in selected)

                    def cell(metric, precision, scale=1.0):
                        return ' / '.join(f'{median(selected, metric) * scale:.{precision}f}' for selected in pair)

                    ram = ' / '.join(f'{median(s, "peak_app_memory_mib") / median(s, "rps") * 1000:.0f}' for s in pair)
                    table.append((median(pair[0], 'rps'),
                                  f'| {labels.LABELS.get(variant, variant) if hasattr(labels, "LABELS") else variant}'
                                  f'{"" if valid else " ⚠"} | {RUNNERS[variant][1]} | {per_cpu} | {cell("rps", 1)} | '
                                  f'{cell("p99_ms", 2)} | {cell("app_cpu_percent", 0)} | {cell("app_cpu_ms_per_request", 3)} | '
                                  f'{cell("peak_app_memory_mib", 1)} | {ram} |'))
            if table:
                lines += [title, '',
                          '| Runner | Workers serve | Workers per CPU | RPS | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) | MiB per 1,000 RPS |',
                          '|---|---|---:|---:|---:|---:|---:|---:|---:|']
                lines += [line for _, line in table] + ['']
    lines.append('⚠ A trial had failed requests or errors.')
    RESULTS.mkdir(parents=True, exist_ok=True)
    (RESULTS / 'summary.md').write_text('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
