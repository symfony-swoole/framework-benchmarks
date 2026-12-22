Latest complete run: [GitHub Actions #51094377642](https://github.com/symfony-swoole/framework-benchmarks/actions/runs/51094377642).

What coroutines change, measured on applications that run with blocking workers and with coroutines. A blocking worker serves one request at a time and is idle while it waits for the database; a coroutine worker serves many, so one worker for each CPU is all it needs. Each experiment runs twice: with the benchmark's standard workload, and with every request also reading half a megabyte from MySQL. Paired values are **1 vCPU / 2 vCPU**; peak RAM is the application container's. All of it measured on one CPU type: Intel(R) Xeon(R) 6975P-C.

### Standard workload

Three small SELECTs a request and an UPDATE in one request of ten: a request holds a few kilobytes, so memory is mostly what a worker itself takes.

#### Workers: Symfony, ORM projections

With the database on the same host a query costs almost no waiting, so blocking workers keep a CPU busy with few of them: this is the case coroutines gain least in.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | coroutines | 1 | 2106.3 / 3482.0 | 18.60 / 11.32 | 23.82 / 21.13 | 100 / 199 | 0.475 / 0.573 | 74.9 / 84.7 |
| Symfony + swoole-bundle (coroutines) | coroutines | 2 | 2216.3 / 3438.3 | 16.41 / 11.60 | 30.65 / 23.93 | 100 / 200 | 0.451 / 0.580 | 86.3 / 94.7 |
| Symfony + swoole-bundle (no coroutines) | blocking | 1 | 1638.7 / 2617.3 | 24.28 / 15.35 | 29.67 / 27.10 | 77 / 149 | 0.467 / 0.569 | 58.9 / 62.0 |
| Symfony + swoole-bundle (no coroutines) | blocking | 2 | 2068.7 / 3358.3 | 19.21 / 9.62 | 37.55 / 33.10 | 94 / 191 | 0.453 / 0.564 | 62.5 / 68.7 |
| Symfony + swoole-bundle (no coroutines) | blocking | 4 | 2168.4 / 3446.6 | 12.68 / 10.13 | 57.20 / 32.74 | 100 / 199 | 0.460 / 0.577 | 68.3 / 80.1 |
| Symfony + swoole-bundle (no coroutines) | blocking | 8 | 2099.1 / 3403.2 | 17.30 / 9.52 | 49.97 / 39.09 | 100 / 200 | 0.476 / 0.585 | 80.4 / 103.9 |
| Symfony + Swoole | blocking | 1 | 1734.8 / 2758.2 | 22.92 / 14.68 | 28.98 / 26.31 | 75 / 148 | 0.434 / 0.536 | 45.7 / 49.8 |
| Symfony + Swoole | blocking | 2 | 2203.9 / 3508.7 | 18.14 / 9.40 | 36.50 / 32.71 | 93 / 191 | 0.424 / 0.544 | 49.4 / 56.2 |
| Symfony + Swoole | blocking | 4 | 2305.0 / 3629.8 | 12.34 / 9.45 | 54.48 / 31.54 | 100 / 199 | 0.433 / 0.549 | 55.8 / 69.6 |
| Symfony + Swoole | blocking | 8 | 2202.2 / 3488.6 | 15.97 / 9.47 | 52.46 / 34.93 | 100 / 200 | 0.454 / 0.572 | 69.8 / 95.0 |
| Symfony + FrankenPHP | blocking | 1 | 1317.0 / 2258.4 | 29.99 / 17.54 | 38.19 / 21.48 | 88 / 172 | 0.666 / 0.764 | 59.2 / 75.0 |
| Symfony + FrankenPHP | blocking | 2 | 1618.3 / 2626.0 | 24.41 / 15.10 | 32.10 / 19.02 | 98 / 196 | 0.606 / 0.746 | 105.0 / 110.9 |
| Symfony + FrankenPHP | blocking | 4 | 1833.0 / 2683.8 | 21.69 / 14.93 | 30.33 / 21.66 | 100 / 199 | 0.545 / 0.743 | 102.3 / 141.6 |
| Symfony + FrankenPHP | blocking | 8 | 1630.3 / 2756.0 | 24.71 / 14.08 | 39.31 / 26.63 | 100 / 199 | 0.613 / 0.724 | 131.5 / 140.2 |

![](charts/light-symfony-orm-projections-workers-0us.svg)

#### Workers: Symfony, Doctrine entities (full ORM)

With the database on the same host a query costs almost no waiting, so blocking workers keep a CPU busy with few of them: this is the case coroutines gain least in.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines, entities) | coroutines | 1 | 1250.4 / 1932.6 | 31.22 / 20.26 | 40.05 / 31.54 | 100 / 200 | 0.800 / 1.033 | 78.3 / 88.5 |
| Symfony + swoole-bundle (coroutines, entities) | coroutines | 2 | 1242.8 / 1908.0 | 31.30 / 16.08 | 58.42 / 55.12 | 100 / 200 | 0.805 / 1.047 | 90.2 / 100.4 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 1 | 1079.7 / 1673.1 | 36.85 / 24.04 | 43.34 / 44.34 | 84 / 168 | 0.778 / 0.999 | 59.4 / 63.2 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 2 | 1260.6 / 1960.4 | 29.37 / 12.66 | 64.94 / 64.62 | 97 / 197 | 0.769 / 1.004 | 62.8 / 69.2 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 4 | 1284.0 / 1971.0 | 27.67 / 17.90 | 91.49 / 59.86 | 100 / 200 | 0.778 / 1.013 | 69.3 / 81.2 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 8 | 1270.1 / 1935.2 | 28.10 / 17.24 | 85.73 / 64.72 | 100 / 200 | 0.787 / 1.029 | 81.5 / 104.7 |
| Symfony + Swoole (objects) | blocking | 1 | 1082.8 / 1691.2 | 36.72 / 23.91 | 43.15 / 45.04 | 84 / 168 | 0.778 / 0.993 | 46.0 / 50.0 |
| Symfony + Swoole (objects) | blocking | 2 | 1283.1 / 1969.3 | 30.42 / 17.19 | 62.80 / 58.86 | 97 / 197 | 0.756 / 1.000 | 49.6 / 56.7 |
| Symfony + Swoole (objects) | blocking | 4 | 1300.9 / 1974.1 | 22.97 / 16.46 | 105.38 / 66.85 | 100 / 200 | 0.768 / 1.011 | 56.3 / 69.8 |
| Symfony + Swoole (objects) | blocking | 8 | 1286.0 / 1964.2 | 25.11 / 16.76 | 102.18 / 61.58 | 100 / 200 | 0.778 / 1.014 | 70.4 / 96.1 |
| Symfony + FrankenPHP (objects) | blocking | 1 | 903.5 / 1435.5 | 43.76 / 27.64 | 52.66 / 32.25 | 92 / 182 | 1.015 / 1.266 | 61.5 / 73.0 |
| Symfony + FrankenPHP (objects) | blocking | 2 | 1010.7 / 1542.7 | 39.41 / 25.80 | 47.86 / 30.22 | 99 / 199 | 0.977 / 1.287 | 109.2 / 115.9 |
| Symfony + FrankenPHP (objects) | blocking | 4 | 1095.5 / 1587.5 | 36.34 / 25.16 | 46.58 / 32.76 | 100 / 200 | 0.912 / 1.258 | 88.9 / 116.8 |
| Symfony + FrankenPHP (objects) | blocking | 8 | 1073.6 / 1596.1 | 37.23 / 24.97 | 56.88 / 38.38 | 100 / 200 | 0.932 / 1.252 | 114.7 / 139.9 |

![](charts/light-symfony-doctrine-entities-full-orm-workers-0us.svg)

#### Workers: Laravel, Eloquent (full ORM)

With the database on the same host a query costs almost no waiting, so blocking workers keep a CPU busy with few of them: this is the case coroutines gain least in.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | coroutines | 1 | 418.1 / 614.0 | 95.20 / 65.01 | 100.26 / 78.43 | 100 / 200 | 2.394 / 3.258 | 126.2 / 139.1 |
| Laravel + Nitromethane (coroutines) | coroutines | 2 | 413.3 / 606.1 | 96.10 / 65.49 | 114.27 / 90.34 | 100 / 200 | 2.422 / 3.302 | 133.3 / 147.5 |
| Laravel + Octane (Swoole) | blocking | 1 | 290.0 / 384.6 | 137.54 / 104.29 | 144.70 / 174.14 | 92 / 189 | 3.177 / 4.923 | 112.2 / 135.2 |
| Laravel + Octane (Swoole) | blocking | 2 | 304.3 / 381.2 | 70.62 / 87.84 | 252.48 / 299.90 | 98 / 199 | 3.232 / 5.225 | 135.1 / 181.1 |
| Laravel + Octane (Swoole) | blocking | 4 | 301.6 / 360.9 | 87.58 / 93.28 | 441.22 / 352.64 | 100 / 200 | 3.315 / 5.537 | 180.8 / 272.3 |
| Laravel + Octane (Swoole) | blocking | 8 | 279.7 / 342.4 | 130.72 / 100.32 | 318.85 / 374.40 | 100 / 200 | 3.577 / 5.844 | 272.2 / 454.4 |
| Laravel + Octane (FrankenPHP) | blocking | 1 | 307.4 / 485.2 | 129.38 / 81.82 | 138.43 / 88.54 | 93 / 188 | 3.014 / 3.879 | 130.0 / 148.7 |
| Laravel + Octane (FrankenPHP) | blocking | 2 | 327.8 / 490.3 | 121.82 / 81.38 | 135.87 / 90.08 | 99 / 199 | 3.012 / 4.061 | 146.5 / 162.8 |
| Laravel + Octane (FrankenPHP) | blocking | 4 | 335.2 / 473.4 | 118.75 / 84.06 | 141.12 / 101.34 | 100 / 200 | 2.981 / 4.222 | 156.1 / 182.6 |
| Laravel + Octane (FrankenPHP) | blocking | 8 | 331.7 / 499.0 | 119.90 / 79.46 | 149.82 / 114.40 | 100 / 200 | 3.018 / 4.007 | 173.1 / 222.7 |

![](charts/light-laravel-eloquent-full-orm-workers-0us.svg)

#### Workers: Symfony, ORM projections, 250 µs database round trip

With as many workers as the coroutine runner has (1 per CPU), the difference in throughput is what coroutines do; further down the rows, blocking workers are added until the CPUs are busy, and the difference moves to memory and to the p99.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | coroutines | 1 | 2224.6 / 3410.6 | 17.56 / 12.57 | 22.65 / 18.66 | 100 / 197 | 0.449 / 0.580 | 74.8 / 85.4 |
| Symfony + swoole-bundle (coroutines) | coroutines | 2 | 2222.6 / 3351.3 | 14.84 / 11.64 | 34.06 / 23.53 | 100 / 197 | 0.450 / 0.587 | 86.6 / 95.4 |
| Symfony + swoole-bundle (no coroutines) | blocking | 1 | 670.0 / 1268.8 | 59.34 / 31.45 | 69.22 / 61.78 | 32 / 68 | 0.484 / 0.538 | 58.8 / 62.1 |
| Symfony + swoole-bundle (no coroutines) | blocking | 2 | 1205.9 / 2226.8 | 27.46 / 16.62 | 66.27 / 45.39 | 57 / 128 | 0.476 / 0.577 | 62.7 / 68.8 |
| Symfony + swoole-bundle (no coroutines) | blocking | 4 | 1834.2 / 3108.1 | 18.66 / 11.55 | 59.44 / 32.76 | 87 / 184 | 0.473 / 0.593 | 68.6 / 80.1 |
| Symfony + swoole-bundle (no coroutines) | blocking | 8 | 2087.8 / 3360.0 | 16.86 / 9.98 | 55.79 / 36.69 | 99 / 197 | 0.476 / 0.585 | 80.1 / 105.5 |
| Symfony + Swoole | blocking | 1 | 681.8 / 1297.8 | 58.32 / 30.81 | 67.30 / 60.30 | 31 / 66 | 0.455 / 0.505 | 46.0 / 49.3 |
| Symfony + Swoole | blocking | 2 | 1229.5 / 2291.5 | 32.57 / 14.20 | 52.94 / 49.17 | 55 / 125 | 0.451 / 0.546 | 49.2 / 56.3 |
| Symfony + Swoole | blocking | 4 | 1898.4 / 3235.2 | 18.44 / 10.76 | 56.50 / 35.06 | 86 / 185 | 0.452 / 0.572 | 55.9 / 69.5 |
| Symfony + Swoole | blocking | 8 | 2186.8 / 3458.2 | 15.14 / 9.88 | 53.42 / 32.66 | 99 / 198 | 0.455 / 0.572 | 69.4 / 95.2 |
| Symfony + FrankenPHP | blocking | 1 | 627.3 / 1240.3 | 63.25 / 32.02 | 73.25 / 38.29 | 43 / 91 | 0.687 / 0.731 | 58.5 / 72.3 |
| Symfony + FrankenPHP | blocking | 2 | 1092.2 / 2056.5 | 36.40 / 19.24 | 44.94 / 24.68 | 71 / 161 | 0.654 / 0.781 | 108.1 / 124.6 |
| Symfony + FrankenPHP | blocking | 4 | 1647.7 / 2558.7 | 24.02 / 15.50 | 30.65 / 19.59 | 96 / 196 | 0.582 / 0.768 | 78.8 / 99.4 |
| Symfony + FrankenPHP | blocking | 8 | 1654.0 / 2720.1 | 24.20 / 14.44 | 35.92 / 25.74 | 100 / 199 | 0.603 / 0.731 | 123.1 / 142.0 |

![](charts/light-symfony-orm-projections-workers-250us.svg)

#### Workers: Symfony, Doctrine entities (full ORM), 250 µs database round trip

With as many workers as the coroutine runner has (1 per CPU), the difference in throughput is what coroutines do; further down the rows, blocking workers are added until the CPUs are busy, and the difference moves to memory and to the p99.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines, entities) | coroutines | 1 | 1269.8 / 1952.9 | 30.65 / 20.12 | 39.76 / 32.06 | 100 / 200 | 0.788 / 1.022 | 78.8 / 86.7 |
| Symfony + swoole-bundle (coroutines, entities) | coroutines | 2 | 1299.3 / 1912.1 | 30.09 / 17.35 | 63.92 / 60.14 | 100 / 200 | 0.770 / 1.043 | 93.4 / 98.4 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 1 | 555.8 / 1022.4 | 71.52 / 39.09 | 81.95 / 77.60 | 44 / 94 | 0.785 / 0.917 | 59.4 / 63.2 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 2 | 920.9 / 1625.4 | 43.15 / 17.26 | 81.44 / 73.50 | 73 / 161 | 0.796 / 0.988 | 63.5 / 69.4 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 4 | 1223.3 / 1921.2 | 26.10 / 18.01 | 102.69 / 58.26 | 96 / 197 | 0.786 / 1.026 | 68.9 / 81.1 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 8 | 1240.3 / 1949.0 | 28.73 / 17.19 | 91.87 / 61.78 | 100 / 200 | 0.806 / 1.024 | 81.1 / 105.2 |
| Symfony + Swoole (objects) | blocking | 1 | 551.0 / 1026.3 | 72.22 / 38.96 | 80.93 / 76.77 | 44 / 94 | 0.794 / 0.913 | 46.0 / 50.3 |
| Symfony + Swoole (objects) | blocking | 2 | 928.6 / 1632.2 | 42.86 / 20.70 | 79.58 / 68.77 | 72 / 160 | 0.780 / 0.984 | 49.5 / 56.7 |
| Symfony + Swoole (objects) | blocking | 4 | 1247.2 / 1947.7 | 30.01 / 17.58 | 89.95 / 61.81 | 96 / 197 | 0.769 / 1.013 | 56.4 / 70.0 |
| Symfony + Swoole (objects) | blocking | 8 | 1274.4 / 1953.3 | 24.71 / 17.14 | 98.14 / 60.37 | 100 / 200 | 0.784 / 1.022 | 69.3 / 95.2 |
| Symfony + FrankenPHP (objects) | blocking | 1 | 512.3 / 968.9 | 77.54 / 41.01 | 87.65 / 47.47 | 53 / 114 | 1.040 / 1.177 | 59.8 / 72.5 |
| Symfony + FrankenPHP (objects) | blocking | 2 | 823.0 / 1427.1 | 48.50 / 27.86 | 61.84 / 32.70 | 83 / 181 | 1.014 / 1.270 | 94.1 / 93.9 |
| Symfony + FrankenPHP (objects) | blocking | 4 | 1061.4 / 1562.6 | 37.49 / 25.48 | 45.36 / 31.13 | 99 / 199 | 0.930 / 1.273 | 84.0 / 101.2 |
| Symfony + FrankenPHP (objects) | blocking | 8 | 1096.3 / 1582.8 | 36.40 / 25.08 | 52.91 / 38.32 | 100 / 200 | 0.912 / 1.258 | 113.1 / 140.4 |

![](charts/light-symfony-doctrine-entities-full-orm-workers-250us.svg)

#### Workers: Laravel, Eloquent (full ORM), 250 µs database round trip

With as many workers as the coroutine runner has (1 per CPU), the difference in throughput is what coroutines do; further down the rows, blocking workers are added until the CPUs are busy, and the difference moves to memory and to the p99.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | coroutines | 1 | 421.5 / 615.4 | 94.43 / 64.69 | 101.60 / 77.98 | 100 / 200 | 2.375 / 3.250 | 127.0 / 139.5 |
| Laravel + Nitromethane (coroutines) | coroutines | 2 | 415.4 / 606.6 | 95.52 / 64.91 | 117.98 / 97.63 | 100 / 200 | 2.410 / 3.298 | 133.9 / 149.2 |
| Laravel + Octane (Swoole) | blocking | 1 | 192.4 / 311.4 | 207.17 / 128.22 | 216.77 / 198.72 | 61 / 138 | 3.186 / 4.420 | 112.3 / 135.4 |
| Laravel + Octane (Swoole) | blocking | 2 | 258.5 / 369.6 | 153.66 / 76.83 | 312.96 / 296.83 | 85 / 186 | 3.292 / 5.022 | 135.2 / 181.0 |
| Laravel + Octane (Swoole) | blocking | 4 | 290.0 / 374.4 | 136.90 / 91.74 | 258.50 / 279.68 | 98 / 199 | 3.379 / 5.328 | 180.8 / 272.0 |
| Laravel + Octane (Swoole) | blocking | 8 | 284.7 / 348.0 | 117.54 / 98.98 | 442.75 / 339.33 | 100 / 200 | 3.513 / 5.748 | 272.3 / 451.7 |
| Laravel + Octane (FrankenPHP) | blocking | 1 | 202.9 / 362.5 | 196.42 / 109.86 | 208.70 / 118.05 | 62 / 134 | 3.059 / 3.703 | 130.4 / 148.5 |
| Laravel + Octane (FrankenPHP) | blocking | 2 | 280.7 / 459.7 | 142.14 / 86.75 | 156.99 / 94.37 | 85 / 183 | 3.027 / 3.991 | 144.2 / 156.9 |
| Laravel + Octane (FrankenPHP) | blocking | 4 | 322.8 / 482.6 | 123.62 / 82.53 | 139.07 / 97.76 | 96 / 199 | 2.988 / 4.128 | 153.3 / 177.6 |
| Laravel + Octane (FrankenPHP) | blocking | 8 | 337.5 / 488.7 | 118.05 / 81.12 | 144.58 / 115.94 | 100 / 200 | 2.955 / 4.090 | 178.5 / 219.4 |

![](charts/light-laravel-eloquent-full-orm-workers-250us.svg)

#### Database latency: Symfony, ORM projections

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | 2145 / 3468 | 2221 / 3415 | 2108 / 3384 | 2138 / 3306 | 2141 / 2325 |
| Symfony + swoole-bundle (no coroutines) | 1 | 1645 / 2602 | 670 / 1268 | 258 / 509 | 137 / 277 | 58 / 118 |
| Symfony + swoole-bundle (no coroutines) | 8 | 2114 / 3444 | 2071 / 3326 | 1662 / 3091 | 1094 / 2155 | 481 / 968 |
| Symfony + Swoole | 1 | 1747 / 2761 | 679 / 1295 | 259 / 513 | 138 / 276 | 58 / 118 |
| Symfony + Swoole | 8 | 2212 / 3487 | 2204 / 3450 | 1725 / 3175 | 1105 / 2179 | 482 / 971 |
| Symfony + FrankenPHP | 1 | 1323 / 2253 | 628 / 1239 | 253 / 514 | 138 / 281 | 58 / 119 |
| Symfony + FrankenPHP | 8 | 1714 / 2804 | 1612 / 2694 | 1544 / 2595 | 1051 / 2091 | 485 / 971 |

![](charts/light-symfony-orm-projections-latency.svg)

#### Database latency: Symfony, Doctrine entities (full ORM)

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines, entities) | 1 | 1272 / 1946 | 1285 / 1939 | 1247 / 1911 | 1349 / 1926 | 1247 / 1829 |
| Symfony + swoole-bundle (no coroutines, entities) | 1 | 1089 / 1688 | 555 / 1021 | 239 / 470 | 131 / 264 | 57 / 116 |
| Symfony + swoole-bundle (no coroutines, entities) | 8 | 1262 / 1965 | 1260 / 1962 | 1189 / 1916 | 956 / 1757 | 469 / 939 |
| Symfony + Swoole (objects) | 1 | 1081 / 1706 | 551 / 1032 | 238 / 473 | 132 / 264 | 57 / 114 |
| Symfony + Swoole (objects) | 8 | 1293 / 1978 | 1280 / 1981 | 1210 / 1943 | 964 / 1773 | 469 / 933 |
| Symfony + FrankenPHP (objects) | 1 | 908 / 1430 | 513 / 974 | 233 / 463 | 131 / 269 | 57 / 115 |
| Symfony + FrankenPHP (objects) | 8 | 1100 / 1597 | 1080 / 1595 | 1072 / 1568 | 897 / 1527 | 468 / 932 |

![](charts/light-symfony-doctrine-entities-full-orm-latency.svg)

#### Database latency: Laravel, Eloquent (full ORM)

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 419 / 618 | 422 / 619 | 421 / 617 | 424 / 618 | 418 / 605 |
| Laravel + Octane (Swoole) | 1 | 291 / 385 | 192 / 313 | 101 / 189 | 59 / 118 | 27 / 55 |
| Laravel + Octane (Swoole) | 8 | 282 / 371 | 283 / 352 | 287 / 348 | 257 / 338 | 181 / 319 |
| Laravel + Octane (FrankenPHP) | 1 | 307 / 486 | 203 / 364 | 104 / 198 | 61 / 124 | 27 / 57 |
| Laravel + Octane (FrankenPHP) | 8 | 326 / 486 | 337 / 501 | 321 / 488 | 290 / 472 | 199 / 390 |

![](charts/light-laravel-eloquent-full-orm-latency.svg)

#### Same load: Symfony, ORM projections, 1 ms database round trip

Every runner gets the same arrival rate, 70% of what the coroutine runner served: which worker counts sustain it, how long requests take, and what it costs.

| Runner | Workers per CPU | Requests/s asked | Sustained | p50 (ms) | p95 (ms) | p99 (ms) | Peak RAM (MiB) | DB connections |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | 1462 / 2290 | yes / yes | 4.2 / 5.1 | 5.5 / 7.1 | 6.1 / 10.7 | 74.6 / 82.3 | 40 / 42 |
| Symfony + swoole-bundle (no coroutines) | 1 | 1462 / 2290 | no / no | 12365.8 / 11669.5 | 23502.8 / 22175.7 | 24485.9 / 23142.4 | 58.9 / 62.0 | 1 / 2 |
| Symfony + swoole-bundle (no coroutines) | 2 | 1462 / 2290 | no / no | 9785.3 / 8441.9 | 18653.2 / 16011.3 | 19570.7 / 16748.5 | 62.3 / 68.5 | 2 / 4 |
| Symfony + swoole-bundle (no coroutines) | 4 | 1462 / 2290 | no / no | 4913.2 / 2350.1 | 9474.0 / 4655.1 | 10268.7 / 5060.6 | 68.6 / 80.3 | 4 / 8 |
| Symfony + swoole-bundle (no coroutines) | 8 | 1462 / 2290 | yes / yes | 4.3 / 4.3 | 5.6 / 5.6 | 6.4 / 6.4 | 80.2 / 102.6 | 8 / 16 |
| Symfony + swoole-bundle (no coroutines) | 16 | 1462 / 2290 | yes / yes | 4.3 / 4.3 | 5.7 / 5.7 | 6.1 / 6.5 | 102.2 / 148.4 | 16 / 32 |
| Symfony + Swoole | 1 | 1462 / 2290 | no / no | 12341.2 / 11636.7 | 23437.3 / 22110.2 | 24420.4 / 23093.2 | 45.9 / 49.4 | 1 / 2 |
| Symfony + Swoole | 2 | 1462 / 2290 | no / no | 9736.2 / 8362.0 | 18554.9 / 15896.6 | 19374.1 / 16625.7 | 49.5 / 56.5 | 2 / 4 |
| Symfony + Swoole | 4 | 1462 / 2290 | no / no | 4823.0 / 2292.7 | 9195.5 / 4454.4 | 9924.6 / 4900.9 | 56.8 / 69.6 | 4 / 8 |
| Symfony + Swoole | 8 | 1462 / 2290 | yes / yes | 4.2 / 4.2 | 5.5 / 5.6 | 6.1 / 6.4 | 69.6 / 94.8 | 8 / 16 |
| Symfony + Swoole | 16 | 1462 / 2290 | yes / yes | 4.2 / 4.3 | 5.5 / 5.7 | 6.2 / 6.5 | 96.0 / 146.7 | 16 / 32 |
| Symfony + FrankenPHP | 1 | 1462 / 2290 | no / no | 12415.0 / 11644.9 | 23584.8 / 22110.2 | 24584.2 / 23044.1 | 58.5 / 71.2 | 1 / 2 |
| Symfony + FrankenPHP | 2 | 1462 / 2290 | no / no | 9891.8 / 8425.5 | 18784.3 / 16011.3 | 19570.7 / 16691.2 | 77.7 / 85.1 | 2 / 4 |
| Symfony + FrankenPHP | 4 | 1462 / 2290 | no / no | 5429.2 / 2870.3 | 10301.4 / 5421.1 | 10727.4 / 5646.3 | 98.0 / 87.6 | 4 / 8 |
| Symfony + FrankenPHP | 8 | 1462 / 2290 | yes / yes | 7.9 / 5.8 | 14.9 / 8.9 | 22.5 / 12.3 | 88.5 / 113.6 | 8 / 16 |
| Symfony + FrankenPHP | 16 | 1462 / 2290 | no / yes | 12.8 / 6.3 | 24.1 / 10.0 | 35.8 / 14.5 | 121.6 / 133.0 | 16 / 32 |

![](charts/light-symfony-orm-projections-load.svg)

#### Same load: Symfony, Doctrine entities (full ORM), 1 ms database round trip

Every runner gets the same arrival rate, 70% of what the coroutine runner served: which worker counts sustain it, how long requests take, and what it costs.

| Runner | Workers per CPU | Requests/s asked | Sustained | p50 (ms) | p95 (ms) | p99 (ms) | Peak RAM (MiB) | DB connections |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines, entities) | 1 | 861 / 1315 | yes / yes | 4.6 / 5.6 | 6.0 / 7.4 | 6.5 / 8.6 | 77.7 / 89.6 | 40 / 50 |
| Symfony + swoole-bundle (no coroutines, entities) | 1 | 861 / 1315 | no / no | 10833.9 / 9637.9 | 20602.9 / 18309.1 | 21471.2 / 19259.4 | 59.4 / 63.2 | 1 / 2 |
| Symfony + swoole-bundle (no coroutines, entities) | 2 | 861 / 1315 | no / no | 6989.8 / 4638.7 | 13373.4 / 8908.8 | 14209.0 / 9572.4 | 63.2 / 69.2 | 2 / 4 |
| Symfony + swoole-bundle (no coroutines, entities) | 4 | 861 / 1315 | no / yes | 261.7 / 4.9 | 1325.6 / 6.2 | 1759.7 / 7.5 | 69.3 / 81.5 | 4 / 8 |
| Symfony + swoole-bundle (no coroutines, entities) | 8 | 861 / 1315 | yes / yes | 4.9 / 4.9 | 6.1 / 6.2 | 6.8 / 7.0 | 81.0 / 104.9 | 8 / 16 |
| Symfony + swoole-bundle (no coroutines, entities) | 16 | 861 / 1315 | yes / yes | 4.9 / 5.0 | 6.1 / 6.3 | 6.8 / 7.2 | 104.7 / 149.8 | 16 / 32 |
| Symfony + Swoole (objects) | 1 | 861 / 1315 | no / no | 10858.5 / 9605.1 | 20602.9 / 18260.0 | 21471.2 / 19079.2 | 45.9 / 49.9 | 1 / 2 |
| Symfony + Swoole (objects) | 2 | 861 / 1315 | no / no | 6944.8 / 4565.0 | 13283.3 / 8867.8 | 14045.2 / 9515.0 | 49.7 / 56.7 | 2 / 4 |
| Symfony + Swoole (objects) | 4 | 861 / 1315 | no / yes | 134.8 / 4.8 | 713.0 / 6.0 | 1112.6 / 7.2 | 56.4 / 69.8 | 4 / 8 |
| Symfony + Swoole (objects) | 8 | 861 / 1315 | yes / yes | 4.9 / 4.8 | 6.1 / 6.0 | 6.8 / 6.8 | 69.3 / 95.7 | 8 / 16 |
| Symfony + Swoole (objects) | 16 | 861 / 1315 | yes / yes | 5.0 / 5.2 | 6.2 / 6.6 | 7.0 / 7.6 | 95.7 / 144.0 | 16 / 32 |
| Symfony + FrankenPHP (objects) | 1 | 861 / 1315 | no / no | 10948.6 / 9736.2 | 20799.5 / 18473.0 | 21667.8 / 19259.4 | 58.5 / 72.2 | 1 / 2 |
| Symfony + FrankenPHP (objects) | 2 | 861 / 1315 | no / no | 7223.3 / 4999.2 | 13668.4 / 9465.9 | 14233.6 / 9867.3 | 77.1 / 81.2 | 2 / 4 |
| Symfony + FrankenPHP (objects) | 4 | 861 / 1315 | no / yes | 1498.6 / 98.0 | 2778.1 / 315.3 | 2903.0 / 365.4 | 88.4 / 113.3 | 4 / 8 |
| Symfony + FrankenPHP (objects) | 8 | 861 / 1315 | no / no | 6.3 / 324.2 | 10.0 / 2567.2 | 14.4 / 2761.7 | 95.1 / 136.6 | 8 / 16 |
| Symfony + FrankenPHP (objects) | 16 | 861 / 1315 | no / no | 6.5 / 4499.5 | 15.2 / 7591.9 | 30.5 / 7796.7 | 130.6 / 138.6 | 16 / 32 |

![](charts/light-symfony-doctrine-entities-full-orm-load.svg)

#### Same load: Laravel, Eloquent (full ORM), 1 ms database round trip

Every runner gets the same arrival rate, 70% of what the coroutine runner served: which worker counts sustain it, how long requests take, and what it costs.

| Runner | Workers per CPU | Requests/s asked | Sustained | p50 (ms) | p95 (ms) | p99 (ms) | Peak RAM (MiB) | DB connections |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 291 / 427 | yes / yes | 13.3 / 13.0 | 15.6 / 16.0 | 16.8 / 17.9 | 129.4 / 139.6 | 29 / 40 |
| Laravel + Octane (Swoole) | 1 | 291 / 427 | no / no | 9826.3 / 8382.5 | 18653.2 / 15962.1 | 19439.6 / 16801.8 | 111.8 / 135.4 | 1 / 2 |
| Laravel + Octane (Swoole) | 2 | 291 / 427 | no / no | 6043.6 / 4193.3 | 11989.0 / 8341.5 | 12898.3 / 9203.7 | 135.1 / 181.1 | 2 / 4 |
| Laravel + Octane (Swoole) | 4 | 291 / 427 | no / no | 2059.8 / 1874.4 | 4208.6 / 4220.9 | 4814.8 / 5122.0 | 180.8 / 272.3 | 4 / 8 |
| Laravel + Octane (Swoole) | 8 | 291 / 427 | no / no | 197.1 / 2233.3 | 950.0 / 4720.6 | 1520.1 / 5548.0 | 272.4 / 451.1 | 8 / 16 |
| Laravel + Octane (Swoole) | 16 | 291 / 427 | no / no | 2327.6 / 3300.4 | 4782.1 / 6920.2 | 5814.3 / 7706.6 | 454.8 / 814.1 | 16 / 32 |
| Laravel + Octane (FrankenPHP) | 1 | 291 / 427 | no / no | 9703.4 / 8058.9 | 18391.0 / 15339.5 | 19161.1 / 15978.5 | 129.9 / 148.7 | 1 / 2 |
| Laravel + Octane (FrankenPHP) | 2 | 291 / 427 | no / no | 5670.9 / 3013.6 | 10793.0 / 5707.8 | 11235.3 / 5949.4 | 141.0 / 157.9 | 2 / 4 |
| Laravel + Octane (FrankenPHP) | 4 | 291 / 427 | no / yes | 1283.6 / 14.4 | 2401.3 / 18.7 | 2509.8 / 22.3 | 153.2 / 169.6 | 4 / 8 |
| Laravel + Octane (FrankenPHP) | 8 | 291 / 427 | yes / yes | 17.3 / 14.2 | 25.6 / 18.4 | 32.3 / 21.7 | 173.2 / 213.7 | 8 / 16 |
| Laravel + Octane (FrankenPHP) | 16 | 291 / 427 | yes / yes | 17.4 / 14.5 | 25.8 / 18.8 | 32.2 / 22.0 | 206.7 / 260.3 | 16 / 32 |

![](charts/light-laravel-eloquent-full-orm-load.svg)

### Half a megabyte a request

The same requests, each also reading 0.5 MB from MySQL (64 rows of 8 KiB) and answering with its size and checksum: every request in flight holds that data, in a blocking worker and in a coroutine alike.

#### Workers: Symfony, ORM projections

With the database on the same host a query costs almost no waiting, so blocking workers keep a CPU busy with few of them: this is the case coroutines gain least in.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | coroutines | 1 | 1521.8 / 2273.2 | 25.67 / 18.92 | 32.46 / 26.46 | 100 / 199 | 0.657 / 0.877 | 86.3 / 99.2 |
| Symfony + swoole-bundle (coroutines) | coroutines | 2 | 1485.7 / 2219.9 | 25.78 / 10.54 | 37.71 / 54.35 | 100 / 199 | 0.673 / 0.899 | 104.3 / 114.4 |
| Symfony + swoole-bundle (no coroutines) | blocking | 1 | 972.5 / 1493.7 | 40.88 / 27.05 | 49.65 / 37.01 | 79 / 150 | 0.810 / 0.999 | 59.8 / 64.4 |
| Symfony + swoole-bundle (no coroutines) | blocking | 2 | 1301.1 / 1990.9 | 27.13 / 16.84 | 48.14 / 57.87 | 94 / 181 | 0.722 / 0.912 | 64.3 / 74.2 |
| Symfony + swoole-bundle (no coroutines) | blocking | 4 | 1435.1 / 2183.6 | 14.70 / 15.76 | 87.71 / 54.19 | 100 / 195 | 0.696 / 0.891 | 73.9 / 91.0 |
| Symfony + swoole-bundle (no coroutines) | blocking | 8 | 1443.0 / 2224.5 | 24.65 / 14.88 | 73.95 / 57.55 | 100 / 196 | 0.693 / 0.882 | 91.2 / 125.8 |
| Symfony + Swoole | blocking | 1 | 990.7 / 1528.3 | 40.05 / 26.09 | 49.14 / 53.33 | 78 / 149 | 0.790 / 0.976 | 46.6 / 53.0 |
| Symfony + Swoole | blocking | 2 | 1347.1 / 2046.8 | 29.78 / 16.97 | 38.70 / 54.99 | 94 / 181 | 0.696 / 0.887 | 51.9 / 60.9 |
| Symfony + Swoole | blocking | 4 | 1495.5 / 2229.5 | 17.94 / 15.03 | 86.94 / 55.92 | 100 / 197 | 0.667 / 0.882 | 60.8 / 78.4 |
| Symfony + Swoole | blocking | 8 | 1486.3 / 2285.8 | 23.69 / 14.68 | 70.43 / 51.86 | 100 / 197 | 0.673 / 0.866 | 78.8 / 113.3 |
| Symfony + FrankenPHP | blocking | 1 | 857.1 / 1403.1 | 46.10 / 28.20 | 54.67 / 36.08 | 86 / 167 | 1.008 / 1.193 | 60.0 / 75.2 |
| Symfony + FrankenPHP | blocking | 2 | 1085.5 / 1686.9 | 36.53 / 23.45 | 44.43 / 29.93 | 98 / 193 | 0.901 / 1.142 | 95.5 / 127.4 |
| Symfony + FrankenPHP | blocking | 4 | 1256.0 / 1774.9 | 31.70 / 22.46 | 40.91 / 29.13 | 100 / 198 | 0.795 / 1.118 | 94.0 / 127.3 |
| Symfony + FrankenPHP | blocking | 8 | 1253.5 / 1801.4 | 31.72 / 22.02 | 48.50 / 35.54 | 100 / 199 | 0.798 / 1.096 | 129.6 / 162.7 |

![](charts/heavy-symfony-orm-projections-workers-0us.svg)

#### Workers: Symfony, Doctrine entities (full ORM)

With the database on the same host a query costs almost no waiting, so blocking workers keep a CPU busy with few of them: this is the case coroutines gain least in.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines, entities) | coroutines | 1 | 872.3 / 1251.9 | 44.85 / 11.20 | 56.50 / 67.68 | 100 / 200 | 1.147 / 1.597 | 95.7 / 114.5 |
| Symfony + swoole-bundle (coroutines, entities) | coroutines | 2 | 857.2 / 1211.0 | 44.72 / 27.48 | 58.03 / 73.95 | 100 / 200 | 1.168 / 1.650 | 120.0 / 129.2 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 1 | 675.8 / 1010.6 | 58.86 / 39.92 | 67.04 / 74.40 | 85 / 166 | 1.257 / 1.644 | 61.2 / 66.6 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 2 | 860.0 / 1275.8 | 46.06 / 19.40 | 82.02 / 101.41 | 97 / 195 | 1.126 / 1.527 | 66.6 / 76.5 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 4 | 881.9 / 1299.6 | 34.90 / 26.63 | 148.03 / 92.00 | 100 / 200 | 1.134 / 1.535 | 76.4 / 95.5 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 8 | 886.0 / 1208.2 | 40.75 / 27.30 | 102.43 / 104.93 | 100 / 200 | 1.129 / 1.653 | 95.6 / 133.7 |
| Symfony + Swoole (objects) | blocking | 1 | 678.6 / 1026.2 | 58.64 / 39.98 | 67.55 / 73.95 | 85 / 167 | 1.251 / 1.635 | 48.1 / 53.4 |
| Symfony + Swoole (objects) | blocking | 2 | 867.3 / 1269.1 | 45.78 / 28.55 | 68.13 / 87.52 | 97 / 194 | 1.118 / 1.528 | 53.4 / 67.4 |
| Symfony + Swoole (objects) | blocking | 4 | 887.6 / 1308.1 | 37.17 / 25.19 | 126.43 / 96.86 | 100 / 200 | 1.126 / 1.526 | 65.8 / 85.8 |
| Symfony + Swoole (objects) | blocking | 8 | 889.4 / 1297.9 | 35.54 / 26.23 | 151.87 / 90.02 | 100 / 200 | 1.124 / 1.539 | 84.0 / 125.8 |
| Symfony + FrankenPHP (objects) | blocking | 1 | 582.1 / 924.1 | 68.13 / 43.02 | 77.66 / 50.03 | 90 / 179 | 1.548 / 1.933 | 60.8 / 77.8 |
| Symfony + FrankenPHP (objects) | blocking | 2 | 691.9 / 1037.3 | 57.65 / 38.45 | 69.73 / 43.34 | 99 / 197 | 1.425 / 1.909 | 94.3 / 107.1 |
| Symfony + FrankenPHP (objects) | blocking | 4 | 735.3 / 1060.6 | 54.26 / 37.62 | 65.23 / 45.65 | 100 / 200 | 1.360 / 1.883 | 100.7 / 117.6 |
| Symfony + FrankenPHP (objects) | blocking | 8 | 772.5 / 1049.3 | 51.54 / 38.06 | 71.46 / 57.62 | 100 / 200 | 1.295 / 1.898 | 119.9 / 162.6 |

![](charts/heavy-symfony-doctrine-entities-full-orm-workers-0us.svg)

#### Workers: Laravel, Eloquent (full ORM)

With the database on the same host a query costs almost no waiting, so blocking workers keep a CPU busy with few of them: this is the case coroutines gain least in.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | coroutines | 1 | 336.8 / 485.2 | 118.11 / 81.76 | 125.34 / 96.42 | 100 / 200 | 2.971 / 4.124 | 130.9 / 147.5 |
| Laravel + Nitromethane (coroutines) | coroutines | 2 | 332.1 / 477.2 | 119.39 / 83.55 | 141.89 / 127.97 | 100 / 200 | 3.013 / 4.192 | 143.0 / 161.6 |
| Laravel + Octane (Swoole) | blocking | 1 | 222.7 / 305.3 | 179.26 / 127.71 | 185.02 / 256.45 | 92 / 187 | 4.115 / 6.135 | 113.7 / 138.8 |
| Laravel + Octane (Swoole) | blocking | 2 | 241.0 / 314.1 | 164.67 / 99.94 | 215.10 / 379.26 | 98 / 198 | 4.083 / 6.316 | 138.3 / 188.8 |
| Laravel + Octane (Swoole) | blocking | 4 | 242.9 / 291.1 | 174.40 / 119.58 | 391.04 / 377.73 | 100 / 200 | 4.112 / 6.866 | 188.3 / 287.2 |
| Laravel + Octane (Swoole) | blocking | 8 | 237.9 / 275.8 | 153.15 / 128.29 | 429.70 / 376.19 | 100 / 200 | 4.204 / 7.251 | 286.9 / 484.3 |
| Laravel + Octane (FrankenPHP) | blocking | 1 | 239.9 / 375.6 | 165.82 / 106.08 | 175.81 / 112.54 | 92 / 187 | 3.838 / 4.978 | 131.2 / 151.1 |
| Laravel + Octane (FrankenPHP) | blocking | 2 | 256.9 / 396.5 | 155.33 / 100.70 | 170.30 / 109.66 | 99 / 198 | 3.844 / 4.996 | 145.6 / 162.0 |
| Laravel + Octane (FrankenPHP) | blocking | 4 | 264.5 / 390.2 | 150.98 / 102.24 | 167.87 / 117.79 | 100 / 200 | 3.777 / 5.118 | 156.1 / 185.0 |
| Laravel + Octane (FrankenPHP) | blocking | 8 | 267.6 / 383.3 | 148.93 / 104.93 | 175.30 / 129.38 | 100 / 200 | 3.738 / 5.216 | 182.4 / 225.1 |

![](charts/heavy-laravel-eloquent-full-orm-workers-0us.svg)

#### Workers: Symfony, ORM projections, 250 µs database round trip

With as many workers as the coroutine runner has (1 per CPU), the difference in throughput is what coroutines do; further down the rows, blocking workers are added until the CPUs are busy, and the difference moves to memory and to the p99.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | coroutines | 1 | 1467.0 / 1739.0 | 26.58 / 22.60 | 35.15 / 35.92 | 100 / 154 | 0.682 / 0.883 | 84.2 / 97.3 |
| Symfony + swoole-bundle (coroutines) | coroutines | 2 | 1442.7 / 1722.4 | 31.54 / 22.79 | 40.75 / 37.49 | 100 / 163 | 0.693 / 0.925 | 104.5 / 119.8 |
| Symfony + swoole-bundle (no coroutines) | blocking | 1 | 460.9 / 803.5 | 86.30 / 49.68 | 97.38 / 97.63 | 35 / 67 | 0.760 / 0.835 | 59.7 / 64.4 |
| Symfony + swoole-bundle (no coroutines) | blocking | 2 | 767.2 / 1192.4 | 51.92 / 32.12 | 88.35 / 75.68 | 58 / 106 | 0.744 / 0.868 | 64.5 / 74.0 |
| Symfony + swoole-bundle (no coroutines) | blocking | 4 | 1096.4 / 1493.0 | 31.53 / 22.79 | 99.68 / 77.47 | 81 / 135 | 0.740 / 0.889 | 73.5 / 90.6 |
| Symfony + swoole-bundle (no coroutines) | blocking | 8 | 1296.6 / 1642.0 | 26.55 / 21.05 | 83.87 / 66.14 | 93 / 152 | 0.720 / 0.899 | 90.7 / 123.4 |
| Symfony + Swoole | blocking | 1 | 463.4 / 809.1 | 85.79 / 49.36 | 96.67 / 96.74 | 35 / 66 | 0.745 / 0.804 | 46.6 / 53.1 |
| Symfony + Swoole | blocking | 2 | 774.5 / 1204.4 | 51.28 / 29.06 | 87.26 / 84.58 | 56 / 103 | 0.713 / 0.838 | 51.5 / 60.8 |
| Symfony + Swoole | blocking | 4 | 1112.4 / 1484.4 | 32.74 / 22.66 | 99.30 / 83.68 | 80 / 132 | 0.720 / 0.881 | 60.4 / 78.3 |
| Symfony + Swoole | blocking | 8 | 1336.2 / 1642.9 | 25.77 / 21.61 | 79.58 / 64.62 | 93 / 151 | 0.697 / 0.920 | 78.0 / 113.4 |
| Symfony + FrankenPHP | blocking | 1 | 441.2 / 781.1 | 90.02 / 50.80 | 101.60 / 62.38 | 43 / 86 | 0.966 / 1.086 | 58.9 / 74.0 |
| Symfony + FrankenPHP | blocking | 2 | 721.0 / 1143.9 | 55.12 / 34.61 | 68.96 / 46.32 | 68 / 133 | 0.940 / 1.149 | 87.6 / 90.2 |
| Symfony + FrankenPHP | blocking | 4 | 981.5 / 1408.4 | 40.34 / 28.07 | 50.74 / 37.26 | 90 / 163 | 0.911 / 1.164 | 97.0 / 93.5 |
| Symfony + FrankenPHP | blocking | 8 | 1127.8 / 1585.8 | 35.15 / 24.84 | 45.36 / 34.61 | 98 / 182 | 0.872 / 1.135 | 104.4 / 135.5 |

![](charts/heavy-symfony-orm-projections-workers-250us.svg)

#### Workers: Symfony, Doctrine entities (full ORM), 250 µs database round trip

With as many workers as the coroutine runner has (1 per CPU), the difference in throughput is what coroutines do; further down the rows, blocking workers are added until the CPUs are busy, and the difference moves to memory and to the p99.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines, entities) | coroutines | 1 | 850.3 / 1264.8 | 46.16 / 33.78 | 57.52 / 47.60 | 100 / 197 | 1.177 / 1.560 | 93.6 / 104.0 |
| Symfony + swoole-bundle (coroutines, entities) | coroutines | 2 | 766.7 / 1222.9 | 59.63 / 32.02 | 106.14 / 72.22 | 100 / 197 | 1.306 / 1.612 | 118.0 / 119.9 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 1 | 379.9 / 672.3 | 104.80 / 59.82 | 114.59 / 115.49 | 46 / 92 | 1.193 / 1.364 | 61.3 / 66.8 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 2 | 605.9 / 980.8 | 65.76 / 30.90 | 126.82 / 126.24 | 72 / 144 | 1.181 / 1.471 | 66.4 / 76.0 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 4 | 806.7 / 1209.0 | 50.35 / 29.50 | 115.74 / 93.92 | 94 / 182 | 1.166 / 1.513 | 76.3 / 95.1 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 8 | 829.3 / 1242.1 | 38.74 / 27.53 | 143.30 / 93.86 | 100 / 195 | 1.203 / 1.570 | 95.3 / 132.5 |
| Symfony + Swoole (objects) | blocking | 1 | 378.7 / 670.3 | 105.06 / 59.86 | 115.68 / 115.55 | 46 / 92 | 1.194 / 1.367 | 48.2 / 53.4 |
| Symfony + Swoole (objects) | blocking | 2 | 608.8 / 989.4 | 65.82 / 32.02 | 101.60 / 112.29 | 72 / 145 | 1.172 / 1.470 | 53.4 / 65.3 |
| Symfony + Swoole (objects) | blocking | 4 | 812.0 / 1213.5 | 45.26 / 26.66 | 131.78 / 107.62 | 94 / 183 | 1.164 / 1.511 | 65.5 / 85.0 |
| Symfony + Swoole (objects) | blocking | 8 | 871.1 / 1297.5 | 39.79 / 26.84 | 131.39 / 85.09 | 100 / 197 | 1.145 / 1.517 | 85.6 / 123.1 |
| Symfony + FrankenPHP (objects) | blocking | 1 | 355.8 / 627.5 | 111.65 / 63.25 | 122.59 / 75.04 | 54 / 109 | 1.499 / 1.726 | 60.4 / 75.2 |
| Symfony + FrankenPHP (objects) | blocking | 2 | 554.3 / 891.1 | 71.78 / 44.56 | 86.75 / 55.18 | 81 / 166 | 1.454 / 1.867 | 82.6 / 87.1 |
| Symfony + FrankenPHP (objects) | blocking | 4 | 679.5 / 1021.4 | 58.61 / 38.96 | 67.30 / 45.97 | 97 / 193 | 1.434 / 1.894 | 88.5 / 101.4 |
| Symfony + FrankenPHP (objects) | blocking | 8 | 756.3 / 1039.8 | 52.78 / 38.19 | 68.32 / 52.98 | 100 / 198 | 1.321 / 1.899 | 112.3 / 158.6 |

![](charts/heavy-symfony-doctrine-entities-full-orm-workers-250us.svg)

#### Workers: Laravel, Eloquent (full ORM), 250 µs database round trip

With as many workers as the coroutine runner has (1 per CPU), the difference in throughput is what coroutines do; further down the rows, blocking workers are added until the CPUs are busy, and the difference moves to memory and to the p99.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | coroutines | 1 | 335.3 / 486.6 | 118.50 / 81.95 | 129.18 / 103.84 | 100 / 200 | 2.984 / 4.110 | 133.0 / 148.3 |
| Laravel + Nitromethane (coroutines) | coroutines | 2 | 332.5 / 476.0 | 119.46 / 84.06 | 148.54 / 130.40 | 100 / 200 | 3.011 / 4.202 | 141.9 / 161.6 |
| Laravel + Octane (Swoole) | blocking | 1 | 148.1 / 246.1 | 269.18 / 162.24 | 279.17 / 227.65 | 60 / 132 | 4.052 / 5.345 | 114.0 / 139.0 |
| Laravel + Octane (Swoole) | blocking | 2 | 199.8 / 300.1 | 199.36 / 91.81 | 398.98 / 349.06 | 84 / 179 | 4.230 / 5.961 | 139.0 / 188.2 |
| Laravel + Octane (Swoole) | blocking | 4 | 226.0 / 315.9 | 177.86 / 115.04 | 323.20 / 397.70 | 96 / 197 | 4.226 / 6.252 | 187.8 / 287.1 |
| Laravel + Octane (Swoole) | blocking | 8 | 217.3 / 302.2 | 139.20 / 116.00 | 512.90 / 354.43 | 99 / 200 | 4.536 / 6.613 | 286.1 / 481.3 |
| Laravel + Octane (FrankenPHP) | blocking | 1 | 155.3 / 284.5 | 256.96 / 139.84 | 267.39 / 151.49 | 60 / 129 | 3.861 / 4.533 | 131.0 / 150.0 |
| Laravel + Octane (FrankenPHP) | blocking | 2 | 223.7 / 359.1 | 178.24 / 111.14 | 192.96 / 119.97 | 85 / 176 | 3.780 / 4.937 | 143.6 / 161.8 |
| Laravel + Octane (FrankenPHP) | blocking | 4 | 255.8 / 392.6 | 156.10 / 101.60 | 171.71 / 116.32 | 96 / 196 | 3.739 / 4.996 | 158.1 / 184.3 |
| Laravel + Octane (FrankenPHP) | blocking | 8 | 256.3 / 404.7 | 155.58 / 98.53 | 180.29 / 128.80 | 99 / 199 | 3.864 / 4.912 | 181.9 / 235.0 |

![](charts/heavy-laravel-eloquent-full-orm-workers-250us.svg)

#### Database latency: Symfony, ORM projections

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | 1537 / 2201 | 1430 / 1771 | 1451 / 1718 | 1438 / 1702 | 1387 / 1456 |
| Symfony + swoole-bundle (no coroutines) | 1 | 972 / 1495 | 459 / 806 | 189 / 363 | 102 / 205 | 44 / 88 |
| Symfony + swoole-bundle (no coroutines) | 8 | 1443 / 2131 | 1287 / 1668 | 1068 / 1482 | 763 / 1335 | 359 / 714 |
| Symfony + Swoole | 1 | 986 / 1523 | 462 / 819 | 190 / 367 | 102 / 205 | 44 / 88 |
| Symfony + Swoole | 8 | 1456 / 2169 | 1335 / 1686 | 1082 / 1540 | 771 / 1336 | 359 / 718 |
| Symfony + FrankenPHP | 1 | 848 / 1396 | 438 / 798 | 186 / 370 | 102 / 209 | 43 / 88 |
| Symfony + FrankenPHP | 8 | 1191 / 1819 | 1150 / 1585 | 985 / 1450 | 728 / 1284 | 359 / 709 |

![](charts/heavy-symfony-orm-projections-latency.svg)

#### Database latency: Symfony, Doctrine entities (full ORM)

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines, entities) | 1 | 823 / 1255 | 852 / 1218 | 819 / 1210 | 853 / 1218 | 811 / 1102 |
| Symfony + swoole-bundle (no coroutines, entities) | 1 | 673 / 1013 | 382 / 671 | 174 / 335 | 97 / 196 | 43 / 86 |
| Symfony + swoole-bundle (no coroutines, entities) | 8 | 879 / 1283 | 855 / 1284 | 820 / 1196 | 663 / 1128 | 348 / 690 |
| Symfony + Swoole (objects) | 1 | 675 / 1028 | 381 / 673 | 175 / 335 | 98 / 196 | 43 / 86 |
| Symfony + Swoole (objects) | 8 | 871 / 1290 | 856 / 1279 | 829 / 1214 | 665 / 1121 | 346 / 688 |
| Symfony + FrankenPHP (objects) | 1 | 580 / 921 | 354 / 629 | 169 / 332 | 96 / 198 | 43 / 86 |
| Symfony + FrankenPHP (objects) | 8 | 729 / 1078 | 744 / 1004 | 713 / 1004 | 607 / 977 | 347 / 667 |

![](charts/heavy-symfony-doctrine-entities-full-orm-latency.svg)

#### Database latency: Laravel, Eloquent (full ORM)

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 328 / 478 | 335 / 479 | 335 / 480 | 331 / 487 | 333 / 475 |
| Laravel + Octane (Swoole) | 1 | 221 / 304 | 148 / 245 | 77 / 145 | 45 / 90 | 21 / 42 |
| Laravel + Octane (Swoole) | 8 | 212 / 270 | 227 / 265 | 210 / 282 | 198 / 276 | 143 / 240 |
| Laravel + Octane (FrankenPHP) | 1 | 238 / 373 | 156 / 284 | 77 / 152 | 47 / 94 | 21 / 43 |
| Laravel + Octane (FrankenPHP) | 8 | 270 / 377 | 269 / 403 | 249 / 384 | 232 / 371 | 157 / 300 |

![](charts/heavy-laravel-eloquent-full-orm-latency.svg)

#### Same load: Symfony, ORM projections, 1 ms database round trip

Every runner gets the same arrival rate, 70% of what the coroutine runner served: which worker counts sustain it, how long requests take, and what it costs.

| Runner | Workers per CPU | Requests/s asked | Sustained | p50 (ms) | p95 (ms) | p99 (ms) | Peak RAM (MiB) | DB connections |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | 1009 / 1184 | yes / yes | 6.8 / 7.4 | 8.8 / 10.0 | 11.8 / 14.5 | 82.1 / 98.1 | 40 / 54 |
| Symfony + swoole-bundle (no coroutines) | 1 | 1009 / 1184 | no / no | 12202.0 / 10375.2 | 23175.2 / 19718.1 | 24141.8 / 20602.9 | 59.7 / 64.2 | 1 / 2 |
| Symfony + swoole-bundle (no coroutines) | 2 | 1009 / 1184 | no / no | 9588.7 / 6055.9 | 18260.0 / 11546.6 | 19390.5 / 12193.8 | 64.2 / 73.4 | 2 / 4 |
| Symfony + swoole-bundle (no coroutines) | 4 | 1009 / 1184 | no / yes | 4913.2 / 24.4 | 9375.7 / 80.5 | 10047.5 / 136.3 | 73.0 / 90.1 | 4 / 8 |
| Symfony + swoole-bundle (no coroutines) | 8 | 1009 / 1184 | yes / yes | 7.0 / 6.8 | 10.4 / 8.9 | 17.0 / 12.7 | 90.0 / 123.5 | 8 / 16 |
| Symfony + swoole-bundle (no coroutines) | 16 | 1009 / 1184 | yes / yes | 7.0 / 7.5 | 9.0 / 10.4 | 11.5 / 15.3 | 123.7 / 190.0 | 16 / 32 |
| Symfony + Swoole | 1 | 1009 / 1184 | no / no | 12202.0 / 10342.4 | 23158.8 / 19619.8 | 24125.4 / 20504.6 | 46.6 / 52.9 | 1 / 2 |
| Symfony + Swoole | 2 | 1009 / 1184 | no / no | 9596.9 / 6002.7 | 18210.8 / 11407.4 | 19013.6 / 12111.9 | 51.6 / 60.6 | 2 / 4 |
| Symfony + Swoole | 4 | 1009 / 1184 | no / yes | 4831.2 / 21.5 | 9441.3 / 53.7 | 10448.9 / 79.7 | 60.5 / 78.1 | 4 / 8 |
| Symfony + Swoole | 8 | 1009 / 1184 | yes / yes | 6.8 / 6.8 | 10.0 / 8.8 | 16.3 / 12.5 | 77.8 / 112.1 | 8 / 16 |
| Symfony + Swoole | 16 | 1009 / 1184 | yes / yes | 6.9 / 7.5 | 9.0 / 10.5 | 12.5 / 15.5 | 111.3 / 179.9 | 16 / 32 |
| Symfony + FrankenPHP | 1 | 1009 / 1184 | no / no | 12242.9 / 10285.1 | 23224.3 / 19537.9 | 24207.4 / 20357.1 | 58.9 / 74.3 | 1 / 2 |
| Symfony + FrankenPHP | 2 | 1009 / 1184 | no / no | 9613.3 / 6150.1 | 18276.4 / 11661.3 | 19046.4 / 12152.8 | 74.5 / 86.7 | 2 / 4 |
| Symfony + FrankenPHP | 4 | 1009 / 1184 | no / no | 5318.7 / 372.9 | 10113.0 / 843.0 | 10530.8 / 951.0 | 93.7 / 113.2 | 4 / 8 |
| Symfony + FrankenPHP | 8 | 1009 / 1184 | no / no | 188.2 / 869.1 | 322.2 / 2876.4 | 353.2 / 3632.1 | 96.5 / 145.3 | 8 / 16 |
| Symfony + FrankenPHP | 16 | 1009 / 1184 | no / no | 12.5 / 1660.4 | 9211.9 / 4193.3 | 10481.7 / 4737.0 | 141.2 / 178.9 | 16 / 32 |

![](charts/heavy-symfony-orm-projections-load.svg)

#### Same load: Symfony, Doctrine entities (full ORM), 1 ms database round trip

Every runner gets the same arrival rate, 70% of what the coroutine runner served: which worker counts sustain it, how long requests take, and what it costs.

| Runner | Workers per CPU | Requests/s asked | Sustained | p50 (ms) | p95 (ms) | p99 (ms) | Peak RAM (MiB) | DB connections |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines, entities) | 1 | 590 / 846 | yes / yes | 7.2 / 9.1 | 8.7 / 11.9 | 9.9 / 15.1 | 87.3 / 105.6 | 47 / 52 |
| Symfony + swoole-bundle (no coroutines, entities) | 1 | 590 / 846 | no / no | 10563.6 / 9064.4 | 20062.2 / 17211.4 | 20914.2 / 17965.1 | 61.3 / 66.5 | 1 / 2 |
| Symfony + swoole-bundle (no coroutines, entities) | 2 | 590 / 846 | no / no | 6547.5 / 3832.8 | 12570.6 / 7325.7 | 13226.0 / 8128.5 | 66.3 / 76.1 | 2 / 4 |
| Symfony + swoole-bundle (no coroutines, entities) | 4 | 590 / 846 | no / yes | 124.8 / 7.3 | 708.4 / 9.0 | 1211.9 / 12.2 | 76.0 / 94.3 | 4 / 8 |
| Symfony + swoole-bundle (no coroutines, entities) | 8 | 590 / 846 | yes / yes | 7.3 / 7.3 | 8.9 / 9.0 | 10.3 / 11.0 | 94.6 / 131.7 | 8 / 16 |
| Symfony + swoole-bundle (no coroutines, entities) | 16 | 590 / 846 | yes / yes | 8.1 / 7.7 | 9.9 / 9.8 | 11.7 / 12.8 | 131.5 / 204.9 | 16 / 32 |
| Symfony + Swoole (objects) | 1 | 590 / 846 | no / no | 10563.6 / 8974.3 | 20095.0 / 17244.2 | 20946.9 / 18112.5 | 48.1 / 53.3 | 1 / 2 |
| Symfony + Swoole (objects) | 2 | 590 / 846 | no / no | 6580.2 / 3757.1 | 12529.7 / 7391.2 | 13381.6 / 8198.1 | 53.3 / 65.1 | 2 / 4 |
| Symfony + Swoole (objects) | 4 | 590 / 846 | no / yes | 168.0 / 7.2 | 780.0 / 9.0 | 1289.7 / 12.1 | 65.4 / 84.5 | 4 / 8 |
| Symfony + Swoole (objects) | 8 | 590 / 846 | yes / yes | 7.2 / 7.9 | 8.6 / 10.1 | 9.8 / 13.0 | 84.5 / 121.9 | 8 / 16 |
| Symfony + Swoole (objects) | 16 | 590 / 846 | yes / yes | 7.8 / 9.1 | 9.4 / 12.0 | 10.9 / 15.5 | 121.6 / 199.6 | 16 / 32 |
| Symfony + FrankenPHP (objects) | 1 | 590 / 846 | no / no | 10727.4 / 9154.6 | 20340.7 / 17342.5 | 21192.7 / 18079.7 | 60.8 / 75.3 | 1 / 2 |
| Symfony + FrankenPHP (objects) | 2 | 590 / 846 | no / no | 6903.8 / 4315.1 | 13078.5 / 8136.7 | 13643.8 / 8482.8 | 75.4 / 84.1 | 2 / 4 |
| Symfony + FrankenPHP (objects) | 4 | 590 / 846 | no / yes | 1354.2 / 77.9 | 2483.2 / 339.6 | 2581.5 / 416.4 | 88.6 / 109.7 | 4 / 8 |
| Symfony + FrankenPHP (objects) | 8 | 590 / 846 | no / no | 745.7 / 602.9 | 4474.9 / 1466.9 | 4679.7 / 1660.4 | 100.8 / 151.0 | 8 / 16 |
| Symfony + FrankenPHP (objects) | 16 | 590 / 846 | no / no | 4974.6 / 1643.0 | 9277.4 / 5429.2 | 9515.0 / 5707.8 | 150.7 / 189.2 | 16 / 32 |

![](charts/heavy-symfony-doctrine-entities-full-orm-load.svg)

#### Same load: Laravel, Eloquent (full ORM), 1 ms database round trip

Every runner gets the same arrival rate, 70% of what the coroutine runner served: which worker counts sustain it, how long requests take, and what it costs.

| Runner | Workers per CPU | Requests/s asked | Sustained | p50 (ms) | p95 (ms) | p99 (ms) | Peak RAM (MiB) | DB connections |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 230 / 338 | yes / yes | 16.6 / 17.0 | 20.1 / 20.7 | 21.9 / 23.0 | 136.4 / 144.6 | 39 / 40 |
| Laravel + Octane (Swoole) | 1 | 230 / 338 | no / no | 10039.3 / 8499.2 | 19062.8 / 16191.5 | 19865.6 / 17375.2 | 113.8 / 138.9 | 1 / 2 |
| Laravel + Octane (Swoole) | 2 | 230 / 338 | no / no | 6244.4 / 4474.9 | 12185.6 / 8630.3 | 13701.1 / 9359.4 | 138.8 / 188.2 | 2 / 4 |
| Laravel + Octane (Swoole) | 4 | 230 / 338 | no / no | 2155.5 / 1783.3 | 4778.0 / 4082.7 | 5707.8 / 5179.4 | 187.1 / 287.1 | 4 / 8 |
| Laravel + Octane (Swoole) | 8 | 230 / 338 | no / no | 763.6 / 2450.4 | 2200.6 / 5118.0 | 3296.3 / 5933.1 | 286.7 / 484.0 | 8 / 16 |
| Laravel + Octane (Swoole) | 16 | 230 / 338 | no / no | 1395.2 / 3935.2 | 3884.0 / 7264.3 | 4585.5 / 8548.4 | 485.7 / 872.6 | 16 / 32 |
| Laravel + Octane (FrankenPHP) | 1 | 230 / 338 | no / no | 9842.7 / 8214.5 | 18718.7 / 15618.0 | 19521.5 / 16281.6 | 131.3 / 150.6 | 1 / 2 |
| Laravel + Octane (FrankenPHP) | 2 | 230 / 338 | no / no | 5744.6 / 3152.9 | 10907.6 / 5933.1 | 11374.6 / 6191.1 | 141.5 / 163.7 | 2 / 4 |
| Laravel + Octane (FrankenPHP) | 4 | 230 / 338 | no / yes | 1093.1 / 18.7 | 2085.4 / 23.4 | 2186.2 / 27.3 | 154.5 / 180.3 | 4 / 8 |
| Laravel + Octane (FrankenPHP) | 8 | 230 / 338 | yes / yes | 23.8 / 18.9 | 35.1 / 23.5 | 51.4 / 26.9 | 182.7 / 222.8 | 8 / 16 |
| Laravel + Octane (FrankenPHP) | 16 | 230 / 338 | yes / yes | 50.6 / 19.8 | 99.7 / 25.2 | 116.7 / 29.1 | 231.0 / 304.4 | 16 / 32 |

![](charts/heavy-laravel-eloquent-full-orm-load.svg)

⚠ A trial had failed requests or errors.
