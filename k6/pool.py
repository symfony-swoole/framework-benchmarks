#!/usr/bin/env python3
"""Share a run's measurements among machines of one CPU type.

GitHub's hosted runners are of half a dozen CPU models, and a job cannot choose. So a run starts more machines than it
has tasks: those of another model stop at once, and each of the others takes tasks until none is left. A task is taken
by creating a git ref, refs/claims/<run>/<attempt>/<task>, which only one machine can. A run that finds too few
machines is run again, and does the tasks that are missing.

  pool.py left    how many tasks no machine has taken (for a machine to decide whether to fetch the images)
  pool.py work    take tasks and run them; results go to <out>/<task>/
  pool.py verify  fail unless every task has results in <directory>; then the run's refs are deleted

TASKS is a JSON list of {id, minutes, results, command}. POOL_STATIC=<n> runs task n alone and claims nothing, for a
pull request, whose token may not write.
"""

import json
import os
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
RUN, ATTEMPT = os.environ.get('GITHUB_RUN_ID', '0'), os.environ.get('GITHUB_RUN_ATTEMPT', '1')
LIMIT_MINUTES = 335


def api(method, path, **fields):
    command = ['gh', 'api', '-X', method, f"repos/{os.environ['GITHUB_REPOSITORY']}/{path}"]
    for name, value in fields.items():
        command += ['-f', f'{name}={value}']
    return subprocess.run(command, capture_output=True, text=True)


def refs():
    """The names below refs/claims/<run>/ that exist."""
    answer = api('GET', f'git/matching-refs/claims/{RUN}/')
    if answer.returncode:
        raise RuntimeError(answer.stderr)
    return {ref['ref'].removeprefix(f'refs/claims/{RUN}/') for ref in json.loads(answer.stdout)}


def create(name):
    answer = api('POST', 'git/refs', ref=f'refs/claims/{RUN}/{name}', sha=os.environ['GITHUB_SHA'])
    if answer.returncode and 'already exists' not in answer.stdout + answer.stderr:
        raise RuntimeError(answer.stdout + answer.stderr)
    return answer.returncode == 0


def open_tasks(tasks):
    taken = refs()
    return [task for task in tasks if f"done/{task['id']}" not in taken and f"{ATTEMPT}/{task['id']}" not in taken]


def run(task, out):
    results = ROOT / task['results']
    for attempt in (1, 2):
        shutil.rmtree(results, ignore_errors=True)
        print(f"::group::{task['id']} (try {attempt})", flush=True)
        code = subprocess.run(task['command'], cwd=ROOT).returncode
        print('::endgroup::', flush=True)
        target = out / task['id'] if code == 0 else out / 'failed' / f"{task['id']}-{attempt}"
        if results.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.rmtree(target, ignore_errors=True)
            shutil.move(results, target)
            # A failed try is kept to be read, not to be counted.
            if code:
                for trials in target.rglob('trials.json'):
                    trials.rename(trials.with_name('trials-failed.json'))
        if code == 0:
            return True
    return False


def main():
    mode = sys.argv[1]
    tasks = json.loads(os.environ['TASKS'])
    static = os.environ.get('POOL_STATIC')
    if mode == 'left':
        print(1 if static else len(open_tasks(tasks)))
        return
    if mode == 'verify':
        # A task's directory is one or two levels down: one artifact alone is unpacked without a directory of its own.
        found = {part for path in pathlib.Path(sys.argv[2]).rglob('trials.json') for part in path.parts}
        missing = [task['id'] for task in tasks if task['id'] not in found]
        if missing:
            raise SystemExit(f"No results for {len(missing)} of {len(tasks)} tasks; run this again for them: {', '.join(missing)}")
        if not static:
            for name in refs():
                api('DELETE', f'git/refs/claims/{RUN}/{name}')
        print(f'All {len(tasks)} tasks have results.')
        return
    out, started, failed = pathlib.Path(sys.argv[2]), time.monotonic(), []
    out.mkdir(parents=True, exist_ok=True)
    if static:
        raise SystemExit(0 if run(tasks[int(static)], out) else 1)
    while True:
        left = LIMIT_MINUTES - (time.monotonic() - started) / 60
        task = next((task for task in open_tasks(tasks) if task['minutes'] <= left and create(f"{ATTEMPT}/{task['id']}")), None)
        if task is None:
            break
        if run(task, out):
            create(f"done/{task['id']}")
        else:
            failed.append(task['id'])
    if failed:
        raise SystemExit('Failed twice: ' + ', '.join(failed))


if __name__ == '__main__':
    main()
