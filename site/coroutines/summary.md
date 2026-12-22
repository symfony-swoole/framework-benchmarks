Latest complete run: [GitHub Actions #50930466524](https://github.com/symfony-swoole/framework-benchmarks/actions/runs/50930466524).

What coroutines change, measured on applications that run with blocking workers and with coroutines. A blocking worker serves one request at a time and is idle while it waits for the database; a coroutine worker serves many, so one worker for each CPU is all it needs. Each experiment runs twice: with the benchmark's standard workload, and with every request also reading half a megabyte from MySQL. Paired values are **1 vCPU / 2 vCPU**; peak RAM is the application container's.

### Standard workload

Three small SELECTs a request and an UPDATE in one request of ten: a request holds a few kilobytes, so memory is mostly what a worker itself takes.

#### Workers: Symfony, ORM projections

With the database on the same host a query costs almost no waiting, so blocking workers keep a CPU busy with few of them: this is the case coroutines gain least in.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | coroutines | 1 | 2067.2 / 3345.2 | 18.98 / 7.75 | 24.38 / 25.51 | 100 / 199 | 0.484 / 0.596 | 75.3 / 86.6 |
| Symfony + swoole-bundle (coroutines) | coroutines | 2 | 2158.7 / 3375.5 | 11.87 / 11.84 | 41.97 / 17.82 | 100 / 200 | 0.463 / 0.592 | 86.9 / 95.2 |
| Symfony + swoole-bundle (no coroutines) | blocking | 1 | 1611.5 / 2565.6 | 24.68 / 15.66 | 31.06 / 30.09 | 77 / 149 | 0.476 / 0.584 | 59.0 / 62.1 |
| Symfony + swoole-bundle (no coroutines) | blocking | 2 | 2043.9 / 3273.3 | 16.63 / 10.42 | 39.34 / 33.46 | 94 / 188 | 0.458 / 0.584 | 62.5 / 69.0 |
| Symfony + swoole-bundle (no coroutines) | blocking | 4 | 2121.2 / 3363.1 | 14.85 / 10.52 | 49.78 / 33.65 | 100 / 199 | 0.471 / 0.592 | 68.9 / 81.0 |
| Symfony + swoole-bundle (no coroutines) | blocking | 8 | 2055.0 / 3312.8 | 17.93 / 9.79 | 44.56 / 40.72 | 100 / 199 | 0.487 / 0.602 | 80.6 / 103.0 |
| Symfony + Swoole | blocking | 1 | 1704.7 / 2690.3 | 23.34 / 14.84 | 28.89 / 30.58 | 75 / 148 | 0.442 / 0.550 | 46.0 / 49.6 |
| Symfony + Swoole | blocking | 2 | 2163.0 / 3461.6 | 18.39 / 9.42 | 36.43 / 34.90 | 93 / 188 | 0.431 / 0.552 | 48.9 / 56.0 |
| Symfony + Swoole | blocking | 4 | 2232.6 / 3521.9 | 11.59 / 9.89 | 56.46 / 32.71 | 100 / 199 | 0.447 / 0.565 | 55.5 / 69.2 |
| Symfony + Swoole | blocking | 8 | 2150.2 / 3373.6 | 16.47 / 9.77 | 46.80 / 35.92 | 100 / 199 | 0.465 / 0.591 | 69.0 / 94.7 |
| Symfony + FrankenPHP | blocking | 1 | 1351.8 / 2272.2 | 29.21 / 17.38 | 35.18 / 21.35 | 91 / 170 | 0.672 / 0.768 | 56.1 / 67.7 |
| Symfony + FrankenPHP | blocking | 2 | 1655.5 / 2668.9 | 23.98 / 14.87 | 28.70 / 18.47 | 97 / 194 | 0.585 / 0.737 | 72.0 / 85.2 |
| Symfony + FrankenPHP | blocking | 4 | 1981.9 / 2735.4 | 20.18 / 14.55 | 28.82 / 23.34 | 100 / 198 | 0.503 / 0.728 | 101.2 / 125.8 |
| Symfony + FrankenPHP | blocking | 8 | 1393.0 / 2714.6 | 28.97 / 14.71 | 42.77 / 25.59 | 78 / 198 | 0.562 / 0.731 | 74.9 / 128.0 |

![](charts/light-symfony-orm-projections-workers-0us.svg)

#### Workers: Symfony, Doctrine entities (full ORM)

With the database on the same host a query costs almost no waiting, so blocking workers keep a CPU busy with few of them: this is the case coroutines gain least in.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines, entities) | coroutines | 1 | 1236.4 / 1902.7 | 31.62 / 8.89 | 40.53 / 45.07 | 100 / 200 | 0.809 / 1.050 | 78.1 / 90.4 |
| Symfony + swoole-bundle (coroutines, entities) | coroutines | 2 | 1248.8 / 1877.1 | 24.12 / 22.76 | 43.22 / 33.42 | 100 / 200 | 0.801 / 1.065 | 91.9 / 97.8 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 1 | 1061.8 / 1657.3 | 37.39 / 24.25 | 44.85 / 46.06 | 84 / 167 | 0.793 / 1.012 | 59.5 / 63.1 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 2 | 1240.3 / 1907.5 | 24.42 / 15.41 | 65.57 / 56.30 | 97 / 196 | 0.782 / 1.032 | 63.1 / 69.6 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 4 | 1260.5 / 1925.7 | 27.83 / 18.44 | 86.37 / 57.07 | 100 / 200 | 0.793 / 1.036 | 69.4 / 81.9 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 8 | 1237.8 / 1905.1 | 29.11 / 17.48 | 85.09 / 65.33 | 100 / 200 | 0.808 / 1.048 | 82.5 / 105.6 |
| Symfony + Swoole (objects) | blocking | 1 | 1072.8 / 1647.0 | 37.07 / 23.64 | 43.73 / 47.02 | 84 / 168 | 0.783 / 1.023 | 46.2 / 50.0 |
| Symfony + Swoole (objects) | blocking | 2 | 1255.0 / 1935.2 | 31.05 / 15.02 | 65.23 / 68.13 | 97 / 196 | 0.773 / 1.019 | 49.3 / 56.6 |
| Symfony + Swoole (objects) | blocking | 4 | 1277.2 / 1948.9 | 21.99 / 16.86 | 107.81 / 70.11 | 100 / 200 | 0.782 / 1.024 | 56.3 / 69.4 |
| Symfony + Swoole (objects) | blocking | 8 | 1244.2 / 1938.4 | 25.85 / 16.92 | 109.28 / 63.31 | 100 / 200 | 0.804 / 1.031 | 69.3 / 94.8 |
| Symfony + FrankenPHP (objects) | blocking | 1 | 910.8 / 1449.0 | 43.47 / 27.38 | 50.42 / 31.99 | 93 / 181 | 1.022 / 1.260 | 55.3 / 65.2 |
| Symfony + FrankenPHP (objects) | blocking | 2 | 1060.0 / 1602.7 | 37.52 / 24.86 | 43.18 / 29.19 | 98 / 198 | 0.926 / 1.237 | 70.2 / 91.0 |
| Symfony + FrankenPHP (objects) | blocking | 4 | 1140.9 / 1620.1 | 34.99 / 24.65 | 44.94 / 33.74 | 100 / 200 | 0.876 / 1.232 | 88.7 / 109.5 |
| Symfony + FrankenPHP (objects) | blocking | 8 | 954.9 / 1608.5 | 42.06 / 24.68 | 59.50 / 39.60 | 88 / 199 | 0.922 / 1.239 | 116.5 / 122.6 |

![](charts/light-symfony-doctrine-entities-full-orm-workers-0us.svg)

#### Workers: Laravel, Eloquent (full ORM)

With the database on the same host a query costs almost no waiting, so blocking workers keep a CPU busy with few of them: this is the case coroutines gain least in.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | coroutines | 1 | 410.7 / 606.9 | 96.93 / 65.70 | 101.66 / 78.94 | 100 / 200 | 2.437 / 3.296 | 126.1 / 139.1 |
| Laravel + Nitromethane (coroutines) | coroutines | 2 | 405.7 / 600.4 | 97.89 / 66.40 | 114.66 / 93.73 | 100 / 200 | 2.467 / 3.331 | 133.4 / 148.4 |
| Laravel + Octane (Swoole) | blocking | 1 | 286.9 / 383.3 | 139.07 / 103.58 | 145.60 / 205.25 | 92 / 188 | 3.217 / 4.935 | 112.3 / 135.4 |
| Laravel + Octane (Swoole) | blocking | 2 | 300.0 / 386.4 | 133.31 / 80.10 | 198.34 / 297.09 | 98 / 199 | 3.286 / 5.155 | 135.1 / 181.0 |
| Laravel + Octane (Swoole) | blocking | 4 | 298.9 / 384.7 | 123.30 / 93.60 | 348.29 / 277.12 | 100 / 200 | 3.345 / 5.195 | 180.6 / 272.2 |
| Laravel + Octane (Swoole) | blocking | 8 | 284.6 / 375.8 | 119.84 / 93.98 | 381.82 / 324.48 | 100 / 200 | 3.514 / 5.323 | 272.1 / 451.4 |
| Laravel + Octane (FrankenPHP) | blocking | 1 | 314.5 / 481.1 | 126.50 / 82.91 | 134.21 / 89.44 | 94 / 189 | 2.996 / 3.919 | 127.3 / 152.6 |
| Laravel + Octane (FrankenPHP) | blocking | 2 | 337.3 / 493.0 | 118.11 / 80.99 | 126.05 / 89.95 | 98 / 198 | 2.922 / 4.036 | 139.6 / 165.1 |
| Laravel + Octane (FrankenPHP) | blocking | 4 | 342.5 / 493.7 | 116.45 / 80.61 | 132.54 / 99.62 | 100 / 200 | 2.916 / 4.047 | 152.7 / 189.4 |
| Laravel + Octane (FrankenPHP) | blocking | 8 | 338.8 / 490.7 | 117.41 / 80.42 | 146.75 / 134.85 | 100 / 181 | 2.953 / 3.685 | 177.0 / 206.4 |

![](charts/light-laravel-eloquent-full-orm-workers-0us.svg)

#### Workers: Symfony, ORM projections, 250 µs database round trip

With as many workers as the coroutine runner has (1 per CPU), the difference in throughput is what coroutines do; further down the rows, blocking workers are added until the CPUs are busy, and the difference moves to memory and to the p99.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | coroutines | 1 | 2209.1 / 3350.2 | 17.64 / 13.76 | 22.87 / 20.31 | 100 / 197 | 0.453 / 0.588 | 74.5 / 86.7 |
| Symfony + swoole-bundle (coroutines) | coroutines | 2 | 2062.7 / 3263.6 | 19.29 / 11.19 | 38.35 / 27.62 | 100 / 197 | 0.485 / 0.604 | 85.3 / 95.5 |
| Symfony + swoole-bundle (no coroutines) | blocking | 1 | 663.4 / 1262.9 | 59.98 / 31.72 | 69.54 / 61.97 | 33 / 69 | 0.496 / 0.543 | 58.8 / 62.2 |
| Symfony + swoole-bundle (no coroutines) | blocking | 2 | 1190.8 / 2206.3 | 33.36 / 18.07 | 66.27 / 43.76 | 58 / 129 | 0.485 / 0.583 | 62.7 / 69.5 |
| Symfony + swoole-bundle (no coroutines) | blocking | 4 | 1812.8 / 3090.4 | 20.63 / 11.35 | 61.20 / 40.50 | 87 / 185 | 0.479 / 0.598 | 68.6 / 81.5 |
| Symfony + swoole-bundle (no coroutines) | blocking | 8 | 2045.4 / 3323.5 | 17.61 / 10.08 | 55.82 / 37.36 | 99 / 197 | 0.486 / 0.592 | 80.3 / 105.4 |
| Symfony + Swoole | blocking | 1 | 674.5 / 1291.7 | 58.93 / 30.94 | 67.87 / 60.85 | 32 / 66 | 0.468 / 0.509 | 45.9 / 49.5 |
| Symfony + Swoole | blocking | 2 | 1227.9 / 2278.5 | 32.52 / 15.03 | 63.12 / 52.82 | 56 / 125 | 0.456 / 0.550 | 49.1 / 56.9 |
| Symfony + Swoole | blocking | 4 | 1886.9 / 3262.8 | 20.52 / 10.62 | 67.30 / 38.67 | 86 / 184 | 0.456 / 0.567 | 55.9 / 69.3 |
| Symfony + Swoole | blocking | 8 | 2166.8 / 3422.5 | 16.50 / 9.99 | 51.22 / 33.23 | 99 / 198 | 0.459 / 0.578 | 69.1 / 94.7 |
| Symfony + FrankenPHP | blocking | 1 | 660.0 / 1222.3 | 60.02 / 32.46 | 72.29 / 39.50 | 44 / 91 | 0.663 / 0.748 | 54.0 / 96.7 |
| Symfony + FrankenPHP | blocking | 2 | 1194.5 / 2088.2 | 33.17 / 18.95 | 40.27 / 23.19 | 74 / 161 | 0.617 / 0.773 | 59.6 / 71.6 |
| Symfony + FrankenPHP | blocking | 4 | 1698.2 / 2608.9 | 23.37 / 15.20 | 29.21 / 20.14 | 96 / 196 | 0.566 / 0.753 | 78.8 / 100.7 |
| Symfony + FrankenPHP | blocking | 8 | 1160.7 / 2727.0 | 34.19 / 14.36 | 73.18 / 26.46 | 83 / 197 | 0.580 / 0.722 | 121.6 / 123.0 |

![](charts/light-symfony-orm-projections-workers-250us.svg)

#### Workers: Symfony, Doctrine entities (full ORM), 250 µs database round trip

With as many workers as the coroutine runner has (1 per CPU), the difference in throughput is what coroutines do; further down the rows, blocking workers are added until the CPUs are busy, and the difference moves to memory and to the p99.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines, entities) | coroutines | 1 | 1282.0 / 1931.0 | 30.46 / 23.32 | 39.22 / 33.42 | 100 / 200 | 0.781 / 1.035 | 78.6 / 86.9 |
| Symfony + swoole-bundle (coroutines, entities) | coroutines | 2 | 1257.8 / 1878.5 | 30.46 / 17.19 | 58.77 / 50.19 | 100 / 200 | 0.795 / 1.063 | 94.4 / 100.2 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 1 | 551.9 / 1017.7 | 72.10 / 39.22 | 80.86 / 78.82 | 44 / 94 | 0.794 / 0.925 | 59.5 / 63.2 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 2 | 917.1 / 1614.2 | 43.70 / 19.08 | 85.86 / 80.93 | 74 / 161 | 0.800 / 0.997 | 63.0 / 69.2 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 4 | 1213.3 / 1911.5 | 23.14 / 18.84 | 113.06 / 58.80 | 96 / 197 | 0.794 / 1.031 | 69.4 / 81.5 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 8 | 1245.6 / 1929.3 | 29.24 / 17.32 | 88.80 / 64.75 | 100 / 199 | 0.803 / 1.031 | 81.3 / 104.8 |
| Symfony + Swoole (objects) | blocking | 1 | 550.9 / 1017.4 | 72.22 / 39.18 | 83.49 / 76.96 | 44 / 94 | 0.794 / 0.923 | 46.3 / 50.0 |
| Symfony + Swoole (objects) | blocking | 2 | 932.0 / 1626.1 | 43.06 / 19.85 | 84.64 / 73.70 | 73 / 161 | 0.780 / 0.985 | 49.5 / 57.0 |
| Symfony + Swoole (objects) | blocking | 4 | 1245.7 / 1929.8 | 31.14 / 17.61 | 99.62 / 64.82 | 96 / 197 | 0.771 / 1.022 | 56.3 / 69.8 |
| Symfony + Swoole (objects) | blocking | 8 | 1273.5 / 1892.7 | 27.19 / 17.70 | 115.04 / 62.00 | 100 / 200 | 0.785 / 1.054 | 69.0 / 94.2 |
| Symfony + FrankenPHP (objects) | blocking | 1 | 541.3 / 963.8 | 73.31 / 41.20 | 83.17 / 48.18 | 54 / 114 | 0.996 / 1.187 | 55.9 / 67.1 |
| Symfony + FrankenPHP (objects) | blocking | 2 | 891.8 / 1451.4 | 44.59 / 27.38 | 51.28 / 31.86 | 86 / 181 | 0.962 / 1.252 | 60.2 / 72.5 |
| Symfony + FrankenPHP (objects) | blocking | 4 | 1102.9 / 1184.4 | 36.11 / 28.09 | 43.89 / 52.56 | 98 / 198 | 0.892 / 1.227 | 80.5 / 103.3 |
| Symfony + FrankenPHP (objects) | blocking | 8 | 542.1 / 907.4 | 77.66 / 43.82 | 103.26 / 73.12 | 50 / 106 | 0.920 / 1.171 | 103.8 / 119.3 |

![](charts/light-symfony-doctrine-entities-full-orm-workers-250us.svg)

#### Workers: Laravel, Eloquent (full ORM), 250 µs database round trip

With as many workers as the coroutine runner has (1 per CPU), the difference in throughput is what coroutines do; further down the rows, blocking workers are added until the CPUs are busy, and the difference moves to memory and to the p99.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | coroutines | 1 | 417.8 / 602.9 | 95.26 / 65.82 | 102.24 / 78.50 | 100 / 200 | 2.396 / 3.319 | 126.7 / 139.3 |
| Laravel + Nitromethane (coroutines) | coroutines | 2 | 411.3 / 589.0 | 96.54 / 70.69 | 118.82 / 109.54 | 100 / 200 | 2.434 / 3.397 | 134.1 / 148.4 |
| Laravel + Octane (Swoole) | blocking | 1 | 190.8 / 307.2 | 208.70 / 130.46 | 219.97 / 252.48 | 61 / 138 | 3.212 / 4.498 | 112.3 / 135.2 |
| Laravel + Octane (Swoole) | blocking | 2 | 258.6 / 353.5 | 151.62 / 99.74 | 314.50 / 348.54 | 86 / 187 | 3.303 / 5.284 | 135.0 / 180.9 |
| Laravel + Octane (Swoole) | blocking | 4 | 286.2 / 338.6 | 144.19 / 101.60 | 294.53 / 313.98 | 98 / 200 | 3.420 / 5.892 | 180.6 / 272.1 |
| Laravel + Octane (Swoole) | blocking | 8 | 264.7 / 314.1 | 121.57 / 109.41 | 465.02 / 364.93 | 100 / 200 | 3.778 / 6.371 | 272.0 / 451.5 |
| Laravel + Octane (FrankenPHP) | blocking | 1 | 208.7 / 363.7 | 190.78 / 109.54 | 200.90 / 120.42 | 62 / 134 | 2.990 / 3.690 | 127.2 / 148.4 |
| Laravel + Octane (FrankenPHP) | blocking | 2 | 292.0 / 461.0 | 136.51 / 86.56 | 147.01 / 93.79 | 84 / 183 | 2.884 / 3.977 | 139.0 / 154.0 |
| Laravel + Octane (FrankenPHP) | blocking | 4 | 335.8 / 475.2 | 118.94 / 83.81 | 131.26 / 102.62 | 96 / 199 | 2.870 / 4.184 | 147.3 / 179.2 |
| Laravel + Octane (FrankenPHP) | blocking | 8 | 343.7 / 357.8 | 116.00 / 110.30 | 144.83 / 183.36 | 100 / 133 | 2.903 / 3.626 | 175.2 / 211.2 |

![](charts/light-laravel-eloquent-full-orm-workers-250us.svg)

#### Database latency: Symfony, ORM projections

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | 1929 / 3288 | 1485 / 2253 | 2335 / 3834 | 1502 / 2122 | 1885 / 2198 |
| Symfony + swoole-bundle (no coroutines) | 1 | 1472 / 2400 | 520 / 970 | 264 / 517 | 135 / 268 | 60 / 118 |
| Symfony + swoole-bundle (no coroutines) | 8 | 1870 / 3216 | 1501 / 2265 | 1742 / 3060 | 984 / 1844 | 478 / 942 |
| Symfony + Swoole | 1 | 1498 / 2528 | 532 / 986 | 261 / 514 | 136 / 269 | 59 / 118 |
| Symfony + Swoole | 8 | 1986 / 3352 | 1517 / 2303 | 1823 / 3105 | 996 / 1857 | 478 / 952 |
| Symfony + FrankenPHP | 1 | 1248 / 2082 | 538 / 939 | 259 / 515 | 136 / 270 | 59 / 118 |
| Symfony + FrankenPHP | 8 | 1202 / 2454 | 1249 / 1702 | 1670 / 2608 | 999 / 1693 | 480 / 951 |

![](charts/light-symfony-orm-projections-latency.svg)

#### Database latency: Symfony, Doctrine entities (full ORM)

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines, entities) | 1 | 1138 / 1879 | 890 / 1265 | 1284 / 1980 | 892 / 1337 | 981 / 1450 |
| Symfony + swoole-bundle (no coroutines, entities) | 1 | 989 / 1564 | 426 / 757 | 241 / 474 | 128 / 254 | 57 / 116 |
| Symfony + swoole-bundle (no coroutines, entities) | 8 | 1146 / 1759 | 914 / 1275 | 1160 / 1933 | 773 / 1264 | 450 / 902 |
| Symfony + Swoole (objects) | 1 | 1004 / 1570 | 428 / 757 | 240 / 473 | 128 / 254 | 58 / 117 |
| Symfony + Swoole (objects) | 8 | 1180 / 1879 | 890 / 1257 | 1118 / 1954 | 771 / 1258 | 458 / 899 |
| Symfony + FrankenPHP (objects) | 1 | 864 / 1353 | 430 / 720 | 239 / 482 | 128 / 254 | 58 / 116 |
| Symfony + FrankenPHP (objects) | 8 | 871 / 1517 | 464 / 671 | 1095 / 1635 | 759 / 1045 | 462 / 888 |

![](charts/light-symfony-doctrine-entities-full-orm-latency.svg)

#### Database latency: Laravel, Eloquent (full ORM)

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 403 / 581 | 263 / 332 | 422 / 646 | 287 / 390 | 339 / 455 |
| Laravel + Octane (Swoole) | 1 | 278 / 372 | 132 / 207 | 103 / 190 | 56 / 108 | 28 / 54 |
| Laravel + Octane (Swoole) | 8 | 277 / 339 | 176 / 229 | 284 / 383 | 184 / 262 | 165 / 289 |
| Laravel + Octane (FrankenPHP) | 1 | 310 / 454 | 156 / 228 | 110 / 200 | 58 / 112 | 28 / 56 |
| Laravel + Octane (FrankenPHP) | 8 | 323 / 465 | 232 / 263 | 368 / 512 | 233 / 319 | 186 / 340 |

![](charts/light-laravel-eloquent-full-orm-latency.svg)

#### Same load: Symfony, ORM projections, 1 ms database round trip

Every runner gets the same arrival rate, 70% of what the coroutine runner served: which worker counts sustain it, how long requests take, and what it costs.

| Runner | Workers per CPU | Requests/s asked | Sustained | p50 (ms) | p95 (ms) | p99 (ms) | Peak RAM (MiB) | DB connections |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | 1189 / 1990 | yes / yes | 4.4 / 5.0 | 5.8 / 6.9 | 7.0 / 10.9 | 74.1 / 83.5 | 40 / 49 |
| Symfony + swoole-bundle (no coroutines) | 1 | 1189 / 1990 | no / no | 11833.3 / 11276.3 | 22454.3 / 21356.5 | 23404.5 / 22388.7 | 59.0 / 62.0 | 1 / 2 |
| Symfony + swoole-bundle (no coroutines) | 2 | 1189 / 1990 | no / no | 8736.8 / 7727.1 | 16801.8 / 14659.6 | 17866.8 / 15380.5 | 62.3 / 68.9 | 2 / 4 |
| Symfony + swoole-bundle (no coroutines) | 4 | 1189 / 1990 | no / no | 3390.5 / 1177.1 | 6690.8 / 2536.4 | 7313.4 / 2907.1 | 68.8 / 80.7 | 4 / 8 |
| Symfony + swoole-bundle (no coroutines) | 8 | 1189 / 1990 | yes / yes | 4.5 / 4.6 | 6.5 / 7.0 | 8.4 / 9.3 | 81.4 / 104.0 | 8 / 16 |
| Symfony + swoole-bundle (no coroutines) | 16 | 1189 / 1990 | yes / yes | 5.0 / 5.4 | 6.8 / 7.9 | 8.6 / 10.3 | 107.2 / 146.7 | 16 / 32 |
| Symfony + Swoole | 1 | 1189 / 1990 | no / no | 11784.2 / 11202.6 | 22421.5 / 21323.8 | 23371.8 / 22257.7 | 45.9 / 49.7 | 1 / 2 |
| Symfony + Swoole | 2 | 1189 / 1990 | no / no | 8777.7 / 7649.3 | 16609.3 / 14569.5 | 17686.5 / 15257.6 | 49.0 / 57.1 | 2 / 4 |
| Symfony + Swoole | 4 | 1189 / 1990 | no / no | 3126.3 / 873.7 | 6260.7 / 2280.4 | 6912.0 / 2534.4 | 55.5 / 69.0 | 4 / 8 |
| Symfony + Swoole | 8 | 1189 / 1990 | yes / yes | 4.4 / 4.5 | 5.8 / 7.0 | 7.3 / 8.8 | 68.4 / 93.4 | 8 / 16 |
| Symfony + Swoole | 16 | 1189 / 1990 | yes / yes | 4.7 / 5.5 | 6.5 / 7.8 | 7.9 / 10.8 | 93.8 / 145.4 | 16 / 32 |
| Symfony + FrankenPHP | 1 | 1189 / 1990 | no / no | 11841.5 / 11276.3 | 22470.7 / 21389.3 | 23420.9 / 22290.4 | 53.8 / 66.8 | 1 / 2 |
| Symfony + FrankenPHP | 2 | 1189 / 1990 | no / no | 8687.6 / 7772.2 | 16502.8 / 14774.3 | 17195.0 / 15380.5 | 58.6 / 67.9 | 2 / 4 |
| Symfony + FrankenPHP | 4 | 1189 / 1990 | no / no | 3175.4 / 1809.9 | 6031.4 / 3396.6 | 6293.5 / 3542.0 | 70.1 / 84.8 | 4 / 8 |
| Symfony + FrankenPHP | 8 | 1189 / 1990 | no / no | 6.3 / 8.6 | 2204.7 / 19.3 | 2356.2 / 27.2 | 92.3 / 113.6 | 8 / 16 |
| Symfony + FrankenPHP | 16 | 1189 / 1990 | no / no | 11980.8 / 8.6 | 22749.2 / 25.7 | 23699.5 / 44.9 | 89.6 / 129.2 | 16 / 32 |

![](charts/light-symfony-orm-projections-load.svg)

#### Same load: Symfony, Doctrine entities (full ORM), 1 ms database round trip

Every runner gets the same arrival rate, 70% of what the coroutine runner served: which worker counts sustain it, how long requests take, and what it costs.

| Runner | Workers per CPU | Requests/s asked | Sustained | p50 (ms) | p95 (ms) | p99 (ms) | Peak RAM (MiB) | DB connections |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines, entities) | 1 | 741 / 1170 | yes / yes | 5.5 / 6.0 | 6.8 / 8.7 | 8.5 / 10.8 | 77.6 / 88.4 | 41 / 44 |
| Symfony + swoole-bundle (no coroutines, entities) | 1 | 741 / 1170 | no / no | 10309.6 / 9195.5 | 19587.1 / 17489.9 | 20406.3 / 18407.4 | 59.6 / 63.1 | 1 / 2 |
| Symfony + swoole-bundle (no coroutines, entities) | 2 | 741 / 1170 | no / no | 5933.1 / 3939.3 | 11702.3 / 7632.9 | 12595.2 / 8198.1 | 63.1 / 69.8 | 2 / 4 |
| Symfony + swoole-bundle (no coroutines, entities) | 4 | 741 / 1170 | yes / yes | 5.7 / 5.3 | 9.6 / 7.6 | 12.7 / 9.3 | 69.7 / 82.6 | 4 / 8 |
| Symfony + swoole-bundle (no coroutines, entities) | 8 | 741 / 1170 | yes / yes | 5.5 / 5.4 | 7.0 / 6.7 | 9.0 / 8.2 | 82.0 / 105.8 | 8 / 16 |
| Symfony + swoole-bundle (no coroutines, entities) | 16 | 741 / 1170 | yes / yes | 5.5 / 5.9 | 7.0 / 8.6 | 9.5 / 10.3 | 105.6 / 153.3 | 16 / 32 |
| Symfony + Swoole (objects) | 1 | 741 / 1170 | no / no | 10293.2 / 9170.9 | 19570.7 / 17457.2 | 20406.3 / 18276.4 | 46.2 / 50.1 | 1 / 2 |
| Symfony + Swoole (objects) | 2 | 741 / 1170 | no / no | 5896.2 / 3937.3 | 11456.5 / 7596.0 | 12283.9 / 8280.1 | 49.4 / 56.4 | 2 / 4 |
| Symfony + Swoole (objects) | 4 | 741 / 1170 | yes / yes | 5.7 / 5.2 | 9.4 / 6.8 | 14.3 / 9.2 | 55.9 / 69.4 | 4 / 8 |
| Symfony + Swoole (objects) | 8 | 741 / 1170 | yes / yes | 5.5 / 5.3 | 6.8 / 6.6 | 7.5 / 7.6 | 68.8 / 95.5 | 8 / 16 |
| Symfony + Swoole (objects) | 16 | 741 / 1170 | yes / yes | 5.5 / 5.4 | 6.8 / 6.9 | 7.8 / 8.2 | 94.0 / 143.6 | 16 / 32 |
| Symfony + FrankenPHP (objects) | 1 | 741 / 1170 | no / no | 10268.7 / 9375.7 | 19505.2 / 17817.6 | 20340.7 / 18571.3 | 54.5 / 73.3 | 1 / 2 |
| Symfony + FrankenPHP (objects) | 2 | 741 / 1170 | no / no | 5580.8 / 4339.7 | 10604.5 / 8243.2 | 11055.1 / 8581.1 | 58.4 / 71.2 | 2 / 4 |
| Symfony + FrankenPHP (objects) | 4 | 741 / 1170 | yes / yes | 6.5 / 6.2 | 9.7 / 8.7 | 15.5 / 13.3 | 67.7 / 86.2 | 4 / 8 |
| Symfony + FrankenPHP (objects) | 8 | 741 / 1170 | no / no | 6.6 / 6.3 | 1750.5 / 9.7 | 3765.2 / 30.4 | 96.0 / 110.6 | 8 / 16 |
| Symfony + FrankenPHP (objects) | 16 | 741 / 1170 | no / no | 10588.2 / 10.2 | 18997.2 / 8507.4 | 19914.8 / 10178.6 | 92.6 / 122.4 | 16 / 32 |

![](charts/light-symfony-doctrine-entities-full-orm-load.svg)

#### Same load: Laravel, Eloquent (full ORM), 1 ms database round trip

Every runner gets the same arrival rate, 70% of what the coroutine runner served: which worker counts sustain it, how long requests take, and what it costs.

| Runner | Workers per CPU | Requests/s asked | Sustained | p50 (ms) | p95 (ms) | p99 (ms) | Peak RAM (MiB) | DB connections |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 255 / 362 | yes / yes | 13.9 / 14.1 | 16.8 / 17.6 | 22.5 / 19.4 | 129.2 / 138.5 | 29 / 40 |
| Laravel + Octane (Swoole) | 1 | 255 / 362 | no / no | 9343.0 / 7772.2 | 17768.4 / 14659.6 | 18522.1 / 15429.6 | 112.3 / 135.3 | 1 / 2 |
| Laravel + Octane (Swoole) | 2 | 255 / 362 | no / no | 5388.3 / 3525.6 | 10547.2 / 6858.8 | 11546.6 / 7702.5 | 135.1 / 181.0 | 2 / 4 |
| Laravel + Octane (Swoole) | 4 | 255 / 362 | no / no | 1168.9 / 1959.4 | 2741.2 / 4384.8 | 3630.1 / 5171.2 | 180.8 / 271.6 | 4 / 8 |
| Laravel + Octane (Swoole) | 8 | 255 / 362 | no / no | 63.4 / 2210.8 | 293.8 / 4696.1 | 449.2 / 5302.3 | 272.0 / 451.2 | 8 / 16 |
| Laravel + Octane (Swoole) | 16 | 255 / 362 | no / no | 1228.3 / 3015.7 | 2800.6 / 6178.8 | 3286.0 / 6842.4 | 454.3 / 813.6 | 16 / 32 |
| Laravel + Octane (FrankenPHP) | 1 | 255 / 362 | no / no | 9056.3 / 7149.6 | 17178.6 / 13570.0 | 17915.9 / 14151.7 | 125.8 / 145.5 | 1 / 2 |
| Laravel + Octane (FrankenPHP) | 2 | 255 / 362 | no / no | 4761.6 / 1703.4 | 9007.1 / 3212.3 | 9383.9 / 3345.4 | 132.8 / 153.7 | 2 / 4 |
| Laravel + Octane (FrankenPHP) | 4 | 255 / 362 | yes / no | 51.9 / 17.9 | 157.4 / 22.8 | 163.6 / 40.0 | 143.6 / 178.2 | 4 / 8 |
| Laravel + Octane (FrankenPHP) | 8 | 255 / 362 | yes / yes | 16.3 / 14.5 | 23.6 / 19.2 | 33.9 / 29.6 | 171.6 / 213.3 | 8 / 16 |
| Laravel + Octane (FrankenPHP) | 16 | 255 / 362 | yes / no | 16.1 / 19.5 | 28.1 / 26.0 | 48.9 / 31.7 | 213.7 / 252.1 | 16 / 32 |

![](charts/light-laravel-eloquent-full-orm-load.svg)

### Half a megabyte a request

The same requests, each also reading 0.5 MB from MySQL (64 rows of 8 KiB) and answering with its size and checksum: every request in flight holds that data, in a blocking worker and in a coroutine alike.

#### Workers: Symfony, ORM projections

With the database on the same host a query costs almost no waiting, so blocking workers keep a CPU busy with few of them: this is the case coroutines gain least in.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | coroutines | 1 | 1093.2 / 1576.0 | 35.41 / 30.04 | 47.02 / 49.81 | 100 / 189 | 0.915 / 1.193 | 87.7 / 105.9 |
| Symfony + swoole-bundle (coroutines) | coroutines | 2 | 1105.1 / 1536.1 | 36.08 / 25.00 | 47.22 / 54.38 | 100 / 196 | 0.906 / 1.238 | 108.7 / 119.3 |
| Symfony + swoole-bundle (no coroutines) | blocking | 1 | 669.6 / 987.6 | 58.83 / 42.54 | 75.81 / 73.12 | 73 / 140 | 1.097 / 1.411 | 59.6 / 64.1 |
| Symfony + swoole-bundle (no coroutines) | blocking | 2 | 873.4 / 1274.1 | 46.96 / 24.17 | 66.02 / 91.10 | 92 / 166 | 1.057 / 1.296 | 64.4 / 74.0 |
| Symfony + swoole-bundle (no coroutines) | blocking | 4 | 1058.3 / 1466.8 | 33.84 / 24.34 | 92.13 / 72.80 | 99 / 184 | 0.930 / 1.231 | 73.9 / 92.6 |
| Symfony + swoole-bundle (no coroutines) | blocking | 8 | 1084.5 / 1491.9 | 32.52 / 22.70 | 101.47 / 80.93 | 100 / 189 | 0.921 / 1.260 | 92.4 / 128.6 |
| Symfony + Swoole | blocking | 1 | 668.9 / 1006.6 | 58.67 / 39.09 | 76.45 / 74.34 | 73 / 138 | 1.088 / 1.369 | 46.6 / 52.4 |
| Symfony + Swoole | blocking | 2 | 884.3 / 1285.2 | 45.84 / 28.02 | 63.09 / 80.93 | 92 / 164 | 1.040 / 1.273 | 51.0 / 60.6 |
| Symfony + Swoole | blocking | 4 | 1068.0 / 1465.9 | 28.10 / 22.90 | 102.05 / 83.94 | 99 / 184 | 0.922 / 1.233 | 60.1 / 78.2 |
| Symfony + Swoole | blocking | 8 | 1099.2 / 1513.5 | 31.99 / 22.58 | 96.54 / 76.77 | 100 / 192 | 0.909 / 1.261 | 78.0 / 112.6 |
| Symfony + FrankenPHP | blocking | 1 | 664.9 / 937.2 | 58.90 / 41.90 | 76.51 / 56.85 | 84 / 157 | 1.268 / 1.663 | 57.1 / 66.1 |
| Symfony + FrankenPHP | blocking | 2 | 841.2 / 1192.9 | 47.02 / 32.85 | 61.10 / 46.70 | 96 / 185 | 1.136 / 1.536 | 65.4 / 80.5 |
| Symfony + FrankenPHP | blocking | 4 | 1006.3 / 1285.2 | 39.44 / 30.71 | 55.82 / 42.03 | 93 / 193 | 0.990 / 1.496 | 97.7 / 111.9 |
| Symfony + FrankenPHP | blocking | 8 | 624.5 / 1037.8 | 64.05 / 38.22 | 90.78 / 61.33 | 74 / 196 | 1.191 / 1.597 | 84.8 / 140.5 |

![](charts/heavy-symfony-orm-projections-workers-0us.svg)

#### Workers: Symfony, Doctrine entities (full ORM)

With the database on the same host a query costs almost no waiting, so blocking workers keep a CPU busy with few of them: this is the case coroutines gain least in.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines, entities) | coroutines | 1 | 652.5 / 792.2 | 59.41 / 48.98 | 76.45 / 74.40 | 100 / 180 | 1.533 / 2.321 | 95.3 / 121.0 |
| Symfony + swoole-bundle (coroutines, entities) | coroutines | 2 | 654.2 / 887.9 | 59.09 / 32.91 | 92.13 / 133.57 | 100 / 200 | 1.530 / 2.249 | 121.4 / 134.1 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 1 | 482.8 / 686.0 | 81.63 / 55.82 | 98.59 / 114.02 | 81 / 161 | 1.674 / 2.348 | 61.2 / 66.7 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 2 | 593.0 / 862.0 | 68.45 / 32.85 | 96.99 / 144.70 | 95 / 192 | 1.600 / 2.211 | 66.5 / 76.3 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 4 | 675.1 / 898.1 | 53.55 / 38.83 | 142.91 / 118.69 | 100 / 199 | 1.479 / 2.213 | 76.6 / 95.9 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 8 | 646.6 / 842.0 | 54.70 / 38.83 | 184.38 / 154.56 | 100 / 199 | 1.547 / 2.365 | 96.0 / 133.1 |
| Symfony + Swoole (objects) | blocking | 1 | 487.0 / 668.1 | 80.99 / 60.91 | 96.74 / 108.26 | 81 / 161 | 1.661 / 2.415 | 47.9 / 53.2 |
| Symfony + Swoole (objects) | blocking | 2 | 599.9 / 857.7 | 66.08 / 30.12 | 91.81 / 158.14 | 95 / 192 | 1.585 / 2.224 | 53.1 / 67.1 |
| Symfony + Swoole (objects) | blocking | 4 | 672.5 / 899.1 | 41.68 / 37.84 | 155.46 / 124.83 | 100 / 199 | 1.484 / 2.213 | 65.7 / 85.7 |
| Symfony + Swoole (objects) | blocking | 8 | 635.6 / 841.4 | 51.89 / 38.61 | 152.51 / 154.56 | 100 / 200 | 1.573 / 2.372 | 84.0 / 124.3 |
| Symfony + FrankenPHP (objects) | blocking | 1 | 453.3 / 615.4 | 87.20 / 64.27 | 105.76 / 78.18 | 88 / 175 | 1.942 / 2.841 | 59.5 / 74.8 |
| Symfony + FrankenPHP (objects) | blocking | 2 | 573.3 / 700.2 | 69.09 / 56.78 | 81.70 / 67.55 | 98 / 197 | 1.702 / 2.807 | 66.9 / 83.7 |
| Symfony + FrankenPHP (objects) | blocking | 4 | 595.1 / 732.3 | 67.62 / 54.38 | 95.33 / 67.49 | 100 / 199 | 1.632 / 2.721 | 96.9 / 113.5 |
| Symfony + FrankenPHP (objects) | blocking | 8 | 450.6 / 607.5 | 88.80 / 65.14 | 121.18 / 106.53 | 84 / 164 | 1.821 / 2.659 | 110.2 / 122.0 |

![](charts/heavy-symfony-doctrine-entities-full-orm-workers-0us.svg)

#### Workers: Laravel, Eloquent (full ORM)

With the database on the same host a query costs almost no waiting, so blocking workers keep a CPU busy with few of them: this is the case coroutines gain least in.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | coroutines | 1 | 234.4 / 288.4 | 168.64 / 137.54 | 184.77 / 161.86 | 100 / 200 | 4.267 / 6.932 | 132.1 / 147.6 |
| Laravel + Nitromethane (coroutines) | coroutines | 2 | 226.0 / 282.0 | 175.68 / 140.48 | 219.71 / 196.54 | 100 / 200 | 4.430 / 7.092 | 142.0 / 162.6 |
| Laravel + Octane (Swoole) | blocking | 1 | 149.9 / 200.3 | 265.60 / 197.06 | 293.50 / 261.44 | 91 / 187 | 6.061 / 9.361 | 113.9 / 139.2 |
| Laravel + Octane (Swoole) | blocking | 2 | 162.8 / 208.4 | 244.67 / 175.04 | 380.29 / 413.82 | 98 / 199 | 5.995 / 9.532 | 138.5 / 188.3 |
| Laravel + Octane (Swoole) | blocking | 4 | 166.0 / 206.5 | 220.10 / 167.87 | 434.05 / 587.01 | 100 / 200 | 6.017 / 9.687 | 187.8 / 287.5 |
| Laravel + Octane (Swoole) | blocking | 8 | 152.9 / 196.6 | 154.30 / 174.27 | 914.18 / 559.87 | 100 / 200 | 6.390 / 10.170 | 286.8 / 485.6 |
| Laravel + Octane (FrankenPHP) | blocking | 1 | 184.7 / 219.7 | 214.72 / 181.95 | 240.19 / 194.62 | 92 / 187 | 4.974 / 8.571 | 128.1 / 144.1 |
| Laravel + Octane (FrankenPHP) | blocking | 2 | 201.6 / 235.1 | 197.44 / 169.66 | 215.62 / 187.84 | 98 / 199 | 4.853 / 8.455 | 138.0 / 161.2 |
| Laravel + Octane (FrankenPHP) | blocking | 4 | 204.3 / 233.5 | 194.88 / 170.82 | 220.86 / 196.16 | 100 / 200 | 4.886 / 8.562 | 152.5 / 185.9 |
| Laravel + Octane (FrankenPHP) | blocking | 8 | 202.0 / 237.7 | 197.70 / 171.20 | 230.85 / 211.26 | 100 / 200 | 4.954 / 8.413 | 178.4 / 226.6 |

![](charts/heavy-laravel-eloquent-full-orm-workers-0us.svg)

#### Workers: Symfony, ORM projections, 250 µs database round trip

With as many workers as the coroutine runner has (1 per CPU), the difference in throughput is what coroutines do; further down the rows, blocking workers are added until the CPUs are busy, and the difference moves to memory and to the p99.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | coroutines | 1 | 1491.3 / 1812.4 | 26.15 / 21.67 | 35.12 / 34.83 | 100 / 158 | 0.670 / 0.873 | 85.5 / 99.5 |
| Symfony + swoole-bundle (coroutines) | coroutines | 2 | 1506.6 / 1772.8 | 29.45 / 22.12 | 45.65 / 36.88 | 100 / 164 | 0.664 / 0.926 | 100.0 / 113.8 |
| Symfony + swoole-bundle (no coroutines) | blocking | 1 | 461.5 / 806.8 | 86.05 / 49.62 | 96.74 / 98.02 | 35 / 67 | 0.750 / 0.823 | 59.7 / 64.3 |
| Symfony + swoole-bundle (no coroutines) | blocking | 2 | 773.3 / 1206.1 | 50.45 / 31.94 | 108.64 / 93.47 | 57 / 104 | 0.741 / 0.862 | 64.5 / 74.1 |
| Symfony + swoole-bundle (no coroutines) | blocking | 4 | 1104.7 / 1503.7 | 34.96 / 23.69 | 99.81 / 75.04 | 80 / 132 | 0.728 / 0.879 | 73.5 / 91.5 |
| Symfony + swoole-bundle (no coroutines) | blocking | 8 | 1313.8 / 1693.7 | 27.03 / 20.60 | 90.53 / 64.11 | 93 / 150 | 0.705 / 0.877 | 90.5 / 124.3 |
| Symfony + Swoole | blocking | 1 | 464.3 / 826.8 | 85.66 / 48.50 | 95.65 / 94.43 | 34 / 65 | 0.736 / 0.786 | 46.4 / 52.8 |
| Symfony + Swoole | blocking | 2 | 791.2 / 1232.3 | 50.61 / 26.55 | 89.12 / 96.16 | 56 / 102 | 0.707 / 0.828 | 51.1 / 60.8 |
| Symfony + Swoole | blocking | 4 | 1119.4 / 1516.3 | 32.49 / 22.55 | 104.35 / 85.79 | 80 / 131 | 0.713 / 0.862 | 60.1 / 77.8 |
| Symfony + Swoole | blocking | 8 | 1342.0 / 1663.3 | 24.36 / 21.16 | 97.44 / 65.95 | 93 / 150 | 0.693 / 0.901 | 77.5 / 112.2 |
| Symfony + FrankenPHP | blocking | 1 | 462.0 / 784.9 | 85.92 / 50.54 | 96.35 / 62.54 | 43 / 85 | 0.925 / 1.083 | 56.4 / 73.4 |
| Symfony + FrankenPHP | blocking | 2 | 779.2 / 1157.3 | 50.96 / 34.22 | 62.19 / 46.00 | 70 / 130 | 0.900 / 1.126 | 61.6 / 72.9 |
| Symfony + FrankenPHP | blocking | 4 | 1065.6 / 1419.9 | 37.20 / 27.83 | 46.93 / 36.98 | 90 / 162 | 0.841 / 1.139 | 73.2 / 91.9 |
| Symfony + FrankenPHP | blocking | 8 | 887.5 / 1574.4 | 44.72 / 25.08 | 58.54 / 35.89 | 98 / 181 | 0.845 / 1.149 | 104.8 / 133.4 |

![](charts/heavy-symfony-orm-projections-workers-250us.svg)

#### Workers: Symfony, Doctrine entities (full ORM), 250 µs database round trip

With as many workers as the coroutine runner has (1 per CPU), the difference in throughput is what coroutines do; further down the rows, blocking workers are added until the CPUs are busy, and the difference moves to memory and to the p99.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines, entities) | coroutines | 1 | 869.7 / 1231.4 | 45.10 / 27.45 | 56.05 / 53.94 | 100 / 197 | 1.151 / 1.600 | 93.4 / 109.7 |
| Symfony + swoole-bundle (coroutines, entities) | coroutines | 2 | 858.7 / 1222.6 | 44.94 / 26.70 | 84.00 / 75.81 | 100 / 197 | 1.166 / 1.609 | 122.1 / 117.3 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 1 | 381.8 / 669.5 | 104.10 / 59.82 | 114.66 / 103.84 | 45 / 91 | 1.188 / 1.351 | 61.3 / 66.9 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 2 | 609.0 / 980.4 | 66.14 / 29.10 | 109.15 / 123.49 | 72 / 143 | 1.183 / 1.462 | 66.3 / 76.4 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 4 | 808.0 / 1210.2 | 49.36 / 28.95 | 144.58 / 96.93 | 94 / 182 | 1.164 / 1.498 | 75.9 / 95.1 |
| Symfony + swoole-bundle (no coroutines, entities) | blocking | 8 | 860.8 / 1292.9 | 41.30 / 26.52 | 125.28 / 90.59 | 100 / 195 | 1.158 / 1.508 | 95.2 / 132.6 |
| Symfony + Swoole (objects) | blocking | 1 | 382.2 / 668.5 | 103.97 / 59.82 | 115.23 / 117.28 | 45 / 91 | 1.187 / 1.356 | 48.0 / 53.4 |
| Symfony + Swoole (objects) | blocking | 2 | 608.5 / 978.7 | 65.82 / 38.61 | 123.42 / 103.84 | 72 / 143 | 1.182 / 1.462 | 53.2 / 65.2 |
| Symfony + Swoole (objects) | blocking | 4 | 808.0 / 1197.2 | 45.39 / 28.07 | 156.99 / 99.94 | 94 / 183 | 1.164 / 1.519 | 65.6 / 83.5 |
| Symfony + Swoole (objects) | blocking | 8 | 866.0 / 1266.9 | 38.26 / 27.34 | 146.37 / 87.84 | 100 / 197 | 1.152 / 1.552 | 83.2 / 123.2 |
| Symfony + FrankenPHP (objects) | blocking | 1 | 368.3 / 632.8 | 107.81 / 62.77 | 119.07 / 74.08 | 54 / 109 | 1.463 / 1.724 | 56.0 / 79.2 |
| Symfony + FrankenPHP (objects) | blocking | 2 | 585.3 / 907.4 | 67.87 / 43.76 | 78.18 / 53.94 | 82 / 164 | 1.407 / 1.805 | 63.6 / 77.6 |
| Symfony + FrankenPHP (objects) | blocking | 4 | 729.5 / 1059.6 | 54.61 / 37.55 | 62.90 / 45.36 | 97 / 193 | 1.329 / 1.814 | 83.1 / 104.8 |
| Symfony + FrankenPHP (objects) | blocking | 8 | 363.4 / 617.0 | 111.97 / 63.98 | 153.92 / 106.78 | 50 / 99 | 1.387 / 1.866 | 108.3 / 126.4 |

![](charts/heavy-symfony-doctrine-entities-full-orm-workers-250us.svg)

#### Workers: Laravel, Eloquent (full ORM), 250 µs database round trip

With as many workers as the coroutine runner has (1 per CPU), the difference in throughput is what coroutines do; further down the rows, blocking workers are added until the CPUs are busy, and the difference moves to memory and to the p99.

| Runner | Workers serve | Workers per CPU | RPS | p50 (ms) | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | coroutines | 1 | 335.6 / 481.8 | 118.43 / 82.53 | 129.25 / 104.74 | 100 / 200 | 2.983 / 4.151 | 134.8 / 148.0 |
| Laravel + Nitromethane (coroutines) | coroutines | 2 | 330.8 / 475.2 | 120.22 / 81.95 | 148.80 / 134.34 | 100 / 200 | 3.027 / 4.205 | 141.8 / 163.0 |
| Laravel + Octane (Swoole) | blocking | 1 | 148.1 / 245.2 | 269.18 / 161.47 | 276.35 / 288.64 | 60 / 132 | 4.065 / 5.360 | 114.0 / 139.2 |
| Laravel + Octane (Swoole) | blocking | 2 | 201.5 / 297.6 | 197.06 / 140.61 | 394.62 / 251.58 | 85 / 179 | 4.189 / 6.003 | 139.2 / 187.7 |
| Laravel + Octane (Swoole) | blocking | 4 | 226.0 / 295.7 | 95.71 / 121.31 | 564.48 / 348.29 | 96 / 198 | 4.227 / 6.697 | 187.7 / 286.1 |
| Laravel + Octane (Swoole) | blocking | 8 | 212.5 / 282.7 | 171.97 / 127.33 | 592.13 / 361.34 | 99 / 200 | 4.633 / 7.073 | 287.0 / 481.6 |
| Laravel + Octane (FrankenPHP) | blocking | 1 | 162.1 / 286.8 | 245.82 / 138.69 | 254.78 / 150.21 | 60 / 129 | 3.702 / 4.486 | 126.6 / 147.3 |
| Laravel + Octane (FrankenPHP) | blocking | 2 | 229.3 / 365.6 | 173.89 / 109.15 | 184.26 / 117.73 | 83 / 176 | 3.610 / 4.815 | 135.2 / 156.9 |
| Laravel + Octane (FrankenPHP) | blocking | 4 | 267.7 / 399.0 | 149.18 / 100.00 | 164.03 / 115.17 | 96 / 196 | 3.577 / 4.914 | 149.8 / 185.5 |
| Laravel + Octane (FrankenPHP) | blocking | 8 | 268.4 / 402.6 | 148.67 / 98.85 | 174.27 / 133.95 | 99 / 199 | 3.704 / 4.946 | 183.0 / 242.3 |

![](charts/heavy-laravel-eloquent-full-orm-workers-250us.svg)

#### Database latency: Symfony, ORM projections

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | 1233 / 1949 | 1437 / 1764 | 1429 / 1777 | 1175 / 1194 | 1107 / 1121 |
| Symfony + swoole-bundle (no coroutines) | 1 | 781 / 1223 | 456 / 804 | 188 / 366 | 101 / 204 | 44 / 88 |
| Symfony + swoole-bundle (no coroutines) | 8 | 1205 / 1655 | 1281 / 1668 | 1074 / 1548 | 697 / 1011 | 344 / 666 |
| Symfony + Swoole | 1 | 791 / 1206 | 461 / 811 | 190 / 367 | 102 / 204 | 44 / 88 |
| Symfony + Swoole | 8 | 1225 / 1767 | 1298 / 1671 | 1100 / 1562 | 696 / 1012 | 356 / 654 |
| Symfony + FrankenPHP | 1 | 756 / 1136 | 452 / 781 | 189 / 374 | 101 / 205 | 44 / 88 |
| Symfony + FrankenPHP | 8 | 871 / 1403 | 874 / 1571 | 1064 / 1520 | 701 / 1004 | 359 / 656 |

![](charts/heavy-symfony-orm-projections-latency.svg)

#### Database latency: Symfony, Doctrine entities (full ORM)

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines, entities) | 1 | 682 / 691 | 807 / 1200 | 873 / 1249 | 721 / 1023 | 741 / 834 |
| Symfony + swoole-bundle (no coroutines, entities) | 1 | 564 / 836 | 378 / 660 | 175 / 337 | 97 / 194 | 43 / 86 |
| Symfony + swoole-bundle (no coroutines, entities) | 8 | 682 / 957 | 837 / 1198 | 823 / 1222 | 581 / 877 | 337 / 626 |
| Symfony + Swoole (objects) | 1 | 563 / 837 | 377 / 658 | 174 / 337 | 96 / 194 | 43 / 86 |
| Symfony + Swoole (objects) | 8 | 713 / 989 | 839 / 1156 | 832 / 1231 | 587 / 852 | 336 / 625 |
| Symfony + FrankenPHP (objects) | 1 | 517 / 777 | 362 / 620 | 172 / 335 | 96 / 194 | 43 / 86 |
| Symfony + FrankenPHP (objects) | 8 | 520 / 758 | 348 / 910 | 746 / 1027 | 579 / 801 | 342 / 608 |

![](charts/heavy-symfony-doctrine-entities-full-orm-latency.svg)

#### Database latency: Laravel, Eloquent (full ORM)

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 290 / 397 | 326 / 473 | 336 / 485 | 295 / 400 | 291 / 362 |
| Laravel + Octane (Swoole) | 1 | 199 / 282 | 146 / 242 | 77 / 144 | 45 / 89 | 21 / 41 |
| Laravel + Octane (Swoole) | 8 | 186 / 257 | 201 / 251 | 217 / 279 | 175 / 264 | 136 / 225 |
| Laravel + Octane (FrankenPHP) | 1 | 228 / 308 | 160 / 282 | 81 / 153 | 47 / 92 | 21 / 43 |
| Laravel + Octane (FrankenPHP) | 8 | 244 / 315 | 264 / 375 | 270 / 384 | 222 / 319 | 155 / 266 |

![](charts/heavy-laravel-eloquent-full-orm-latency.svg)

#### Same load: Symfony, ORM projections, 1 ms database round trip

Every runner gets the same arrival rate, 70% of what the coroutine runner served: which worker counts sustain it, how long requests take, and what it costs.

| Runner | Workers per CPU | Requests/s asked | Sustained | p50 (ms) | p95 (ms) | p99 (ms) | Peak RAM (MiB) | DB connections |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | 654 / 646 | yes / yes | 9.4 / 9.5 | 13.9 / 13.6 | 20.3 / 19.6 | 84.3 / 97.6 | 40 / 49 |
| Symfony + swoole-bundle (no coroutines) | 1 | 654 / 646 | no / no | 11776.0 / 7735.3 | 22110.2 / 14602.2 | 22978.6 / 15626.2 | 59.8 / 64.0 | 1 / 2 |
| Symfony + swoole-bundle (no coroutines) | 2 | 654 / 646 | no / no | 8321.0 / 2722.8 | 16199.7 / 5433.3 | 16982.0 / 5949.4 | 64.5 / 73.6 | 2 / 4 |
| Symfony + swoole-bundle (no coroutines) | 4 | 654 / 646 | no / no | 5072.9 / 9.4 | 9662.5 / 15.4 | 10645.5 / 27.9 | 73.8 / 92.0 | 4 / 8 |
| Symfony + swoole-bundle (no coroutines) | 8 | 654 / 646 | yes / yes | 11.0 / 9.2 | 145.3 / 13.0 | 275.6 / 19.7 | 91.9 / 127.5 | 8 / 16 |
| Symfony + swoole-bundle (no coroutines) | 16 | 654 / 646 | yes / yes | 11.2 / 9.6 | 16.6 / 14.5 | 24.4 / 21.2 | 128.0 / 196.8 | 16 / 32 |
| Symfony + Swoole | 1 | 654 / 646 | no / no | 11415.6 / 7678.0 | 21471.2 / 14618.6 | 22372.4 / 15429.6 | 46.6 / 52.5 | 1 / 2 |
| Symfony + Swoole | 2 | 654 / 646 | no / no | 8042.5 / 2722.8 | 15306.8 / 5437.4 | 16003.1 / 6092.8 | 51.0 / 60.4 | 2 / 4 |
| Symfony + Swoole | 4 | 654 / 646 | no / yes | 3494.9 / 10.8 | 6969.3 / 24.4 | 7780.4 / 34.9 | 60.0 / 77.7 | 4 / 8 |
| Symfony + Swoole | 8 | 654 / 646 | yes / yes | 12.6 / 9.2 | 40.9 / 12.9 | 58.6 / 19.2 | 77.7 / 111.0 | 8 / 16 |
| Symfony + Swoole | 16 | 654 / 646 | yes / yes | 11.2 / 9.3 | 19.7 / 13.3 | 29.4 / 18.8 | 112.5 / 181.0 | 16 / 32 |
| Symfony + FrankenPHP | 1 | 654 / 646 | no / no | 11407.4 / 7948.3 | 21405.7 / 14979.1 | 22257.7 / 15618.0 | 55.8 / 71.1 | 1 / 2 |
| Symfony + FrankenPHP | 2 | 654 / 646 | no / no | 8638.5 / 3013.6 | 15634.4 / 5670.9 | 16216.1 / 5896.2 | 60.8 / 85.0 | 2 / 4 |
| Symfony + FrankenPHP | 4 | 654 / 646 | no / no | 4470.8 / 607.0 | 8392.7 / 952.6 | 8638.5 / 977.2 | 73.2 / 89.9 | 4 / 8 |
| Symfony + FrankenPHP | 8 | 654 / 646 | no / no | 589.1 / 10.0 | 1440.3 / 16.0 | 1602.0 / 22.0 | 95.0 / 121.3 | 8 / 16 |
| Symfony + FrankenPHP | 16 | 654 / 646 | no / no | 11874.3 / 10.1 | 21782.5 / 28.4 | 22683.6 / 950.5 | 109.0 / 169.7 | 16 / 32 |

![](charts/heavy-symfony-orm-projections-load.svg)

#### Same load: Symfony, Doctrine entities (full ORM), 1 ms database round trip

Every runner gets the same arrival rate, 70% of what the coroutine runner served: which worker counts sustain it, how long requests take, and what it costs.

| Runner | Workers per CPU | Requests/s asked | Sustained | p50 (ms) | p95 (ms) | p99 (ms) | Peak RAM (MiB) | DB connections |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines, entities) | 1 | 380 / 517 | yes / yes | 8.4 / 9.6 | 11.5 / 13.6 | 15.2 / 16.7 | 87.7 / 112.1 | 49 / 65 |
| Symfony + swoole-bundle (no coroutines, entities) | 1 | 380 / 517 | no / no | 8974.3 / 7002.1 | 17293.3 / 13234.2 | 18014.2 / 14037.0 | 61.2 / 66.5 | 1 / 2 |
| Symfony + swoole-bundle (no coroutines, entities) | 2 | 380 / 517 | no / no | 4208.6 / 1253.9 | 9383.9 / 3308.5 | 10465.3 / 4237.3 | 66.5 / 76.2 | 2 / 4 |
| Symfony + swoole-bundle (no coroutines, entities) | 4 | 380 / 517 | no / yes | 48.4 / 8.3 | 232.4 / 10.4 | 367.2 / 14.0 | 76.1 / 94.4 | 4 / 8 |
| Symfony + swoole-bundle (no coroutines, entities) | 8 | 380 / 517 | yes / yes | 9.1 / 8.6 | 12.2 / 10.8 | 15.9 / 14.4 | 94.8 / 131.2 | 8 / 16 |
| Symfony + swoole-bundle (no coroutines, entities) | 16 | 380 / 517 | yes / yes | 9.3 / 9.8 | 12.3 / 13.4 | 16.8 / 16.6 | 131.3 / 203.2 | 16 / 32 |
| Symfony + Swoole (objects) | 1 | 380 / 517 | no / no | 9015.3 / 7579.6 | 17129.5 / 13783.0 | 17834.0 / 14520.3 | 47.9 / 53.2 | 1 / 2 |
| Symfony + Swoole (objects) | 2 | 380 / 517 | no / no | 5167.1 / 1864.2 | 9105.4 / 3546.1 | 10203.1 / 4033.5 | 53.1 / 65.1 | 2 / 4 |
| Symfony + Swoole (objects) | 4 | 380 / 517 | no / yes | 9.9 / 9.2 | 156.5 / 11.9 | 287.6 / 16.1 | 65.0 / 82.9 | 4 / 8 |
| Symfony + Swoole (objects) | 8 | 380 / 517 | yes / yes | 9.1 / 9.3 | 12.2 / 13.0 | 16.9 / 16.6 | 82.9 / 122.1 | 8 / 16 |
| Symfony + Swoole (objects) | 16 | 380 / 517 | yes / yes | 12.0 / 11.1 | 17.2 / 17.3 | 22.0 / 24.4 | 122.0 / 199.8 | 16 / 32 |
| Symfony + FrankenPHP (objects) | 1 | 380 / 517 | no / no | 9039.9 / 7153.7 | 17276.9 / 13594.6 | 17932.3 / 14159.9 | 55.8 / 67.6 | 1 / 2 |
| Symfony + FrankenPHP (objects) | 2 | 380 / 517 | no / no | 4589.6 / 2073.1 | 9482.2 / 3877.9 | 9957.4 / 4025.3 | 62.4 / 83.0 | 2 / 4 |
| Symfony + FrankenPHP (objects) | 4 | 380 / 517 | yes / no | 9.2 / 140.4 | 18.9 / 1342.0 | 25.2 / 1524.2 | 74.9 / 95.1 | 4 / 8 |
| Symfony + FrankenPHP (objects) | 8 | 380 / 517 | no / no | 9.4 / 17.2 | 2921.5 / 7002.1 | 3839.0 / 7215.1 | 102.0 / 143.3 | 8 / 16 |
| Symfony + FrankenPHP (objects) | 16 | 380 / 517 | no / no | 9302.0 / 899.8 | 17637.4 / 7161.9 | 18391.0 / 7669.8 | 117.4 / 177.6 | 16 / 32 |

![](charts/heavy-symfony-doctrine-entities-full-orm-load.svg)

#### Same load: Laravel, Eloquent (full ORM), 1 ms database round trip

Every runner gets the same arrival rate, 70% of what the coroutine runner served: which worker counts sustain it, how long requests take, and what it costs.

| Runner | Workers per CPU | Requests/s asked | Sustained | p50 (ms) | p95 (ms) | p99 (ms) | Peak RAM (MiB) | DB connections |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 145 / 187 | yes / yes | 19.4 / 21.2 | 25.2 / 27.8 | 29.4 / 31.3 | 133.4 / 146.4 | 36 / 41 |
| Laravel + Octane (Swoole) | 1 | 145 / 187 | no / no | 8499.2 / 6019.1 | 16224.3 / 11505.7 | 16932.9 / 12554.2 | 113.3 / 139.1 | 1 / 2 |
| Laravel + Octane (Swoole) | 2 | 145 / 187 | no / no | 3867.6 / 1962.5 | 10235.9 / 4135.9 | 11513.9 / 5093.4 | 139.0 / 187.8 | 2 / 4 |
| Laravel + Octane (Swoole) | 4 | 145 / 187 | no / no | 1117.7 / 128.2 | 3021.8 / 401.0 | 3849.2 / 572.2 | 188.3 / 286.5 | 4 / 8 |
| Laravel + Octane (Swoole) | 8 | 145 / 187 | no / no | 891.1 / 487.8 | 2735.1 / 1989.1 | 3601.4 / 3206.1 | 287.0 / 485.3 | 8 / 16 |
| Laravel + Octane (Swoole) | 16 | 145 / 187 | no / no | 1263.1 / 870.1 | 3298.3 / 2901.0 | 4185.1 / 3804.2 | 483.2 / 872.9 | 16 / 32 |
| Laravel + Octane (FrankenPHP) | 1 | 145 / 187 | no / no | 7878.7 / 5171.2 | 14979.1 / 9711.6 | 15593.5 / 10129.4 | 128.6 / 144.6 | 1 / 2 |
| Laravel + Octane (FrankenPHP) | 2 | 145 / 187 | no / no | 3302.4 / 326.3 | 6068.2 / 495.5 | 6322.2 / 522.6 | 134.7 / 155.9 | 2 / 4 |
| Laravel + Octane (FrankenPHP) | 4 | 145 / 187 | no / yes | 23.6 / 24.5 | 32.0 / 31.5 | 40.8 / 36.6 | 150.8 / 182.5 | 4 / 8 |
| Laravel + Octane (FrankenPHP) | 8 | 145 / 187 | no / yes | 23.8 / 24.8 | 31.2 / 32.7 | 39.6 / 39.8 | 177.0 / 232.6 | 8 / 16 |
| Laravel + Octane (FrankenPHP) | 16 | 145 / 187 | no / yes | 23.9 / 25.3 | 51.2 / 34.0 | 169.4 / 43.6 | 223.3 / 298.2 | 16 / 32 |

![](charts/heavy-laravel-eloquent-full-orm-load.svg)

⚠ A trial had failed requests or errors.
