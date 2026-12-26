#!/usr/bin/env python3
"""Put a report (coroutines, waiting, queues or orders) into the README and into site/<page>, which the site's page is built from."""

import argparse
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parents[1]
MARKERS = {"coroutines": "COROUTINE", "waiting": "WAITING", "queues": "QUEUE", "orders": "ORDER"}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=pathlib.Path)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--run-id", type=int)
    source.add_argument("--measured", help="where and when, for results that no GitHub Actions run measured")
    parser.add_argument("--repository", required=True)
    parser.add_argument("--page", choices=list(MARKERS), default="coroutines")
    args = parser.parse_args()
    start, end = (f"<!-- {MARKERS[args.page]}_RESULTS_{edge} -->" for edge in ("START", "END"))
    summary = (args.directory / "summary.md").read_text().strip()
    data = json.loads((args.directory / "data.json").read_text())
    if not all(data.values()):
        raise SystemExit("Skipping: not every experiment has results.")
    owner, _, name = args.repository.partition("/")
    run = f"[GitHub Actions #{args.run_id}](https://github.com/{args.repository}/actions/runs/{args.run_id})" if args.run_id else args.measured
    site = ROOT / "site" / args.page
    shutil.rmtree(site, ignore_errors=True)
    shutil.copytree(args.directory / "charts", site / "charts")
    (site / "summary.md").write_text(f"Latest complete run: {run}.\n\n{summary}\n")
    (site / "data.json").write_text(json.dumps(data, indent=1) + "\n")
    link = f"Latest complete run: {run}. [The same results as one page](https://{owner.lower()}.github.io/{name}/{args.page}/)."
    readme = ROOT / "README.md"
    original = readme.read_text()
    previous = original.split(start, 1)[1].split(end, 1)[0]
    body = summary.replace("](charts/", f"](site/{args.page}/charts/")
    readme.write_text(original.replace(start + previous + end, f"{start}\n\n{link}\n\n{body}\n\n{end}", 1))
