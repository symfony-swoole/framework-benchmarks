"""Charts of the coroutine benchmarks as standalone SVG files, drawn from the data the report writes (data.json)."""

import html
import re

COLORS = {'coroutines': '#3fb950', 0: '#58a6ff', 1: '#d2a8ff', 2: '#ffa657'}
BACKGROUND, GRID, TEXT, MUTED = '#0d1117', '#30363d', '#e6edf3', '#8b949e'
WIDTH, PANEL_HEIGHT, LEFT, RIGHT, TOP, BOTTOM = 1040, 330, 64, 18, 58, 46


def slug(text):
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')


def nice(maximum):
    if maximum <= 0:
        return 1
    power = 10 ** len(str(int(maximum))) / 10
    for step in (1, 2, 2.5, 5, 10):
        if maximum <= step * power:
            return step * power
    return maximum


def text(x, y, value, size=12, color=TEXT, anchor='start', weight='400'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}" '
            f'font-weight="{weight}">{html.escape(str(value))}</text>')


def figure(title, subtitle, panels, legend, kind):
    """Two or more panels side by side, each {title, labels, series: [{name, color, dash, values}], unit}."""
    panel_width = (WIDTH - 20) / len(panels)
    # Three names a row, or two when one of them would run into the next.
    columns = 2 if max((len(name) for name, _, _ in legend), default=0) > 46 else 3
    legend_rows = (len(legend) + columns - 1) // columns
    height = TOP + PANEL_HEIGHT + 30 + legend_rows * 20
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" width="{WIDTH}" height="{height}" '
           f'font-family="Inter, -apple-system, Segoe UI, Helvetica, Arial, sans-serif" role="img" aria-label="{html.escape(title)}">',
           f'<rect width="{WIDTH}" height="{height}" rx="14" fill="{BACKGROUND}"/>',
           text(20, 28, title, 16, TEXT, weight='600'), text(20, 46, subtitle, 12, MUTED)]
    for number, panel in enumerate(panels):
        x0 = 10 + number * panel_width + LEFT
        x1 = 10 + (number + 1) * panel_width - RIGHT
        y0, y1 = TOP + 34, TOP + PANEL_HEIGHT - BOTTOM
        # Latency bars are scaled by the runners that kept up: the others' are seconds, and run off the top.
        values = ([v for series in panel['series'] for v, kept in zip(series['values'], series['kept']) if v is not None and kept]
                  if panel['unit'] == 'ms' and kind == 'bar' else [v for series in panel['series'] for v in series['values'] if v is not None])
        top = nice(max(values, default=1) * 1.05)
        out.append(text(x0, TOP + 18, panel['title'], 13, TEXT, weight='600'))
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
                out.append(f'<path d="{path}" fill="none" stroke="{series["color"]}" stroke-width="2.4"{dash}/>')
                out += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="{series["color"]}"/>' for x, y in points]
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
        y = TOP + PANEL_HEIGHT + 22 + (index // columns) * 20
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
        color = COLORS['coroutines'] if row['kind'] == 'coroutines' else COLORS[blocking.index(row['variant']) % 3]
        label = row['label'] + (f', {row["per_cpu"]} per CPU' if with_per_cpu else '')
        styled[key] = (label, color, with_per_cpu and row['kind'] != 'coroutines' and row['per_cpu'] == 1)
    return styled


def charts(data):
    """{file name: svg} for everything in data.json."""
    files = {}
    for payload in sorted({row['payload'] for rows in (data['workers'], data['latency'], data['load']) for row in rows}):
        note = 'every request reads 0.5 MB' if payload == 'heavy' else 'standard workload'
        for family in dict.fromkeys(row['family'] for row in data['latency'] + data['workers'] + data['load']):
            rows = [r for r in data['latency'] if r['family'] == family and r['payload'] == payload]
            if rows:
                latencies = sorted({r['latency'] for r in rows})
                styled = styles(rows, True)
                panels = [dict(title=f'{cpus} vCPU', labels=[f'{l / 1000:g} ms' for l in latencies], unit='req/s',
                               axis='round trip to the database',
                               series=[dict(color=color, dash=dash, values=[next(
                                   (r['rps'] for r in rows if (r['variant'], r['per_cpu']) == key and r['cpus'] == cpus and r['latency'] == l), None)
                                   for l in latencies]) for key, (_, color, dash) in styled.items()]) for cpus in (1, 2)]
                files[f'{payload}-{slug(family)}-latency.svg'] = figure(
                    f'{family}: throughput as the database gets further away', f'Requests a second, {note}',
                    panels, list(styled.values()), 'line')
            rows = [r for r in data['workers'] if r['family'] == family and r['payload'] == payload]
            for latency in sorted({r['latency'] for r in rows}):
                chosen = [r for r in rows if r['latency'] == latency]
                styled = styles(chosen, False)
                steps = sorted({r['per_cpu'] for r in chosen})
                for metric, unit, what in (('rps', 'req/s', 'throughput'), ('ram', 'MiB', 'peak memory')):
                    panels = []
                    for cpus in (1, 2):
                        series = []
                        for (variant,), (_, color, _) in styled.items():
                            own = {r['per_cpu']: r[metric] for r in chosen if r['variant'] == variant and r['cpus'] == cpus}
                            coroutine = next(r for r in chosen if r['variant'] == variant)['kind'] == 'coroutines'
                            # The coroutine runner at one worker a CPU is the line the others are read against.
                            series.append(dict(color=color, dash=coroutine,
                                               values=[own.get(1) if coroutine else own.get(step) for step in steps]))
                        panels.append(dict(title=f'{cpus} vCPU', labels=[str(step) for step in steps], unit=unit,
                                           axis='blocking workers per CPU', series=series))
                    legend = [(label + (' (1 worker per CPU)' if dash_key else ''), color, dash_key)
                              for (label, color, _), dash_key in ((style, next(r for r in chosen if r['variant'] == key[0])['kind'] == 'coroutines')
                                                                  for key, style in styled.items())]
                    files[f'{payload}-{slug(family)}-workers-{latency}us-{metric}.svg'] = figure(
                        f'{family}: {what} by worker count' + (f', {latency / 1000:g} ms to the database' if latency else ', database on the same host'),
                        f'{note}', panels, legend, 'line')
            rows = [r for r in data['load'] if r['family'] == family and r['payload'] == payload]
            if rows:
                styled = styles(rows, False)
                steps = sorted({r['per_cpu'] for r in rows})
                for metric, unit, what in (('p99', 'ms', 'p99 latency at the same arrival rate'), ('ram', 'MiB', 'peak memory at the same arrival rate')):
                    panels = []
                    for cpus in (1, 2):
                        series = []
                        for (variant,), (_, color, _) in styled.items():
                            own = {r['per_cpu']: r for r in rows if r['variant'] == variant and r['cpus'] == cpus}
                            coroutine = next(r for r in rows if r['variant'] == variant)['kind'] == 'coroutines'
                            chosen = [own.get(1 if coroutine else step) for step in steps]
                            series.append(dict(color=color, values=[r[metric] if r else None for r in chosen],
                                               kept=[bool(r and r['sustained']) for r in chosen]))
                        rate = next((r['rate'] for r in rows if r['cpus'] == cpus), 0)
                        panels.append(dict(title=f'{cpus} vCPU, {rate:,.0f} requests a second asked', labels=[f'{step} worker{"s" if step > 1 else ""}' for step in steps],
                                           unit=unit, axis='blocking workers per CPU', series=series))
                    files[f'{payload}-{slug(family)}-load-{metric}.svg'] = figure(
                        f'{family}: {what}', f'{note[0].upper()}{note[1:]}. Dashed: did not keep up with that rate in every trial, so requests queued. '
                        'Coroutines: 1 worker per CPU throughout.', panels,
                        [(label, color, False) for label, color, _ in styled.values()], 'bar')
    return files
