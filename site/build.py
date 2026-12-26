"""Build the static leaderboard from the published README results."""

import hashlib
import html
import os
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "k6"))
import charts  # noqa: E402  (k6/charts.py)
OUTPUT = ROOT / "_site"
PAGES = {"waiting": "When your app has to wait", "queues": "Queue workers that wait", "orders": "Queue workers with ordinary messages", "coroutines": "Workers against coroutines"}
METRICS = [
    ("RPS", 1),
    ("p50 (ms)", 2),
    ("p95 (ms)", 2),
    ("p99 (ms)", 2),
    ("CPU/request (ms)", 3),
    ("Peak RAM (MiB)", 1),
    ("p95 at 50 RPS (ms)", 2),
    ("zrk CPU %", 1),
    ("DB CPU %", 1),
]


def metric_cell(value, precision):
    one, two = (float(part.strip()) for part in value.split("/"))
    return (
        f'<td data-one="{one}" data-two="{two}">'
        f'<span class="value-one">{one:,.{precision}f}</span>'
        '<span class="separator"> / </span>'
        f'<span class="value-two">{two:,.{precision}f}</span></td>'
    )


def framework_cell(value):
    limited = value.endswith(" ⚠")
    name = value.removesuffix(" ⚠")
    link = re.fullmatch(r"\[([^]]+)\]\((https://[^)]+)\)", name)
    if link:
        label = link[1]
        content = f'<a href="{html.escape(link[2], quote=True)}">{html.escape(label)}</a>'
    else:
        label = name
        content = html.escape(name)
    if limited:
        content += '<span class="limit-mark" title="Potential database or generator CPU bottleneck" aria-label="Potential CPU bottleneck">*</span>'
    return f'<th scope="row" data-name="{html.escape(label, quote=True)}">{content}</th>'


def versioned(path, content):
    """A chart's address with its content's hash, so that no browser shows a saved copy of an older one."""
    return f"{path}?v={hashlib.sha256(content).hexdigest()[:10]}"


def chart(title, identifier, rows):
    """The table's throughput, p50, p99 and memory as one chart, written beside the page; its address."""
    def column(index):
        return [[float(part) for part in row[index].split("/")] for row in rows]

    names = [re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", row[0]).removesuffix(" ⚠") for row in rows]
    metrics = [dict(title=name, unit=unit, format=form, one=[v[0] for v in column(index)], two=[v[1] for v in column(index)])
               for index, name, unit, form in ((1, "Throughput", "req/s, more is better", ",.0f"),
                                               (2, "p50 latency", "ms, less is better", ",.0f"),
                                               (4, "p99 latency", "ms, less is better", ",.0f"),
                                               (6, "Peak memory", "MiB, less is better", ",.0f"))]
    svg = charts.ranking(title, "Ranked by 1 vCPU throughput; medians of three runs, 40 connections", names, metrics).encode()
    (OUTPUT / "cpu/charts").mkdir(parents=True, exist_ok=True)
    (OUTPUT / "cpu/charts" / f"{identifier}.svg").write_bytes(svg)
    return versioned(f"charts/{identifier}.svg", svg)


def table(title, identifier, rows):
    headers = '<th scope="col" data-type="text">Framework / runtime</th>'
    for index, (label, _) in enumerate(METRICS):
        sort = ' aria-sort="descending"' if index == 0 else ""
        headers += f'<th scope="col" data-type="number"{sort}>{html.escape(label)}</th>'
    body = []
    for row in rows:
        cells = framework_cell(row[0])
        cells += "".join(metric_cell(value, precision) for value, (_, precision) in zip(row[1:], METRICS, strict=True))
        body.append(f"<tr>{cells}</tr>")
    return f'''<section class="panel" aria-labelledby="{identifier}-title">
  <div class="panel-heading">
    <div>
      <h2 id="{identifier}-title">{html.escape(title)}</h2>
      <p>{len(rows)} configurations</p>
    </div>
    <span class="sort-hint" data-sort-hint>Ranked by 1 vCPU throughput</span>
  </div>
  <img class="chart" src="{chart(title, identifier, rows)}" alt="{html.escape(title)}: throughput, p50 and p99 latency and peak memory; the values are in the table below" loading="lazy">
  <div class="table-scroll" role="region" aria-labelledby="{identifier}-title" tabindex="0">
    <table id="{identifier}" data-leaderboard="true">
      <caption class="sr-only">{html.escape(title)} benchmark results</caption>
      <thead><tr>{headers}</tr></thead>
      <tbody>{"".join(body)}</tbody>
    </table>
  </div>
</section>'''


def build():
    readme = (ROOT / "README.md").read_text()
    published = readme.split("<!-- BENCHMARK_RESULTS_START -->", 1)[1].split("<!-- BENCHMARK_RESULTS_END -->", 1)[0]
    run = re.search(r"/actions/runs/(\d+)", published)[1]
    tables = []
    count = 0
    for title, section in re.findall(r"^### ([^\n]+)\n(.*?)(?=^### |\Z)", published, re.M | re.S):
        rows = []
        for line in section.splitlines():
            if not line.startswith("| ") or line.startswith("| Framework"):
                continue
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if len(cells) == len(METRICS) + 1 and " / " in cells[1]:
                rows.append(cells)
        if not rows:
            raise ValueError(f"No paired results for {title}")
        latency = re.search(r", (\d+) µs database round trip$", title)
        if not latency:
            count += len(rows)
        # A table's id is its title's: "Full ORM (entities / models), 250 µs ..." is full-orm-entities-models-250us.
        category = title[:latency.start()] if latency else title
        identifier = re.sub(r"[^a-z0-9]+", "-", category.lower()).strip("-") + (f"-{latency[1]}us" if latency else "")
        tables.append(table(title, identifier, rows))
    # One table a category, then the same ones behind each database latency the run measured.
    if not tables or len({re.search(r'<table id="([^"]+)"', one)[1] for one in tables}) != len(tables):
        raise ValueError("Expected one table for each category and latency")

    # The front page links to the sets of results: these tables (cpu/), and the reports there are of PAGES.
    # A report no GitHub Actions run measured says so in its place.
    runs = {}
    for page in PAGES:
        if (SITE / page / "summary.md").exists():
            measured = re.search(r"\A[^\n]*/actions/runs/(\d+)", (SITE / page / "summary.md").read_text())
            runs[page] = f"run #{measured[1]}" if measured else "measured locally"
    # A fork's site is its own: its results, its repository and its address (GITHUB_REPOSITORY in a workflow).
    owner, _, name = os.environ.get("GITHUB_REPOSITORY", "ihxnnxs/framework-benchmarks").partition("/")
    for source, target in (("index.html", OUTPUT / "index.html"), ("cpu.html", OUTPUT / "cpu/index.html")):
        page = (SITE / source).read_text()
        page = page.replace("https://github.com/ihxnnxs/framework-benchmarks", f"https://github.com/{owner}/{name}")
        page = page.replace("https://ihxnnxs.github.io/framework-benchmarks", f"https://{owner.lower()}.github.io/{name}")
        for name_, _ in PAGES.items():
            mark = name_.upper()
            if name_ not in runs:
                page = re.sub(f"<!-- {mark} -->.*?<!-- /{mark} -->", "", page, flags=re.S)
            page = page.replace("{{" + mark + "_RUN}}", runs.get(name_, ""))
        page = page.replace("{{TABLES}}", "\n".join(tables)).replace("{{COUNT}}", str(count))
        page = page.replace("{{RUN}}", run)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page)
    for asset in ("style.css", "app.js", "social-preview.png"):
        shutil.copyfile(SITE / asset, OUTPUT / asset)
    (OUTPUT / ".nojekyll").touch()


def inline(text):
    """Bold, links and code of one line of the coroutine summary."""
    text = html.escape(text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return re.sub(r"\[([^]]+)\]\((https://[^)]+)\)", r'<a href="\2">\1</a>', text)


def build_report(page_name):
    """site/<page> (written by k6/publish-workers.py) as one page: its text, tables and charts."""
    source = SITE / page_name
    if not (source / "summary.md").exists():
        return False
    body, table, bullets, open_panel = [], [], [], False

    def flush():
        if bullets:
            body.append("<ul>" + "".join(f"<li>{inline(item)}</li>" for item in bullets) + "</ul>")
            bullets.clear()
        if table:
            head, *rows = [[cell.strip() for cell in line.strip("|").split("|")] for line in table if not set(line) <= set("|-: ")]
            cells = lambda row, tag: "".join(f"<{tag}>{inline(cell)}</{tag}>" for cell in row)
            body.append('<div class="table-scroll"><table class="plain"><thead><tr>' + cells(head, "th") + "</tr></thead><tbody>"
                        + "".join(f"<tr>{cells(row, 'td')}</tr>" for row in rows) + "</tbody></table></div>")
            table.clear()

    for line in (source / "summary.md").read_text().splitlines():
        if line.startswith("|"):
            table.append(line)
            continue
        if line.startswith("- "):
            bullets.append(line[2:])
            continue
        flush()
        image = re.fullmatch(r"!\[\]\((charts/[a-z0-9.-]+\.svg)\)", line)
        if line.startswith("### "):
            body.append(("</section>" if open_panel else "") + f'<h2 class="chapter">{inline(line[4:])}</h2>')
            open_panel = False
        elif line.startswith("#### "):
            body.append(("</section>" if open_panel else "") + f'<section class="panel"><div class="panel-heading"><h2>{inline(line[5:])}</h2></div>')
            open_panel = True
        elif image:
            body.append(f'<img class="chart" src="{versioned(image[1], (source / image[1]).read_bytes())}" alt="" loading="lazy">')
        elif line.strip():
            body.append(f"<p>{inline(line)}</p>")
    flush()
    if open_panel:
        body.append("</section>")
    owner, _, name = os.environ.get("GITHUB_REPOSITORY", "ihxnnxs/framework-benchmarks").partition("/")
    links = "\n      ".join(f'<a href="../{name_}/"{" aria-current=" + chr(34) + "page" + chr(34) if name_ == page_name else ""}>{title}</a>'
                          for name_, title in PAGES.items() if (SITE / name_ / "summary.md").exists())
    page = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{PAGES[page_name]} · Framework Benchmarks</title>
  <link rel="stylesheet" href="../style.css">
</head>
<body>
  <header class="site-header">
    <a class="wordmark" href="../">Framework Benchmarks</a>
    <nav aria-label="Resources">
      <a href="../cpu/">All runners</a>
      {links}
      <a class="github-link" href="https://github.com/{owner}/{name}">GitHub <span aria-hidden="true">↗</span></a>
    </nav>
  </header>
  <main class="article">
    <div class="intro"><h1>{PAGES[page_name]}<span>.</span></h1></div>
    {chr(10).join(body)}
  </main>
  <footer><a href="https://github.com/{owner}/{name}">Open source. Reproducible benchmarks.</a></footer>
</body>
</html>
'''
    target = OUTPUT / page_name
    shutil.rmtree(target, ignore_errors=True)
    shutil.copytree(source / "charts", target / "charts")
    (target / "index.html").write_text(page)
    return True


if __name__ == "__main__":
    build()
    for page_name in PAGES:
        build_report(page_name)
