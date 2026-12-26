"""Charts of the coroutine benchmarks as standalone SVG files, drawn from the data the report writes (data.json)."""

import html
import re

COLORS = {'coroutines': '#3fb950', 0: '#58a6ff', 1: '#d2a8ff', 2: '#ffa657', 3: '#ff7b72'}
BACKGROUND, GRID, TEXT, MUTED = '#0d1117', '#30363d', '#e6edf3', '#8b949e'
WIDTH, PANEL_HEIGHT, LEFT, RIGHT, TOP, BOTTOM = 1040, 280, 64, 18, 58, 46


def slug(text):
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')


def nice(maximum):
    if maximum <= 0:
        return 1
    power = 10 ** len(str(int(maximum))) / 10
    for step in (1, 2, 2.5, 4, 5, 8, 10):
        if maximum <= step * power:
            return step * power
    return maximum


def text(x, y, value, size=12, color=TEXT, anchor='start', weight='400'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}" '
            f'font-weight="{weight}">{html.escape(str(value))}</text>')


def figure(title, subtitle, grid, legend, kind):
    """Rows of panels side by side, each {title, labels, series: [{name, color, dash, values}], unit}."""
    panel_width = (WIDTH - 20) / len(grid[0])
    # Three names a row, or two when one of them would run into the next.
    columns = 2 if max((len(name) for name, _, _ in legend), default=0) > 46 else 3
    legend_rows = (len(legend) + columns - 1) // columns
    legend_top = TOP + PANEL_HEIGHT * len(grid)
    height = legend_top + 30 + legend_rows * 20
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" width="{WIDTH}" height="{height}" '
           f'font-family="Inter, -apple-system, Segoe UI, Helvetica, Arial, sans-serif" role="img" aria-label="{html.escape(title)}">',
           f'<rect width="{WIDTH}" height="{height}" rx="14" fill="{BACKGROUND}"/>',
           text(20, 28, title, 16, TEXT, weight='600'), text(20, 46, subtitle, 12, MUTED)]
    for line, number, panel in ((line, number, panel) for line, panels in enumerate(grid) for number, panel in enumerate(panels)):
        top_edge = TOP + PANEL_HEIGHT * line
        x0 = 10 + number * panel_width + LEFT
        x1 = 10 + (number + 1) * panel_width - RIGHT
        y0, y1 = top_edge + 34, top_edge + PANEL_HEIGHT - BOTTOM
        # One scale for the panels of a row, to compare them by eye. Latency bars are scaled by the runners that kept
        # up: the others' are seconds, and run off the top. A panel with a scale of its own is not part of that.
        values = [v for beside in ([panel] if panel.get('own') else grid[line]) for series in beside['series']
                  for v, kept in zip(series['values'], series.get('kept', series['values']))
                  if v is not None and (kept or kind != 'bar' or panel['unit'] != 'ms')]
        top = nice(max(values, default=1) * 1.05)
        out.append(text(x0, top_edge + 18, panel['title'], 13, TEXT, weight='600'))
        for tick in range(5):
            y = y1 - (y1 - y0) * tick / 4
            out.append(f'<line x1="{x0:.1f}" y1="{y:.1f}" x2="{x1:.1f}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1"/>')
            out.append(text(x0 - 8, y + 4, f'{top * tick / 4:,.1f}'.removesuffix('.0'), 11, MUTED, 'end'))
        out.append(text(x0 - 8, y0 - 12, panel['unit'], 11, MUTED, 'end'))
        labels = panel['labels']
        count = len(labels)
        if kind == 'line':
            position = lambda index: x0 + (x1 - x0) * (index / max(count - 1, 1))
        else:
            position = lambda index: x0 + (x1 - x0) * ((index + 0.5) / count)
        for index, label in enumerate(labels):
            out.append(text(position(index), y1 + 18, label, 11, MUTED, 'middle'))
        out.append(text((x0 + x1) / 2, y1 + 36, panel.get('axis', ''), 11, MUTED, 'middle'))
        if kind == 'line':
            for series in panel['series']:
                points = [(position(i), y1 - (y1 - y0) * v / top) for i, v in enumerate(series['values']) if v is not None]
                if not points:
                    continue
                dash = ' stroke-dasharray="6 5"' if series.get('dash') else ''
                path = ' '.join(f'{"M" if i == 0 else "L"}{x:.1f},{y:.1f}' for i, (x, y) in enumerate(points))
                out.append(f'<path d="{path}" fill="none" stroke="{series["color"]}" stroke-width="{series.get("width", 2.4)}" stroke-linejoin="round"{dash}/>')
                out += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{series.get("width", 2.4) / 2 + 2.2:.1f}" fill="{series["color"]}"/>' for x, y in points]
        else:
            group = (x1 - x0) / count
            bar = min(26, group * 0.8 / max(len(panel['series']), 1))
            for s, series in enumerate(panel['series']):
                for index, value in enumerate(series['values']):
                    x = position(index) - bar * len(panel['series']) / 2 + s * bar
                    if value is None:
                        continue
                    h = (y1 - y0) * min(value, top) / top
                    kept, color = series['kept'][index], series['color']
                    fill = f'fill="{color}"' if kept else f'fill="{color}" fill-opacity="0.12" stroke="{color}" stroke-dasharray="3 3"'
                    out.append(f'<rect x="{x:.1f}" y="{y1 - h:.1f}" width="{bar - 2:.1f}" height="{h:.1f}" rx="2" {fill}/>')
                    # Its value, upright: in the bar where it fits, above it where it does not.
                    label = f'{value / 1000:.1f} s' if panel['unit'] == 'ms' and value >= 1000 else f'{value:.1f}' if value < 10 else f'{value:.0f}'
                    inside = h > 44
                    tx, ty = x + (bar - 2) / 2 + 3.5, y1 - h + 6 if inside else y1 - h - 5
                    out.append(f'<text x="{tx:.1f}" y="{ty:.1f}" font-size="10.5" font-weight="600" text-anchor="{"end" if inside else "start"}" '
                               f'fill="{BACKGROUND if inside and kept else TEXT}" transform="rotate(-90 {tx:.1f} {ty:.1f})">{label}</text>')
    for index, (name, color, dash) in enumerate(legend):
        x = 30 + (index % columns) * ((WIDTH - 40) / columns)
        y = legend_top + 22 + (index // columns) * 20
        extra = ' stroke-dasharray="6 5"' if dash else ''
        out.append(f'<line x1="{x}" y1="{y - 4}" x2="{x + 26}" y2="{y - 4}" stroke="{color}" stroke-width="3"{extra}/>')
        out.append(text(x + 34, y, name, 12, TEXT))
    return '\n'.join(out) + '\n</svg>\n'


def ranking(title, subtitle, names, metrics):
    """Horizontal bars, a row for each runner and a column for each metric: 1 vCPU above 2 vCPU, each with its value.

    metrics: [{title, unit, one, two, format}], one and two in the order of names.
    """
    one, two = '#58a6ff', '#3fb950'
    row, head, names_width, gap = 38, 104, 318, 26
    height = head + row * len(names) + 18
    width = (WIDTH - names_width - 20 - gap * (len(metrics) - 1)) / len(metrics)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" width="{WIDTH}" height="{height}" '
           f'font-family="Inter, -apple-system, Segoe UI, Helvetica, Arial, sans-serif" role="img" aria-label="{html.escape(title)}">',
           f'<rect width="{WIDTH}" height="{height}" rx="14" fill="{BACKGROUND}"/>',
           text(20, 28, title, 16, TEXT, weight='600'), text(20, 46, subtitle, 12, MUTED)]
    for index, (label, color) in enumerate((('1 vCPU', one), ('2 vCPU', two))):
        out.append(f'<rect x="{20 + index * 84}" y="{head - 28}" width="12" height="12" rx="2" fill="{color}"/>')
        out.append(text(38 + index * 84, head - 18, label, 12, TEXT))
    for index, name in enumerate(names):
        y = head + row * index
        if index % 2 == 0:
            out.append(f'<rect x="10" y="{y}" width="{WIDTH - 20}" height="{row}" rx="4" fill="#161b22"/>')
        out.append(text(20, y + row / 2 + 4, name, 12, TEXT))
    for number, metric in enumerate(metrics):
        x = names_width + number * (width + gap)
        # Room for the value behind the longest bar.
        scale = (width - 50) / max([*metric['one'], *metric['two'], 1e-9])
        out.append(text(x, head - 34, metric['title'], 13, TEXT, weight='600'))
        out.append(text(x, head - 18, metric['unit'], 11, MUTED))
        for index in range(len(names)):
            y = head + row * index + 5
            for offset, values, color in ((0, metric['one'], one), (14, metric['two'], two)):
                value = values[index]
                out.append(f'<rect x="{x:.1f}" y="{y + offset}" width="{max(value * scale, 1):.1f}" height="12" rx="2" fill="{color}"/>')
                out.append(text(x + value * scale + 5, y + offset + 10, format(value, metric['format']), 10.5, TEXT))
    return '\n'.join(out) + '\n</svg>\n'


def styles(rows, with_per_cpu):
    """A color for each runner, in the order they come: the coroutine runner green, 1 worker a CPU dashed."""
    order, styled = [], {}
    for row in rows:
        key = (row['variant'], row['per_cpu']) if with_per_cpu else (row['variant'],)
        if key in styled:
            continue
        if row['variant'] not in order:
            order.append(row['variant'])
        blocking = [v for v in order if next(r for r in rows if r['variant'] == v)['kind'] != 'coroutines']
        color = COLORS['coroutines'] if row['kind'] == 'coroutines' else COLORS[blocking.index(row['variant']) % 4]
        label = row['label'] + (f', {row["per_cpu"]} per CPU' if with_per_cpu else '')
        styled[key] = (label, color, with_per_cpu and row['kind'] != 'coroutines' and row['per_cpu'] == 1)
    return styled


def waiting(rows, families):
    """{file name: svg} for the benchmarks of requests that wait (k6/run-wait.py)."""
    files = {}
    # The coroutine runner green; a blocking runner has a color, brighter with more workers.
    shades = (('#1f5fae', '#58a6ff', '#b6d8ff'), ('#a8551a', '#ffa657', '#ffd9b3'), ('#8a2c86', '#c65fc1', '#e9a5e5', '#f8dcf6'))

    def chosen(experiment, family):
        # Eight workers are in the tables: with them the charts would have a dozen lines.
        return [row for row in rows if row['experiment'] == experiment and row['family'] == family and row['workers'] != 8]

    def series_of(selected):
        """{(variant, workers): (label, color)} in the rows' order."""
        blocking = list(dict.fromkeys(row['variant'] for row in selected if row['kind'] == 'blocking'))
        counts = {variant: sorted({row['workers'] for row in selected if row['variant'] == variant}) for variant in blocking}
        return {(row['variant'], row['workers']): (
            row['label'] + (f', {row["workers"]} workers' if row['kind'] == 'blocking' else ', 1 worker'),
            COLORS['coroutines'] if row['kind'] == 'coroutines' else
            shades[blocking.index(row['variant'])][min(counts[row['variant']].index(row['workers']) + (counts[row['variant']][0] > 8), 3 if row['variant'] == 'symfony-fpm' else 2)
                                                   if len(counts[row['variant']]) > 1 else 1]) for row in selected}

    def draw(selected, key, values, value_labels, axis, metrics, columns, title, subtitle, kind, kept=lambda row: True):
        styled = series_of(selected)
        found = {(row['variant'], row['workers'], row[key]): row for row in selected}
        panels = [dict(title=what, unit=unit, axis=axis, labels=value_labels, series=[
            dict(color=color, values=[found.get((*who, value), {}).get(metric) for value in values],
                 kept=[(*who, value) in found and kept(found[(*who, value)]) for value in values])
            for who, (_, color) in styled.items()]) for metric, unit, what in metrics]
        grid = [panels[start:start + columns] for start in range(0, len(panels), columns)]
        return figure(title, subtitle, grid, [(label, color, False) for label, color in styled.values()], kind)

    for family, title in families.items():
        selected = chosen('external', family)
        if selected:
            waits = sorted({row['wait_ms'] for row in selected})
            files[f'{family}-external.svg'] = draw(
                selected, 'wait_ms', waits, [f'{wait / 1000:g} s' for wait in waits], 'how long the other service takes',
                (('rps', 'req/s', 'Requests served'), ('failed_percent', '%', 'Requests that failed or were given up'),
                 ('p50_ms', 'ms', 'p50 latency'), ('peak_app_memory_mib', 'MiB', 'Peak memory')), 2,
                f'{title}: every request waits for another service', '400 users, 1 vCPU', 'line')
        selected = chosen('users', family)
        if selected:
            users = sorted({row['users'] for row in selected})
            files[f'{family}-users.svg'] = draw(
                selected, 'users', users, [f'{count:,}' for count in users], 'users, each waiting 2 s for another service',
                (('rps', 'req/s', 'Requests served'), ('failed_percent', '%', 'Requests that failed or were given up'),
                 ('p50_ms', 'ms', 'p50 latency'), ('peak_app_memory_mib', 'MiB', 'Peak memory')), 2,
                f'{title}: how many waiting users one CPU carries', '1 vCPU; the coroutine runner has 1 worker', 'line')
        selected = chosen('isolation', family)
        if selected:
            files[f'{family}-isolation.svg'] = draw(
                selected, 'state', ('fast', 'slow'), ('service answers in 20 ms', 'service takes 3 s'), '',
                (('p50_ms', 'ms', 'p50 latency of the others'), ('p99_ms', 'ms', 'p99 latency of the others'),
                 ('rps', 'req/s', 'Visitors served'), ('peak_app_memory_mib', 'MiB', 'Peak memory')), 2,
                f'{title}: one service slows down, and the visitors who do not use it',
                f'{selected[0]["rate"]} visitors a second, 1 vCPU. Dashed: some were not served, or failed.', 'bar',
                lambda row: row['failed_percent'] < 1 and row['rps'] >= 0.98 * row['rate'])
        selected = chosen('report', family)
        if selected:
            users = sorted({row['users'] for row in selected})
            files[f'{family}-report.svg'] = draw(
                selected, 'users', users, [f'{count} user{"s" if count > 1 else ""}' for count in users], '',
                (('p50_ms', 'ms', 'Time for the page (p50)'), ('rps', 'pages/s', 'Pages served')), 2,
                f'{title}: a page of five 100 ms queries', '1 vCPU', 'bar')
        selected = chosen('pool', family)
        if selected:
            pools = sorted({row['pool'] for row in selected})
            files[f'{family}-pool.svg'] = draw(
                selected, 'pool', pools, [str(pool) for pool in pools], 'database connections allowed',
                (('rps', 'req/s', 'Throughput'), ('p50_ms', 'ms', 'p50 latency'), ('p99_ms', 'ms', 'p99 latency')), 3,
                f'{title}: a coroutine worker with few database connections', '40 users, 1 vCPU, database 1 ms away', 'line')
    return files


# The queue workers, in the order of their tables; with more of them, the same runner is brighter.
QUEUE_COLORS = (COLORS['coroutines'], '#58a6ff', '#d2a8ff', '#f778ba', '#39c5cf', '#ffa657')
QUEUE_BRIGHT = ('#7ee787', '#b6d8ff', '#ecd9ff', '#ffc2e0', '#a5e9ee', '#ffd9b3')


def queue_bars(runners, selected, details, labels, metrics, title, subtitle):
    """A group of bars for each detail, a bar for each runner and number of workers, a panel for each metric."""
    colors, bright = dict(zip(runners, QUEUE_COLORS)), dict(zip(runners, QUEUE_BRIGHT))
    who = list(dict.fromkeys((row['runner'], row['workers']) for row in sorted(selected, key=lambda row: (list(runners).index(row['runner']), row['workers']))))
    fewest = {runner: min(workers for name, workers in who if name == runner) for runner, _ in who}
    found = {(row['runner'], row['workers'], row['detail']): row for row in selected}
    color = lambda runner, workers: (colors if workers == fewest[runner] else bright)[runner]
    grid = [[dict(title=what, unit=unit, own=True, labels=labels, series=[
        dict(color=color(*key), values=[found.get((*key, detail), {}).get(metric) for detail in details], kept=[True] * len(details))
        for key in who]) for metric, unit, what in metrics]]
    return figure(title, subtitle, grid, [(f'{runners[runner]}, {workers}', color(runner, workers), False) for runner, workers in who], 'bar')


def orders(rows, runners, distances):
    """{file name: svg} for the queue workers with ordinary messages (k6/run-orders.py). distances: {detail: label}."""
    files, colors = {}, dict(zip(runners, QUEUE_COLORS))
    selected = [row for row in rows if row['experiment'] == 'backlog']
    steps = sorted({row['workers'] for row in selected})
    found = {(row['runner'], row['detail'], row['workers']): row for row in selected}

    def panel(names, detail, metric, unit, title, **more):
        return dict(title=title, unit=unit, axis='messages handled at once', labels=[str(step) for step in steps], series=[
            dict(color=colors[name], values=[found.get((name, detail, step), {}).get(metric) for step in steps]) for name in names], **more)

    legend = [(label, colors[name], False) for name, label in runners.items()]
    families = {family: [name for name in runners if name.startswith(family.lower())] for family in ('Symfony', 'Laravel')}
    if selected:
        files['throughput.svg'] = figure(
            'Orders priced a second, by how far away the database is', '1 vCPU. The panels of a row have one scale.',
            [[panel(names, detail, 'rate', 'msg/s', f'{family}, database {where}') for detail, where in distances.items()] for family, names in families.items()], legend, 'line')
        files['cost.svg'] = figure(
            'What they take', '1 vCPU, database 250 µs away.',
            [[panel(runners, '250us', 'memory_mib', 'MiB', 'Peak memory', own=True), panel(runners, '250us', 'cpu_ms', 'ms', 'CPU per message', own=True)]], legend, 'line')
    selected = [row for row in rows if row['experiment'] == 'arrivals']
    if selected:
        files['arrivals.svg'] = queue_bars(runners, selected, ('250us',), ('',), (('p50_ms', 'ms', 'p50, sent to done'), ('p99_ms', 'ms', 'p99, sent to done'), ('memory_mib', 'MiB', 'Peak memory')),
                                           '100 orders a second', '1 vCPU, database 250 µs away. The number is how many messages are handled at once.')
    return files


def queues(rows, runners):
    """{file name: svg} for the queue workers (k6/run-queues.py). runners: {name: label}, in the tables' order."""
    files = {}
    colors = dict(zip(runners, QUEUE_COLORS))

    def pick(experiment, *details):
        return [row for row in rows if row['experiment'] == experiment and row['detail'] in details]

    selected = pick('backlog', 'http')
    if selected:
        steps = sorted({row['workers'] for row in selected})
        found = {(row['runner'], row['workers']): row for row in selected}
        # Many have the same values: each line is thinner than the one it lies on, and those of fewer steps lie on top.
        by_steps = sorted(runners, key=lambda runner: -max((row['workers'] for row in selected if row['runner'] == runner), default=0))
        width = dict(zip(by_steps, (13, 9.5, 5.5, 4.5, 3, 1.6)))
        panels = [dict(title=what, unit=unit, own=True, axis='messages handled at once', labels=[f'{step:,}' for step in steps], series=[
            dict(color=colors[runner], width=width[runner], values=[found.get((runner, step), {}).get(metric) for step in steps]) for runner in by_steps])
            for metric, unit, what in (('rate', 'msg/s', 'Messages handled'), ('memory_mib', 'MiB', 'Peak memory'),
                                       ('processes', '', 'PHP processes'), ('db_connections', '', 'Database connections'))]
        files['concurrency.svg'] = figure('Every message waits 200 ms for another service', '1 vCPU, one Redis queue. Where lines have the same values, the thinner one lies on the wider one.', [panels[:2], panels[2:]],
                                          [(label, colors[runner], False) for runner, label in runners.items()], 'line')

    def bars(*what):
        return queue_bars(runners, *what)

    memory = ('memory_mib', 'MiB', 'Peak memory')
    selected = pick('backlog', 'db', 'mixed')
    if selected:
        files['waits.svg'] = bars(selected, ('db', 'mixed'), ('one slow query', 'a call, a query, a call'), (('rate', 'msg/s', 'Messages handled'), memory),
                                  'Other ways to wait 200 ms', '1 vCPU. The number is how many messages are handled at once.')
    selected = pick('drain', 'http')
    if selected:
        files['drain.svg'] = bars(selected, ('http',), ('',), (('seconds', 's', 'Time until the queue is empty'), memory),
                                  'A backlog of 3,000 messages', '1 vCPU, 200 ms of waiting in each message. The number is how many are handled at once.')
    selected = pick('arrivals', 'steady', 'slow')
    if selected:
        files['arrivals.svg'] = bars(selected, ('steady', 'slow'), ('every message 200 ms', 'one in ten takes 3 s: the others'),
                                     (('p50_ms', 'ms', 'p50, sent to done'), ('p99_ms', 'ms', 'p99, sent to done')),
                                     '40 messages a second', '1 vCPU. The number is how many messages are handled at once.')
    selected = pick('backlog', 'cpu')
    if selected:
        files['cpu.svg'] = bars(selected, ('cpu',), ('',), (('rate', 'msg/s', 'Messages handled'), memory),
                                'The control: messages that compute and do not wait', '1 vCPU. The number is how many messages are handled at once.')
    return files


METRICS = (('rps', 'req/s', 'Throughput'), ('p50', 'ms', 'p50 latency'), ('p99', 'ms', 'p99 latency'), ('ram', 'MiB', 'Peak memory'))


def charts(data):
    """{file name: svg} for everything in data.json: one figure a section, a row for each metric, 1 and 2 vCPU."""
    files = {}
    everything = [row for section in ('latency', 'workers', 'load') for row in data[section]]
    for payload in sorted({row['payload'] for row in everything}):
        note = 'Every request reads 0.5 MB' if payload == 'heavy' else 'Standard workload'
        for family in dict.fromkeys(row['family'] for row in everything):
            def section(name):
                return [row for row in data[name] if row['family'] == family and row['payload'] == payload]

            rows = section('latency')
            if rows:
                latencies = sorted({row['latency'] for row in rows})
                styled = styles(rows, True)
                found = {(row['variant'], row['per_cpu'], row['cpus'], row['latency']): row for row in rows}
                grid = [[dict(title=f'{what}, {cpus} vCPU', unit=unit, axis='round trip to the database',
                              labels=[f'{latency / 1000:g} ms' for latency in latencies],
                              series=[dict(color=color, dash=dash,
                                           values=[found.get((*key, cpus, latency), {}).get(metric) for latency in latencies])
                                      for key, (_, color, dash) in styled.items()])
                         for cpus in (1, 2)] for metric, unit, what in METRICS]
                files[f'{payload}-{slug(family)}-latency.svg'] = figure(
                    f'{family}: as the database gets further away', f'{note}, 40 connections', grid, list(styled.values()), 'line')

            rows = section('workers')
            for latency in sorted({row['latency'] for row in rows}):
                chosen = [row for row in rows if row['latency'] == latency]
                steps = sorted({row['per_cpu'] for row in chosen})
                grid, legend = by_workers(chosen, steps, METRICS, lambda what, cpus: f'{what}, {cpus} vCPU')
                where = f'{latency / 1000:g} ms to the database' if latency else 'database on the same host'
                files[f'{payload}-{slug(family)}-workers-{latency}us.svg'] = figure(
                    f'{family}: by worker count, {where}', f'{note}, 40 connections. The coroutine runner has 1 worker per CPU throughout.',
                    grid, legend, 'line')

            rows = section('load')
            if rows:
                steps = sorted({row['per_cpu'] for row in rows})
                rates = {cpus: next(row['rate'] for row in rows if row['cpus'] == cpus) for cpus in (1, 2)}
                grid, legend = by_workers(rows, steps, METRICS[1:], lambda what, cpus: f'{what}, {cpus} vCPU at {rates[cpus]:,.0f} req/s')
                files[f'{payload}-{slug(family)}-load.svg'] = figure(
                    f'{family}: at the same arrival rate', f'{note}. Dashed: did not keep up with that rate in every trial, so requests '
                    'queued. Coroutines: 1 worker per CPU throughout.', grid, [(label, color, False) for label, color, _ in legend], 'bar')
    return files


def by_workers(rows, steps, metrics, title):
    """The grid and legend of a figure over worker counts; the coroutine runner is the same one at every count."""
    styled = styles(rows, False)
    coroutines = {row['variant'] for row in rows if row['kind'] == 'coroutines'}
    found = {(row['variant'], row['cpus'], row['per_cpu']): row for row in rows}
    grid = []
    for metric, unit, what in metrics:
        panels = []
        for cpus in (1, 2):
            series = []
            for (variant,), (_, color, _) in styled.items():
                own = [found.get((variant, cpus, 1 if variant in coroutines else step)) for step in steps]
                series.append(dict(color=color, dash=variant in coroutines, values=[row[metric] if row else None for row in own],
                                   kept=[bool(row and row.get('sustained')) for row in own]))
            panels.append(dict(title=title(what, cpus), unit=unit, axis='blocking workers per CPU', series=series,
                               labels=[f'{step} worker{"s" if step > 1 else ""}' for step in steps]))
        grid.append(panels)
    return grid, [(label, color, variant in coroutines) for (variant,), (label, color, _) in styled.items()]
