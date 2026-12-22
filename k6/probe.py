import importlib.util, json, os, pathlib, subprocess
ROOT = pathlib.Path(__file__).resolve().parents[1]
s = importlib.util.spec_from_file_location('w', ROOT / 'k6/run-wait.py'); w = importlib.util.module_from_spec(s); s.loader.exec_module(w)
ci, m = w.ci, w.multicpu
out = ROOT / 'results/waiting'; out.mkdir(parents=True, exist_ok=True); o = out / 'o.json'; (out / 'c.yaml').write_text(json.dumps({'services': {
    'symfony-frankenphp': {'cpus': 1, 'cpuset': m.APPLICATION_CPUSET[1]}, 'symfony-db': {'cpus': 2, 'cpuset': m.DATABASE_CPUSET}, 'symfony-db-latency': {'cpuset': m.DATABASE_CPUSET}}}))
ci.COMPOSE = ['docker', 'compose', '-f', 'compose.yaml', '-f', 'compose.latency.yaml', '-f', str(out / 'c.yaml')]
os.environ.update(DELAY_US='1000')
ci.compose('build', 'symfony-db-latency')
rows = []
for workers in (8, 16):
    for procs in ('', '2', '4', '16', ''):
        os.environ.update(FRANKENPHP_WORKERS=str(workers), FRANKENPHP_GOMAXPROCS=procs)
        ci.compose('up', '-d', '--no-build', 'symfony-frankenphp', capture_output=True); ci.wait_ready('symfony-frankenphp', 28389)
        app = ci.container_cgroup('symfony-frankenphp')
        w.start_zrk('zrk', 'symfony-frankenphp', 28389, '/api/v1/chirps', 8, 40, o).wait()
        for users in (40, 8):
            b = ci.cpu_usec(app); w.start_zrk('zrk', 'symfony-frankenphp', 28389, '/api/v1/chirps', 10, users, o).wait(); r = w.read_zrk(o)
            r.update(workers=workers, procs=procs, users=users, cpu=(ci.cpu_usec(app) - b) / 1e5); rows.append(r)
            print('PROBE workers', workers, 'GOMAXPROCS', procs or 'default', 'users', users, f"rps {r['rps']:.0f} p50 {r['p50_ms']:.1f} p99 {r['p99_ms']:.1f} cpu {r['cpu']:.0f}%", flush=True)
        ci.compose('rm', '-sf', 'symfony-frankenphp', capture_output=True)
(out / 'trials.json').write_text('[]')
