#!/usr/bin/env python3
"""Queue workers: what coroutines change once the handler of a message waits for something slow.

The same messages, from the same Redis, are handled in one CPU by:

  symfony-coroutines  one messenger:consume --concurrency=N in a task worker of swoole-bundle, a coroutine a message
  symfony-processes   N times messenger:consume, as a supervisor runs them
  symfony-parallel    one messenger:consume --concurrency=N as Symfony ships it: N child processes (amphp/parallel)
  symfony-threads     the same with the parallel extension, which amphp/parallel then uses: N threads, on thread-safe PHP
  laravel-coroutines  one nitro:work --concurrency=N of Nitromethane, a coroutine a job
  laravel-processes   N times queue:work, as a supervisor or Horizon runs them

Experiments (symfony-messenger/src/WorkHandler.php has the work):

  backlog      as many messages as should take about 12 s, all queued before the workers may start: messages a second.
               `http` waits for a service, `db` for a query, `mixed` for two calls and a query; `cpu` computes, and is
               the control: coroutines have nothing to offer there
  drain        3,000 messages of 200 ms, by the clock
  arrivals     40 messages a second for 30 s, and how long each takes from being sent to being done: all of them
               200 ms, or 20 ms with every tenth taking 3 s
  connections  200 messages at once over 5 to 200 database connections

Every message writes a row when it is done. A measurement counts only if each message has exactly one, and the queue
is empty.

Needs a Linux host (it reads the containers' cgroups). README.md has the command for Docker on a Mac.
"""

import argparse
import importlib.util
import json
import os
import pathlib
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


multicpu, charts = load('benchmark_multicpu', 'run-multicpu.py'), load('benchmark_charts', 'charts.py')
ci = multicpu.ci
RESULTS = ROOT / os.environ.get('QUEUE_RESULTS', 'results/queues')
RUNNERS = {
    'symfony-coroutines': dict(service='symfony-messenger-coroutines', mode='coroutines', label='Symfony, coroutines (swoole-bundle)'),
    'symfony-processes': dict(service='symfony-messenger', mode='processes', label='Symfony, messenger:consume processes'),
    'symfony-parallel': dict(service='symfony-messenger', mode='parallel', label='Symfony, --concurrency with child processes'),
    'symfony-threads': dict(service='symfony-messenger-threads', mode='threads', label='Symfony, --concurrency with threads (ext-parallel)'),
    'laravel-coroutines': dict(service='laravel-queue-coroutines', mode='coroutines', label='Laravel, coroutines (Nitromethane)'),
    'laravel-processes': dict(service='laravel-queue', mode='processes', label='Laravel, queue:work processes'),
}
WAIT_MS, HASHES, BACKLOG_SECONDS, DRAIN = 200, 20000, 12, 3000
ARRIVAL_RATE, ARRIVAL_SECONDS = 40, 30
ARRIVALS = {'steady': dict(amount=200), 'slow': dict(amount=20, slow_every=10, slow_amount=3000)}
# (experiment, detail, runner, how many messages at once)
PLAN = [
    *[('backlog', 'http', runner, n) for runner in ('symfony-coroutines', 'laravel-coroutines') for n in (10, 50, 100, 200, 500, 1000)],
    ('backlog', 'http', 'symfony-processes', 200),
    *[('backlog', 'http', runner, n) for runner in ('symfony-processes', 'laravel-processes') for n in (1, 10, 50, 100)],
    *[('backlog', 'http', 'symfony-parallel', n) for n in (10, 50, 100)],
    *[('backlog', 'http', 'symfony-threads', n) for n in (10, 50, 100, 200, 500, 1000)],
    *[('backlog', kind, runner, n) for kind in ('db', 'mixed') for runner, n in (
        ('symfony-coroutines', 100), ('symfony-processes', 10), ('symfony-processes', 100), ('symfony-parallel', 100),
        ('symfony-threads', 100), ('laravel-coroutines', 100), ('laravel-processes', 10), ('laravel-processes', 100))],
    *[('backlog', 'cpu', runner, n) for runner, n in (
        ('symfony-coroutines', 50), ('symfony-processes', 1), ('symfony-processes', 10), ('symfony-parallel', 10),
        ('symfony-threads', 10), ('laravel-coroutines', 50), ('laravel-processes', 1), ('laravel-processes', 10))],
    *[('drain', 'http', runner, n) for runner, n in (
        ('symfony-coroutines', 100), ('symfony-processes', 10), ('symfony-processes', 100), ('symfony-parallel', 100),
        ('symfony-threads', 100), ('laravel-coroutines', 100), ('laravel-processes', 10), ('laravel-processes', 100))],
    *[('arrivals', state, runner, n) for state in ARRIVALS for runner, n in (
        ('symfony-coroutines', 50), ('symfony-processes', 10), ('symfony-processes', 50), ('symfony-parallel', 50),
        ('symfony-threads', 50), ('laravel-coroutines', 50), ('laravel-processes', 10), ('laravel-processes', 50))],
    *[('connections', str(n), runner, 200) for runner in ('symfony-coroutines', 'laravel-coroutines') for n in (5, 20, 200)],
]
TABLE = '''CREATE TABLE IF NOT EXISTS handled (id INT AUTO_INCREMENT PRIMARY KEY, message INT NOT NULL, kind VARCHAR(8) NOT NULL,
amount INT NOT NULL, sent_at DOUBLE NOT NULL, started_at DOUBLE NOT NULL, finished_at DOUBLE NOT NULL, pid INT NOT NULL)'''


def container(service):
    return ci.compose('ps', '-q', service, capture_output=True).stdout.strip()


def execute(target, *command):
    return ci.run('docker', 'exec', target, *command, capture_output=True).stdout


class Stack:
    """The database, the queue and the senders, which stay up; the workers come and go."""

    def __init__(self):
        ci.compose('up', '-d', '--no-build', '--wait', 'queue-db', 'queue-redis', capture_output=True)
        ci.compose('up', '-d', '--no-build', 'slow-api', 'symfony-producer', 'laravel-producer', capture_output=True)
        self.db, self.redis = container('queue-db'), container('queue-redis')
        self.producers = {'symfony': (container('symfony-producer'), 'bin/console'), 'laravel': (container('laravel-producer'), 'artisan')}
        self.sql(TABLE)

    def sql(self, query, user='benchmark'):
        password = 'benchmark' if user == 'benchmark' else 'benchmark-root'
        out = execute(self.db, 'mysql', f'-u{user}', f'-p{password}', '-N', '-B', 'benchmark', '-e', query)
        return [line.split('\t') for line in out.splitlines()]

    def handled(self):
        return int(self.sql('SELECT COUNT(*) FROM handled')[0][0])

    def connections(self):
        """The workers' sessions: those that did not come from the database's own container."""
        return int(self.sql("SELECT COUNT(*) FROM information_schema.processlist WHERE user = 'benchmark' "
                            "AND host NOT LIKE 'localhost%' AND host NOT LIKE '127.0.0.1%'", user='root')[0][0])

    def queued(self, family):
        cli = lambda *command: int(execute(self.redis, 'redis-cli', *command).strip())
        if family == 'symfony':
            return cli('xlen', 'messages')
        name = 'laravel-database-queues:default'
        return cli('llen', name) + cli('zcard', name + ':reserved') + cli('zcard', name + ':delayed')

    def clients(self):
        """The connections to Redis: all but this command's. A sender has one while it sends."""
        return int(next(line for line in execute(self.redis, 'redis-cli', 'info', 'clients').splitlines()
                        if line.startswith('connected_clients')).split(':')[1]) - 1

    def send(self, family, count, kind, amount, rate=0, slow_every=0, slow_amount=0):
        target, console = self.producers[family]
        return subprocess.Popen(['docker', 'exec', target, 'php', console, 'benchmark:enqueue', str(count), kind, str(amount),
                                 f'--rate={rate}', f'--slow-every={slow_every}', f'--slow-amount={slow_amount}'])

    def sent(self, *args, **kwargs):
        if self.send(*args, **kwargs).wait():
            raise RuntimeError('The messages could not be sent')


def until(condition, seconds, what, pause=0.25):
    deadline = time.monotonic() + seconds
    while not condition():
        if time.monotonic() > deadline:
            raise TimeoutError(f'{what}: not within {seconds} s')
        time.sleep(pause)


def processes(cgroup):
    """The PHP processes in the container, without the shell that started them."""
    names = []
    for pid in (cgroup / 'cgroup.procs').read_text().split():
        try:
            names.append(pathlib.Path(f'/proc/{pid}/comm').read_text().strip())
        except OSError:
            pass
    return sum(name != 'sh' for name in names)


def waiting(experiment, detail, workers):
    """What the messages of a step do, how many there are, and what is special about them."""
    kind = {'arrivals': 'http', 'connections': 'http', 'drain': 'http'}.get(experiment, detail)
    if experiment == 'arrivals':
        count = ARRIVAL_RATE * ARRIVAL_SECONDS
    elif experiment == 'drain':
        count = DRAIN
    else:
        count = 400 if kind == 'cpu' else min(BACKLOG_SECONDS * 1000 // WAIT_MS * workers, 20000)
    return dict(kind=kind, amount=HASHES if kind == 'cpu' else WAIT_MS, count=count,
                warm_up=20 * max(1, workers // 2) if kind == 'cpu' else max(3 * workers, 20),
                environment={'CONNECTIONS': detail if experiment == 'connections' else '0'},
                # How the messages arrive, when they are not all queued beforehand.
                arrivals=dict(rate=ARRIVAL_RATE, **ARRIVALS[detail]) if experiment == 'arrivals' else None)


def measure(stack, experiment, detail, runner, workers, trial, work=waiting):
    spec, job = RUNNERS[runner], work(experiment, detail, workers)
    family, service = runner.split('-')[0], spec['service']
    os.environ.update(MODE=spec['mode'], WORKERS=str(workers), **job['environment'])
    execute(stack.redis, 'redis-cli', 'flushall')
    stack.sql('TRUNCATE handled')
    ci.compose('up', '-d', '--no-build', '--force-recreate', '--no-deps', service, capture_output=True)
    app = container(service)
    cgroup = ci.container_cgroup(service)
    kind, amount, count = job['kind'], job['amount'], job['count']

    # Warm up until every process has booted, connected and handled something.
    expected = 1 if spec['mode'] == 'coroutines' else workers
    warm = 0
    deadline = time.monotonic() + 240
    while True:
        stack.sent(family, job['warm_up'], kind, amount)
        warm += job['warm_up']
        until(lambda: stack.handled() >= warm, 180, f'{runner} x{workers}: warm-up')
        if int(stack.sql('SELECT COUNT(DISTINCT pid) FROM handled')[0][0]) >= expected:
            break
        if time.monotonic() > deadline:
            raise TimeoutError(f'{runner} x{workers}: not every process took a message')
    until(lambda: stack.queued(family) == 0, 10, 'the queue after the warm-up')
    before, started = ci.cpu_usec(cgroup), time.monotonic()
    time.sleep(3)
    idle = (ci.cpu_usec(cgroup) - before) / 1e4 / (time.monotonic() - started)
    stack.sql('TRUNCATE handled')
    if 'reset' in job:
        job['reset'](stack)

    sender = None
    if job['arrivals']:
        before = ci.cpu_usec(cgroup)
        sender = stack.send(family, count, kind, **job['arrivals'])
    else:
        # The workers are frozen while the queue fills, so that they start on all of it at once, booted and connected.
        ci.run('docker', 'pause', app, capture_output=True)
        stack.sent(family, count, kind, amount)
        before = ci.cpu_usec(cgroup)
        ci.run('docker', 'unpause', app, capture_output=True)
    peak = clients = connections = running = 0
    deadline = time.monotonic() + 240
    while True:
        peak, running = max(peak, ci.memory_mib(cgroup)), max(running, processes(cgroup))
        clients, connections = max(clients, stack.clients()), max(connections, stack.connections())
        if stack.handled() >= count:
            break
        if time.monotonic() > deadline:
            raise TimeoutError(f'{runner} x{workers} {experiment} {detail}: {stack.handled()} of {count} messages after 240 s')
        time.sleep(0.4)
    cpu = ci.cpu_usec(cgroup) - before
    if sender and sender.wait():
        raise RuntimeError('The messages could not be sent')
    until(lambda: stack.queued(family) == 0, 10, 'the queue after the messages')
    time.sleep(0.5)
    rows = [(int(message), int(amount_), *map(float, times)) for message, amount_, *times in stack.sql(
        'SELECT message, amount, sent_at, started_at, finished_at FROM handled')]
    if len(rows) != count or {row[0] for row in rows} != set(range(1, count + 1)):
        raise ValueError(f'{runner} x{workers}: {count} messages sent, {len(rows)} handled, {len({row[0] for row in rows})} different ones')
    if 'check' in job:
        job['check'](stack, count)
    seconds = max(row[4] for row in rows) - min(row[3] for row in rows)
    # Where some messages are slow, the interesting ones are the others.
    waited = sorted(1000 * (row[4] - row[2]) for row in rows if not (job['arrivals'] or {}).get('slow_every') or row[1] == job['arrivals']['amount'])
    result = dict(experiment=experiment, detail=detail, runner=runner, workers=workers, trial=trial, messages=count, seconds=seconds,
                  rate=count / seconds, cpu_ms=cpu / 1000 / count, idle_cpu_percent=idle, memory_mib=peak, processes=running,
                  db_connections=connections, redis_connections=clients - (1 if sender else 0),
                  p50_ms=waited[len(waited) // 2], p99_ms=waited[int(len(waited) * 0.99)])
    return result


def environment():
    """The machine, and the versions that ran, from the images themselves."""
    lines = [ci.run('lscpu', capture_output=True).stdout.strip()]
    for image, console, packages in (
            ('chirper-queues-symfony:processes', 'php', 'symfony/messenger|symfony/redis-messenger|symfony/http-client|amphp/parallel|doctrine/dbal'),
            ('chirper-queues-symfony:threads', 'php', 'symfony/messenger|symfony/redis-messenger|symfony/http-client|amphp/parallel|doctrine/dbal'),
            ('chirper-queues-symfony:coroutines', 'php', 'swoole-bundle/|symfony/messenger|lisachenko/z-engine|openswoole/core'),
            ('chirper-queues-laravel', 'php', 'laravel/framework'),
            ('chirper-queues-laravel:coroutines', 'php', 'laravel/framework|swoole-bundle/')):
        script = (f'{console} -r \'echo "PHP ", PHP_VERSION; foreach (["redis", "openswoole", "parallel"] as $e) if (extension_loaded($e)) echo ", $e ", phpversion($e);\';'
                  'echo; php -r \'foreach (json_decode(file_get_contents("vendor/composer/installed.json"), true)["packages"] as $p) '
                  f'if (preg_match("~^({packages})~", $p["name"])) echo "  ", $p["name"], " ", $p["version"], " ", substr($p["source"]["reference"] ?? $p["dist"]["reference"] ?? "", 0, 10), "\\n";\'')
        lines += ['', image, ci.run('docker', 'run', '--rm', '--entrypoint', 'sh', image, '-c', script, capture_output=True).stdout.strip()]
    return '\n'.join(lines) + '\n'


def main(plan=PLAN, results=RESULTS, work=waiting, report=None, prepare=None, beside=(), description=__doc__):
    """beside: services that run next to the database, as well as those every plan needs."""
    report = report or write_report
    parser = argparse.ArgumentParser(description=description, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--trials', type=int, default=3)
    parser.add_argument('--trial', type=int, help='run this trial alone')
    parser.add_argument('--prebuilt', action='store_true')
    parser.add_argument('--only', help='experiment, or experiment:detail, or experiment:detail:runner; several with commas')
    parser.add_argument('--workers', type=int, help='only the measurements with this many')
    parser.add_argument('--summarize-dir', type=pathlib.Path)
    args = parser.parse_args()
    if args.summarize_dir:
        report([row for path in args.summarize_dir.rglob('trials.json') for row in json.loads(path.read_text())], args.summarize_dir)
        return
    os.environ.setdefault('COMPOSE_PROJECT_NAME', 'chirper-queues')
    results.mkdir(parents=True, exist_ok=True)
    # The workers have a CPU of their own; everything they wait for is on others.
    application, _, rest = os.environ.get('QUEUE_CPUS', f'{multicpu.APPLICATION_CPUSET[1]} {multicpu.DATABASE_CPUSET}').partition(' ')
    path, rows = results / 'trials.json', []
    if path.exists():
        rows = json.loads(path.read_text())
    done = {(row['trial'], row['experiment'], row['detail'], row['runner'], row['workers']) for row in rows}
    plan = [step for step in plan if not args.only or any(':'.join(step[:3]).startswith(prefix) for prefix in args.only.split(','))]
    plan = [step for step in plan if not args.workers or step[3] == args.workers]
    with tempfile.TemporaryDirectory(dir=results) as temporary:
        override = pathlib.Path(temporary) / 'resources.json'
        services = {name: {'cpus': 1, 'cpuset': application} for name in {spec['service'] for spec in RUNNERS.values()}}
        services |= {name: {'cpuset': rest} for name in ('queue-db', 'queue-redis', 'slow-api', 'symfony-producer', 'laravel-producer', *beside)}
        override.write_text(json.dumps({'services': services}))
        ci.COMPOSE = ['docker', 'compose', '-f', str(ROOT / 'compose.queues.yaml'), '-f', str(override)]
        if not args.prebuilt:
            ci.compose('build')
        (results / 'environment.txt').write_text(environment() + f'\nCPUs: {application} for the workers, {rest} for the rest\n'
                                                 + (f"Measured on: {os.environ['QUEUE_MACHINE']}\n" if os.environ.get('QUEUE_MACHINE') else ''))
        try:
            stack = Stack()
            if beside:
                ci.compose('up', '-d', '--no-build', *beside, capture_output=True)
            if prepare:
                prepare(stack)
            for trial in [args.trial] if args.trial else range(1, args.trials + 1):
                # Another order each time, so that no runner always has the same moment of the machine.
                order = plan[(trial - 1) * len(plan) // 3:] + plan[:(trial - 1) * len(plan) // 3]
                for step in order:
                    if (trial, *step) in done:
                        continue
                    try:
                        row = measure(stack, *step, trial, work)
                    except Exception:
                        log = ci.compose('logs', '--no-color', RUNNERS[step[2]]['service'], capture_output=True).stdout
                        (results / 'failed.log').write_text(log[-20000:])
                        raise
                    finally:
                        ci.compose('kill', RUNNERS[step[2]]['service'], capture_output=True)
                        ci.compose('rm', '-f', RUNNERS[step[2]]['service'], capture_output=True)
                    row['load'] = os.getloadavg()[0]
                    rows.append(row)
                    print(json.dumps(row), flush=True)
                    path.write_text(json.dumps(rows, indent=2) + '\n')
        finally:
            ci.compose('down', '--remove-orphans', '--volumes', capture_output=True)
    report(rows, results)


def medians(rows, plan):
    """One row for each step of the plan that was measured: the medians of its trials."""
    metrics = ('rate', 'seconds', 'cpu_ms', 'idle_cpu_percent', 'memory_mib', 'processes', 'db_connections', 'redis_connections', 'p50_ms', 'p99_ms')
    data = []
    for experiment, detail, runner, workers in plan:
        trials = [row for row in rows if (row['experiment'], row['detail'], row['runner'], row['workers']) == (experiment, detail, runner, workers)]
        if trials:
            data.append(dict(experiment=experiment, detail=detail, runner=runner, label=RUNNERS[runner]['label'], workers=workers, trials=len(trials),
                             **{metric: statistics.median(row[metric] for row in trials) for metric in metrics},
                             # The lowest and the highest trial of what the tables lead with.
                             **{f'{metric}_{edge}': pick(row[metric] for row in trials) for metric in ('rate', 'seconds', 'p99_ms')
                                for edge, pick in (('min', min), ('max', max))}))
    return data


def select(data, experiment, detail=None, runner=None, workers=None):
    order = list(RUNNERS)
    return sorted((row for row in data if row['experiment'] == experiment and detail in (None, row['detail'])
                   and runner in (None, row['runner']) and workers in (None, row['workers'])), key=lambda row: (order.index(row['runner']), row['workers']))


def took(ms):
    return f'{ms / 1000:.1f} s' if ms >= 1000 else f'{ms:.0f} ms'


def spread(row, metric, form='{:,.0f}'):
    low, high = form.format(row[metric + '_min']), form.format(row[metric + '_max'])
    return form.format(row[metric]) + (f' ({low}–{high})' if low != high else '')


def write_report(rows, directory):
    """summary.md for the README and the site, data.json with its medians, and the charts."""
    data = medians(rows, PLAN)

    def find(*where):
        return select(data, *where)

    def one(*where):
        return next(iter(find(*where)), None)

    def table(selected, first=()):
        lines = ['| Workers | At once | ' + ''.join(f'{name} | ' for name, _ in first) + 'Messages/s | CPU per message | Peak RAM (MiB) | Processes | DB connections | Redis connections |',
                 '|---|---:|' + '---|' * len(first) + '---:|---:|---:|---:|---:|---:|']
        return lines + [f'| {row["label"]} | {row["workers"]:,} | ' + ''.join(f'{value(row)} | ' for _, value in first)
                        + f'{spread(row, "rate", "{:,.0f}" if row["rate"] >= 100 else "{:,.1f}")} | {row["cpu_ms"]:.2f} ms | {row["memory_mib"]:,.0f} | {row["processes"]:.0f} | '
                        f'{row["db_connections"]:.0f} | {row["redis_connections"]:.0f} |' for row in selected]

    lines = ['A queue worker handles one message at a time. When the message waits, for a payment provider, a mail server or a slow query, so does the '
             'worker, and the answer is to run more of them. With coroutines one worker process handles many messages at once. These benchmarks measure '
             'what that changes: the same messages from the same Redis, in one CPU.', '', machine(directory), '',
             'Six ways to handle N messages at once:', '',
             '- **Symfony, coroutines (swoole-bundle):** one `messenger:consume --concurrency=N` in a task worker of swoole-bundle, on OpenSwoole. '
             'Its container has four processes: the consumer, and the master, manager and HTTP worker of the server it runs in.',
             '- **Symfony, messenger:consume processes:** N ordinary workers, as a supervisor runs them.',
             '- **Symfony, --concurrency with child processes:** the same option as Symfony ships it: one consumer that hands its messages to N child processes (amphp/parallel).',
             '- **Symfony, --concurrency with threads (ext-parallel):** the same again, on thread-safe PHP with the parallel extension: amphp/parallel then starts N threads in one process.',
             '- **Laravel, coroutines (Nitromethane):** one `nitro:work --concurrency=N` of laravel-nitromethane, on OpenSwoole: one process.',
             '- **Laravel, queue:work processes:** N ordinary workers. Horizon starts the same ones, and two processes of its own.', '',
             'The experiments are chosen for what coroutines are for: messages that wait. A message that computes gains nothing, and the last experiment shows that.', '',
             '### In short', '']
    co = one('backlog', 'http', 'symfony-coroutines', 100)
    plain, laravel = one('backlog', 'http', 'symfony-processes', 100), one('backlog', 'http', 'laravel-processes', 100)
    if co and plain and laravel:
        lines += [f'- **100 messages at once, each waiting 200 ms:** one coroutine consumer handles {co["rate"]:,.0f} messages a second in {co["memory_mib"]:,.0f} MiB. '
                  f'100 Symfony workers handle {plain["rate"]:,.0f} in {plain["memory_mib"]:,.0f} MiB, and 100 Laravel workers {laravel["rate"]:,.0f} in {laravel["memory_mib"]:,.0f} MiB. '
                  'What coroutines save is processes and memory: at the same number of messages at once, the speed is about the same.']
    nitro, threads, children = (one('backlog', 'http', runner, 100) for runner in ('laravel-coroutines', 'symfony-threads', 'symfony-parallel'))
    if nitro:
        lines += [f'- **The same in Laravel:** one coroutine worker handles {nitro["rate"]:,.0f} jobs a second in {nitro["memory_mib"]:,.0f} MiB.']
    if threads and children:
        lines += [f'- **Symfony\'s own `--concurrency=100`:** {threads["rate"]:,.0f} a second in {threads["memory_mib"]:,.0f} MiB with threads, {children["rate"]:,.0f} in {children["memory_mib"]:,.0f} MiB with '
                  'child processes. Threads save most of the memory as well, but need thread-safe PHP and the parallel extension.']
    best = max(find('backlog', 'http', 'symfony-coroutines'), key=lambda row: row['rate'], default=None)
    most = max(find('backlog', 'http', 'symfony-processes'), key=lambda row: row['workers'], default=None)
    nitro_best = max(find('backlog', 'http', 'laravel-coroutines'), key=lambda row: row['rate'], default=None)
    threads_best = max(find('backlog', 'http', 'symfony-threads'), key=lambda row: row['rate'], default=None)
    if best and most:
        lines += [f'- **How far one CPU goes:** one coroutine consumer with {best["workers"]:,} messages at once handles {best["rate"]:,.0f} a second in {best["memory_mib"]:,.0f} MiB. '
                  f'{most["workers"]} Symfony workers handle {most["rate"]:,.0f} in {most["memory_mib"]:,.0f} MiB; more were not tried.'
                  + (f' Threads get to {threads_best["rate"]:,.0f} with {threads_best["workers"]:,} of them, in {threads_best["memory_mib"]:,.0f} MiB.' if threads_best else '')
                  + (f' In Laravel, one coroutine worker gets to {nitro_best["rate"]:,.0f} with {nitro_best["workers"]:,} at once.' if nitro_best else '')]
    co, plain = one('drain', 'http', 'symfony-coroutines'), one('drain', 'http', 'symfony-processes', 10)
    if co and plain:
        lines += [f'- **A backlog of {DRAIN:,} messages:** gone in {co["seconds"]:.0f} seconds with one coroutine consumer ({co["memory_mib"]:,.0f} MiB), in {plain["seconds"]:.0f} with 10 '
                  f'ordinary workers ({plain["memory_mib"]:,.0f} MiB).']
    co, few, many = (one('arrivals', 'slow', *who) for who in (('symfony-coroutines', 50), ('symfony-processes', 10), ('symfony-processes', 50)))
    if co and few and many:
        lines += [f'- **One message in ten takes 3 seconds:** half of the others are done within {took(co["p50_ms"])} with coroutines, {took(few["p50_ms"])} with 10 ordinary workers '
                  f'and {took(many["p50_ms"])} with 50, which take {many["memory_mib"]:,.0f} MiB where the coroutine consumer takes {co["memory_mib"]:,.0f}.']
    co, plain = one('backlog', 'cpu', 'symfony-coroutines'), one('backlog', 'cpu', 'symfony-processes', 1)
    if co and plain:
        lines += [f'- **Messages that only compute:** {co["rate"]:.0f} a second with coroutines, {plain["rate"]:.0f} with one ordinary worker. Coroutines do not help there.']
    lines.append('')

    lines += ['### The measurements', '', '#### Waiting for another service', '',
              f'Every message calls a service that takes {WAIT_MS} ms, then writes a row. The most anyone could handle is five messages a second for each one handled at once: '
              '500 a second at 100. The queue is full before the workers may start, so what is measured is how fast they empty it. '
              'Coroutines and threads were measured with up to 1,000 at once, ordinary Symfony workers with up to 200, child processes and Laravel\'s workers with up to 100: '
              'a line that ends there is where the benchmark stops, not a limit of the setup.', '',
              *table(find('backlog', 'http')), '', '![](charts/concurrency.svg)', '']
    kinds = {'db': 'one query of 200 ms', 'mixed': 'a call, a query and a call'}
    lines += ['#### Waiting for the database, and waiting several times', '',
              'The same 200 ms in another shape: as one slow query, and as a call of 100 ms, a query of 50 ms and a call of 50 ms, one after the other. '
              'A message in a slow query needs a database connection of its own, with coroutines as with processes.', '',
              *table(find('backlog', 'db') + find('backlog', 'mixed'), [('Each message waits for', lambda row: kinds[row['detail']])]), '', '![](charts/waits.svg)', '']
    lines += [f'#### A backlog of {DRAIN:,} messages', '', f'How long until the last of {DRAIN:,} messages is done. Each waits {WAIT_MS} ms for a service.', '',
              '| Workers | At once | Queue empty after | Peak RAM (MiB) | Processes |', '|---|---:|---:|---:|---:|']
    lines += [f'| {row["label"]} | {row["workers"]} | {spread(row, "seconds", "{:.1f}")} s | {row["memory_mib"]:,.0f} | {row["processes"]:.0f} |' for row in find('drain')]
    lines += ['', '![](charts/drain.svg)', '']
    lines += ['#### How long a message takes', '',
              f'{ARRIVAL_RATE} messages a second for {ARRIVAL_SECONDS} seconds, and the time from sending one to its being done. First every message waits 200 ms, which keeps eight workers busy. '
              'Then most wait 20 ms and one in ten waits 3 seconds, which keeps thirteen busy: ten workers fall behind, and the quick messages queue behind the slow ones. '
              'The numbers of the second case are the quick messages\'. '
              'Fifty ordinary workers keep up as well, with a lower p99 than coroutines, for the memory of fifty. '
              'Nitromethane\'s worker looks at an empty queue every 100 ms (`--sleep=0.1`), as each ordinary worker does, but there is only one of it, and that wait is in its numbers.', '',
              '| Workers | At once | Messages | p50 | p99 | Peak RAM (MiB) |', '|---|---:|---|---:|---:|---:|']
    lines += [f'| {row["label"]} | {row["workers"]} | {"all 200 ms" if state == "steady" else "20 ms, beside one in ten of 3 s"} | {took(row["p50_ms"])} | {took(row["p99_ms"])} | {row["memory_mib"]:,.0f} |'
              for state in ARRIVALS for row in find('arrivals', state)]
    lines += ['', '![](charts/arrivals.svg)', '']
    lines += ['#### How many database connections 200 coroutines need', '',
              f'200 messages at once, which wait {WAIT_MS} ms for a service and then write a row. The consumer may open this many database connections, and a message that needs one while all '
              'are in use waits for it. So messages that wait for something other than the database do not need a connection each; those in a slow query do. Symfony\'s consumer opened one more than allowed.', '',
              '| Workers | Connections allowed | Open | Messages/s | Peak RAM (MiB) |', '|---|---:|---:|---:|---:|']
    lines += [f'| {row["label"]} | {row["detail"]} | {row["db_connections"]:.0f} | {spread(row, "rate")} | {row["memory_mib"]:,.0f} |' for row in sorted(find('connections'), key=lambda row: (list(RUNNERS).index(row['runner']), int(row['detail'])))]
    lines += ['', '#### The control: messages that compute', '',
              f'Every message computes {HASHES:,} hashes and waits for nothing but the row it writes. One CPU has the same work to do in every setup, and more messages at once do not make it faster.', '',
              *table(find('backlog', 'cpu')), '', '![](charts/cpu.svg)', '',
              f'Medians of {statistics.mode(row["trials"] for row in data)} trials, with the lowest and highest in brackets where they differ. Every message writes a row when it is done, and a measurement counts '
              'only if each message sent has exactly one row and the queue is empty. The workers are booted, connected and warmed up first. Memory is the container\'s peak, processes are its PHP '
              'processes, and CPU is all the container used, divided by its messages. Ordinary workers run without OPcache, PHP\'s default on the command line: with it and its JIT they took more '
              'memory and more CPU per message here. The coroutine workers and the threads, one process each, run with both.']
    (RESULTS / 'charts').mkdir(parents=True, exist_ok=True)
    (RESULTS / 'summary.md').write_text('\n'.join(lines) + '\n')
    (RESULTS / 'data.json').write_text(json.dumps({'rows': data}, indent=1) + '\n')
    for file, svg in charts.queues(data, {name: spec['label'] for name, spec in RUNNERS.items()}).items():
        (RESULTS / 'charts' / file).write_text(svg)
    print('\n'.join(lines))


def machine(directory):
    """What it was measured on: the machine named with QUEUE_MACHINE, or the CPU model of the hosts."""
    named = {line.split(':', 1)[1].strip() for path in directory.rglob('environment.txt') for line in path.read_text().splitlines()
             if line.startswith('Measured on:')}
    return f'Measured on {named.pop()}.' if len(named) == 1 else multicpu.machine(directory)


if __name__ == '__main__':
    main()
