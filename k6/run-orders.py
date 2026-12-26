#!/usr/bin/env python3
"""Queue workers with ordinary messages: a few SQL queries and a little work in a model, and nothing slow to wait for.

Every message prices an order: it reads the order with its customer and its five lines with their products, computes
discounts, VAT, shipping and the total in the model, and saves the order in a transaction. Symfony does it with Doctrine
entities (symfony-messenger/src/ProcessOrderHandler.php), Laravel with Eloquent (laravel-queue/app/Jobs/ProcessOrder.php).

The workers, the queue and the way it is measured are those of k6/run-queues.py. Experiments:

  backlog   up to 10,000 orders, all queued before the workers may start: messages a second, by how many are handled at
            once, with the database on the same host, 250 us and 1 ms away
  arrivals  100 orders a second for 30 s with the database 250 us away: how long each takes from being sent to being
            done, and the CPU and the memory that takes
  defaults  the backlog again for workers of many processes, without OPcache and its JIT, as PHP's command line has it.
            Everything else here runs with both, which is faster for these messages

A measurement counts only if every message was handled exactly once and every order has the right total, which the
database computes again by itself.
"""

import importlib.util
import json
import os
import pathlib
import statistics

ROOT = pathlib.Path(__file__).resolve().parents[1]
specification = importlib.util.spec_from_file_location('benchmark_queues', ROOT / 'k6/run-queues.py')
queues = importlib.util.module_from_spec(specification)
specification.loader.exec_module(queues)

RESULTS = ROOT / os.environ.get('ORDER_RESULTS', 'results/orders')
RUNNERS, charts = queues.RUNNERS, queues.charts
DISTANCES = {'0us': 'same host', '250us': '250 µs away', '1000us': '1 ms away'}
# Symfony hands messages to child processes or threads from two on.
AT_ONCE = {'coroutines': (1, 2, 5, 10, 20, 50), 'processes': (1, 2, 5, 10, 20, 50), 'parallel': (2, 5, 10, 20, 50), 'threads': (2, 5, 10, 20, 50)}
RATE, SECONDS = 100, 30
PLAN = [
    *[('backlog', distance, runner, n) for distance in DISTANCES for runner, spec in RUNNERS.items() for n in AT_ONCE[spec['mode']]],
    *[('arrivals', '250us', runner, n) for runner, n in (
        ('symfony-coroutines', 10), ('symfony-processes', 2), ('symfony-processes', 10), ('symfony-parallel', 10), ('symfony-threads', 10),
        ('laravel-coroutines', 10), ('laravel-processes', 2), ('laravel-processes', 10))],
    *[('defaults', '250us', runner, 10) for runner in ('symfony-processes', 'symfony-parallel', 'laravel-processes')],
]
ORDERS, CUSTOMERS, PRODUCTS, LINES = 10000, 1000, 2000, 5
SCHEMA = [
    'CREATE TABLE customers (id INT PRIMARY KEY, name VARCHAR(100) NOT NULL, email VARCHAR(100) NOT NULL, tier VARCHAR(10) NOT NULL)',
    'CREATE TABLE products (id INT PRIMARY KEY, name VARCHAR(100) NOT NULL, price_cents INT NOT NULL, vat_percent INT NOT NULL, weight_grams INT NOT NULL)',
    '''CREATE TABLE orders (id INT PRIMARY KEY, customer_id INT NOT NULL, status VARCHAR(10) NOT NULL DEFAULT 'new', net_cents INT NOT NULL DEFAULT 0,
       discount_cents INT NOT NULL DEFAULT 0, vat_cents INT NOT NULL DEFAULT 0, shipping_cents INT NOT NULL DEFAULT 0, total_cents INT NOT NULL DEFAULT 0,
       priced_at DATETIME NULL, FOREIGN KEY (customer_id) REFERENCES customers (id))''',
    '''CREATE TABLE order_lines (id INT AUTO_INCREMENT PRIMARY KEY, order_id INT NOT NULL, product_id INT NOT NULL, quantity INT NOT NULL,
       FOREIGN KEY (order_id) REFERENCES orders (id), FOREIGN KEY (product_id) REFERENCES products (id))''',
]
# CRC32 for numbers that look random and are the same every time.
SEED = [
    f"INSERT INTO customers SELECT n, CONCAT('Customer ', n), CONCAT('customer', n, '@example.com'), ELT(1 + n % 3, 'standard', 'silver', 'gold') FROM ({{numbers:{CUSTOMERS}}}) s",
    f"INSERT INTO products SELECT n, CONCAT('Product ', n), 199 + CRC32(CONCAT('p', n)) % 4800, ELT(1 + n % 3, 21, 15, 10), 50 + CRC32(CONCAT('w', n)) % 1500 FROM ({{numbers:{PRODUCTS}}}) s",
    f"INSERT INTO orders (id, customer_id) SELECT n, 1 + CRC32(CONCAT('c', n)) % {CUSTOMERS} FROM ({{numbers:{ORDERS}}}) s",
    f"INSERT INTO order_lines (order_id, product_id, quantity) SELECT 1 + (n - 1) DIV {LINES}, 1 + CRC32(CONCAT('l', n)) % {PRODUCTS}, 1 + CRC32(CONCAT('q', n)) % 12 FROM ({{numbers:{ORDERS * LINES}}}) s ORDER BY n",
]
# What the models compute, computed by the database: the orders that are not priced, or not right.
WRONG = '''SELECT COUNT(*) FROM orders o JOIN (
    SELECT id, SUM(net) AS net, SUM(gross - net) AS discount, SUM(net * vat_percent DIV 100) AS vat, SUM(weight) AS weight FROM (
        SELECT o.id, p.vat_percent, p.price_cents * l.quantity AS gross, p.weight_grams * l.quantity AS weight,
               p.price_cents * l.quantity - p.price_cents * l.quantity * (CASE c.tier WHEN 'gold' THEN 7 WHEN 'silver' THEN 3 ELSE 0 END
                   + CASE WHEN l.quantity >= 10 THEN 10 WHEN l.quantity >= 5 THEN 5 ELSE 0 END) DIV 100 AS net
        FROM orders o JOIN customers c ON c.id = o.customer_id JOIN order_lines l ON l.order_id = o.id JOIN products p ON p.id = l.product_id
        WHERE o.id <= {count}) priced_lines GROUP BY id) t ON t.id = o.id
WHERE NOT (o.status = 'priced' AND o.priced_at IS NOT NULL AND o.net_cents = t.net AND o.discount_cents = t.discount AND o.vat_cents = t.vat
    AND o.shipping_cents = IF(t.net >= 10000, 0, 490 + 100 * (t.weight DIV 1000)) AND o.total_cents = o.net_cents + o.vat_cents + o.shipping_cents)'''


def prepare(stack):
    """The shop: customers, products, and orders of five lines each."""
    def numbers(count):
        return f'WITH RECURSIVE s (n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM s WHERE n < {count}) SELECT n FROM s'

    for statement in SCHEMA:
        stack.sql(statement)
    for statement in SEED:
        head, count, tail = statement.partition('{numbers:')[0], *statement.partition('{numbers:')[2].split('}', 1)
        stack.sql(f'SET SESSION cte_max_recursion_depth = 1000000; {head}{numbers(count)}{tail}')
    stack.sql('ANALYZE TABLE customers, products, orders, order_lines')


def ordinary(experiment, detail, workers):
    """The step's messages, for measure() of k6/run-queues.py."""
    def check(stack, count):
        wrong = int(stack.sql(WRONG.format(count=count))[0][0])
        if wrong:
            raise ValueError(f'{wrong} of {count} orders are not priced as they should be')

    arrivals = experiment == 'arrivals'
    return dict(kind='order', amount=0, count=RATE * SECONDS if arrivals else min(2500 * workers, 10000), warm_up=max(500, 50 * workers),
                environment={'CONNECTIONS': '0', 'QUEUE_DB_HOST': 'queue-db' if detail == '0us' else f'queue-db-{detail}',
                             'QUEUE_OPCACHE': '0' if experiment == 'defaults' else '1', 'QUEUE_JIT': 'disable' if experiment == 'defaults' else 'tracing'},
                arrivals=dict(rate=RATE, amount=0) if arrivals else None, check=check,
                reset=lambda stack: stack.sql("UPDATE orders SET status = 'new', net_cents = 0, discount_cents = 0, vat_cents = 0, "
                                              'shipping_cents = 0, total_cents = 0, priced_at = NULL'))


def write_report(rows, directory):
    """summary.md for the README and the site, data.json with its medians, and the charts."""
    data = queues.medians(rows, PLAN)
    spread, took = queues.spread, queues.took

    def find(*where):
        return queues.select(data, *where)

    def one(*where):
        return next(iter(find(*where)), None)

    def best(runner, detail):
        """The number at once with the highest rate; the fewest that come within 3% of it."""
        measured = find('backlog', detail, runner)
        top = max((row['rate'] for row in measured), default=0)
        return next((row for row in measured if row['rate'] >= 0.97 * top), None)

    def said(row):
        return f'{spread(row, "rate")} a second in {row["memory_mib"]:,.0f} MiB with {row["workers"]} at once'

    lines = ['Most messages do nothing special: they read a few rows, compute something in the model and save it. These benchmarks measure such messages with the same '
             'workers as [Queue workers that wait](https://symfony-swoole.github.io/framework-benchmarks/queues/), where every message waits for something slow. Here nothing is slow: the only waits are the short ones for the '
             'answers of the database, so how far away the database is decides how much there is to gain from handling several messages at once.', '',
             queues.machine(directory), '',
             f'Every message prices an order. It reads the order with its customer, and its {LINES} lines with their products; the model computes discounts, VAT, shipping and the total; '
             'and a transaction saves the order. Symfony does it with Doctrine entities and two queries that join, Laravel with Eloquent and four queries, one a relation. '
             'So compare the setups of one framework with each other, and not Symfony with Laravel.', '',
             'Six ways to handle N messages at once, in one CPU:', '',
             '- **Symfony, coroutines (swoole-bundle):** one `messenger:consume --concurrency=N` in a task worker of swoole-bundle, on OpenSwoole.',
             '- **Symfony, messenger:consume processes:** N ordinary workers, as a supervisor runs them.',
             '- **Symfony, --concurrency with child processes:** one consumer that hands its messages to N child processes (amphp/parallel).',
             '- **Symfony, --concurrency with threads (ext-parallel):** the same with N threads, on thread-safe PHP.',
             '- **Laravel, coroutines (Nitromethane):** one `nitro:work --concurrency=N`, on OpenSwoole.',
             '- **Laravel, queue:work processes:** N ordinary workers.', '',
             '### In short', '']
    def highest(runner, detail):
        return max(find('backlog', detail, runner), key=lambda row: row['rate'], default=None)

    compared = {name: [(DISTANCES[detail], highest(f'{family}-coroutines', detail), highest(f'{family}-processes', detail)) for detail in DISTANCES]
                for family, name in (('symfony', 'Symfony'), ('laravel', 'Laravel'))}
    if all(co and plain for pairs in compared.values() for _, co, plain in pairs):
        def gains(pairs):
            return ', '.join(f'{100 * co["rate"] / plain["rate"] - 100:+.0f}% ({where})' for where, co, plain in pairs)

        lines += ['- **Coroutines against ordinary workers, the highest rate of each:** ' + '; '.join(f'{name} {gains(pairs)}' for name, pairs in compared.items())
            + '. The further away the database, the more ordinary workers that takes, and each needs its own memory. Below, "at their best" is the fewest at once that come within 3% of the highest rate.']
    for family, name in (('symfony', 'Symfony'), ('laravel', 'Laravel')):
        for detail, where in DISTANCES.items():
            co, plain, single = best(f'{family}-coroutines', detail), best(f'{family}-processes', detail), one('backlog', detail, f'{family}-processes', 1)
            if co and plain and single:
                place = 'on the same host' if detail == '0us' else where
                lines += [f'- **{name}, database {place}:** at their best, one coroutine worker prices {said(co)}, and ordinary workers {said(plain)}. '
                          f'A single ordinary worker prices {single["rate"]:,.0f} in {single["memory_mib"]:,.0f} MiB.']
    threads, children = best('symfony-threads', '250us'), best('symfony-parallel', '250us')
    if threads and children:
        lines += [f'- **Symfony\'s own `--concurrency`, database 250 µs away:** at their best, threads (ext-parallel) price {said(threads)}, and child processes {said(children)}.']
    for family, name in (('symfony', 'Symfony'), ('laravel', 'Laravel')):
        co, few, many = (one('arrivals', '250us', f'{family}-{mode}', n) for mode, n in (('coroutines', 10), ('processes', 2), ('processes', 10)))
        if co and few and many:
            lines += [f'- **{name}, {RATE} orders a second:** half are done within {co["p50_ms"]:.1f} ms with coroutines ({co["memory_mib"]:,.0f} MiB), {few["p50_ms"]:.1f} ms with two ordinary workers '
                      f'({few["memory_mib"]:,.0f} MiB) and {many["p50_ms"]:.1f} ms with ten ({many["memory_mib"]:,.0f} MiB).']
    lines += ['', '### The measurements', '', '#### Orders a second', '',
              'The queue is full before the workers may start, and what is measured is how fast they empty it. While one message waits for the database, another can compute; once the CPU is '
              'busy all the time, handling more at once does not help any more, and many processes make it slower. With twenty and more processes the trials, each on a machine of its own, differ much more than '
              'with coroutines: the brackets show the lowest and the highest.', '',
              '| Workers | At once | ' + ' | '.join(f'Messages/s, {where}' for where in DISTANCES.values()) + ' |', '|---|---:|' + '---:|' * len(DISTANCES)]
    for row in find('backlog', '250us'):
        cells = [one('backlog', detail, row['runner'], row['workers']) for detail in DISTANCES]
        lines += [f'| {row["label"]} | {row["workers"]} | ' + ' | '.join(spread(cell, 'rate') if cell else '' for cell in cells) + ' |']
    lines += ['', '![](charts/throughput.svg)', '', '#### What they take', '',
              'The same measurements with the database 250 µs away: the CPU time of a message, and what the container holds.', '',
              '| Workers | At once | CPU per message | Peak RAM (MiB) | Processes | DB connections | Redis connections |', '|---|---:|---:|---:|---:|---:|---:|']
    lines += [f'| {row["label"]} | {row["workers"]} | {row["cpu_ms"]:.2f} ms | {row["memory_mib"]:,.0f} | {row["processes"]:.0f} | {row["db_connections"]:.0f} | {row["redis_connections"]:.0f} |'
              for row in find('backlog', '250us')]
    lines += ['', '![](charts/cost.svg)', '', '#### How long a message takes', '',
              f'{RATE} orders a second for {SECONDS} seconds, the database 250 µs away, and the time from sending a message to its being done. No setup is busy with that: this is a queue on a normal day. '
              'Most of the difference is how a worker waits for the next message. A Laravel worker that finds the queue empty looks again after 100 ms (`--sleep=0.1`), so a message waits for that. '
              'A Messenger worker reads its Redis stream with a blocking read, and gets most messages the moment they are sent; when that read ends without one it sleeps for 100 ms as well, which is the p99 of the ordinary workers.', '',
              '| Workers | At once | p50 | p99 | CPU per message | Peak RAM (MiB) |', '|---|---:|---:|---:|---:|---:|']
    lines += [f'| {row["label"]} | {row["workers"]} | {row["p50_ms"]:.1f} ms | {took(row["p99_ms"])} | {row["cpu_ms"]:.2f} ms | {row["memory_mib"]:,.0f} |' for row in find('arrivals')]
    lines += ['', '![](charts/arrivals.svg)', '', '#### Ordinary workers without OPcache', '',
              'All setups above run with OPcache and its tracing JIT. PHP\'s command line has both off unless they are turned on, so many workers run without. '
              'Ten at once, the database 250 µs away:', '',
              '| Workers | OPcache and JIT | Messages/s | CPU per message | Peak RAM (MiB) |', '|---|---|---:|---:|---:|']
    for row in find('defaults'):
        for state, measured in (('on', one('backlog', row['detail'], row['runner'], row['workers'])), ('off', row)):
            if measured:
                lines += [f'| {row["label"]} | {state} | {spread(measured, "rate")} | {measured["cpu_ms"]:.2f} ms | {measured["memory_mib"]:,.0f} |']
    lines += ['', f'Medians of {statistics.mode(row["trials"] for row in data)} trials, with the lowest and highest in brackets where they differ. A measurement counts only if every message was handled exactly once and '
              'every order has the right total, which the database computes again by itself. The workers are booted, connected and warmed up with at least 500 orders first. MySQL, Redis and the sender '
              'are on other CPUs than the workers. Redis is on the same host throughout: only the database moves away. Memory is the container\'s peak, processes are its PHP processes, and CPU is all the '
              'container used, divided by its messages.']
    (RESULTS / 'charts').mkdir(parents=True, exist_ok=True)
    (RESULTS / 'summary.md').write_text('\n'.join(lines) + '\n')
    (RESULTS / 'data.json').write_text(json.dumps({'rows': data}, indent=1) + '\n')
    for file, svg in charts.orders(data, {name: spec['label'] for name, spec in RUNNERS.items()}, DISTANCES).items():
        (RESULTS / 'charts' / file).write_text(svg)
    print('\n'.join(lines))


if __name__ == '__main__':
    queues.main(PLAN, RESULTS, ordinary, write_report, prepare, ('queue-db-250us', 'queue-db-1000us'), __doc__)
