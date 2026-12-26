# Framework Benchmarks

An open, community-driven benchmark project comparing web frameworks, runtimes, and programming languages under identical workloads and resource constraints.

Explore the results on the [benchmark site](https://symfony-swoole.github.io/framework-benchmarks/):

- [All runners on 1 and 2 CPUs](https://symfony-swoole.github.io/framework-benchmarks/cpu/), as charts and interactive tables
- [When your app has to wait](https://symfony-swoole.github.io/framework-benchmarks/waiting/), as charts and tables
- [Queue workers that wait](https://symfony-swoole.github.io/framework-benchmarks/queues/), as charts and tables
- [Queue workers with ordinary messages](https://symfony-swoole.github.io/framework-benchmarks/orders/), as charts and tables
- [Workers against coroutines](https://symfony-swoole.github.io/framework-benchmarks/coroutines/), as charts and tables

[![Benchmarks](https://github.com/symfony-swoole/framework-benchmarks/actions/workflows/multicpu.yml/badge.svg)](https://github.com/symfony-swoole/framework-benchmarks/actions/workflows/multicpu.yml)

## Results

<!-- BENCHMARK_RESULTS_START -->

Latest complete benchmark: [GitHub Actions #51122491130](https://github.com/symfony-swoole/framework-benchmarks/actions/runs/51122491130).

All paired values are **1 vCPU / 2 vCPU**. Ranked by 1 vCPU throughput. All of it measured on one CPU type: Intel(R) Xeon(R) 6975P-C.

### Full ORM (entities / models)

| Framework/runtime | RPS | p50 (ms) | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Laravel Rust | 3164.9 / 4053.4 | 12.10 / 9.65 | 17.03 / 14.30 | 19.98 / 18.02 | 0.316 / 0.489 | 36.7 / 72.5 | 1.77 / 1.57 | 6.5 / 8.0 | 50.6 / 69.5 |
| Laravel Go | 2396.3 / 3163.8 | 15.65 / 12.00 | 26.02 / 20.10 | 31.34 / 24.68 | 0.417 / 0.619 | 36.2 / 65.3 | 1.85 / 1.90 | 5.3 / 6.4 | 63.2 / 84.3 |
| Symfony + Swoole (objects) | 1360.0 / 2025.1 | 25.99 / 17.42 | 50.10 / 34.19 | 92.83 / 61.17 | 0.730 / 0.970 | 58.4 / 57.7 | 1.98 / 1.84 | 3.0 / 4.3 | 26.3 / 40.3 |
| Symfony + swoole-bundle (no coroutines, entities) | 1271.4 / 1928.5 | 24.23 / 15.61 | 82.98 / 53.87 | 102.75 / 62.61 | 0.786 / 1.022 | 68.4 / 68.7 | 1.82 / 2.09 | 3.0 / 4.1 | 24.6 / 38.5 |
| Symfony + swoole-bundle (coroutines, entities) | 1247.5 / 1916.4 | 31.37 / 17.80 | 39.34 / 31.35 | 40.21 / 35.09 | 0.802 / 1.042 | 78.9 / 87.5 | 2.03 / 2.06 | 3.0 / 4.3 | 25.3 / 39.4 |
| Symfony + FrankenPHP (objects) | 1149.7 / 1614.9 | 34.74 / 24.68 | 41.68 / 27.24 | 44.43 / 28.87 | 0.858 / 1.229 | 94.0 / 84.0 | 2.18 / 2.03 | 2.3 / 3.4 | 22.3 / 32.2 |
| Webman + Swoole | 1067.5 / 1353.5 | 36.27 / 28.23 | 61.04 / 48.21 | 69.02 / 57.46 | 0.937 / 1.477 | 88.6 / 94.2 | 2.40 / 2.54 | 2.1 / 2.8 | 24.9 / 31.6 |
| Webman + Swow | 1041.0 / 1358.9 | 36.94 / 28.34 | 58.77 / 45.90 | 67.87 / 55.28 | 0.961 / 1.470 | 86.1 / 98.4 | 2.45 / 2.56 | 2.0 / 2.6 | 23.4 / 30.3 |
| Webman + Fiber | 935.8 / 1324.6 | 37.62 / 27.35 | 78.24 / 53.94 | 86.88 / 61.74 | 1.069 / 1.504 | 79.4 / 85.4 | 2.57 / 2.56 | 2.2 / 3.1 | 21.2 / 30.3 |
| [FastLara](https://github.com/FastLara/laravel) | 708.7 / 1056.0 | 56.27 / 37.74 | 63.50 / 40.78 | 67.36 / 42.48 | 1.407 / 1.863 | 117.4 / 106.0 | 2.62 / 2.55 | 1.8 / 2.6 | 22.3 / 33.2 |
| Hypervel + Swoole | 548.0 / 795.3 | 120.80 / 86.37 | 142.14 / 99.10 | 148.93 / 102.94 | 1.826 / 2.412 | 93.0 / 93.4 | 3.10 / 3.09 | 1.6 / 2.0 | 17.9 / 25.2 |
| Symfony PHP (objects) | 542.1 / 808.6 | 73.70 / 49.39 | 81.57 / 52.88 | 85.60 / 55.06 | 1.842 / 2.459 | 94.0 / 95.0 | 3.07 / 3.08 | 1.3 / 1.9 | 12.7 / 19.0 |
| Yii3 + FrankenPHP | 446.9 / 642.6 | 89.31 / 62.16 | 98.59 / 67.17 | 104.61 / 69.73 | 2.233 / 3.093 | 73.2 / 79.8 | 3.35 / 3.73 | 1.5 / 2.0 | 11.0 / 15.7 |
| Laravel + Nitromethane (coroutines) | 413.5 / 608.5 | 96.42 / 65.46 | 99.81 / 74.40 | 100.58 / 78.94 | 2.421 / 3.287 | 126.8 / 140.0 | 3.80 / 4.04 | 1.3 / 1.7 | 14.6 / 21.6 |
| Laravel + Octane (FrankenPHP) | 347.2 / 493.5 | 114.85 / 80.86 | 124.77 / 86.62 | 131.26 / 90.34 | 2.877 / 4.030 | 155.5 / 167.3 | 4.50 / 4.39 | 1.0 / 1.3 | 12.1 / 16.7 |
| Laravel + Octane (Swoole) | 299.4 / 386.2 | 117.28 / 93.60 | 315.01 / 235.46 | 370.56 / 267.65 | 3.338 / 5.156 | 181.0 / 181.1 | 5.03 / 5.38 | 1.1 / 1.2 | 10.8 / 13.5 |
| Tempest + FrankenPHP | 266.7 / 362.0 | 149.57 / 110.37 | 154.69 / 114.02 | 157.89 / 117.54 | 3.740 / 5.329 | 84.3 / 92.8 | 4.99 / 4.96 | 0.9 / 1.1 | 7.5 / 9.5 |
| FastLara (classic) | 255.2 / 369.5 | 156.48 / 108.06 | 166.98 / 114.91 | 171.97 / 118.62 | 3.908 / 5.377 | 77.8 / 82.9 | 5.57 / 6.09 | 0.9 / 1.1 | 11.4 / 16.2 |
| Laravel PHP (classic) | 210.4 / 302.8 | 189.89 / 131.90 | 202.94 / 140.10 | 209.60 / 145.73 | 4.745 / 6.572 | 77.2 / 80.5 | 6.45 / 6.40 | 0.7 / 0.9 | 9.8 / 13.4 |

### ORM (projections)

| Framework/runtime | RPS | p50 (ms) | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Symfony + Swoole | 2404.0 / 3724.5 | 12.58 / 8.40 | 33.71 / 21.53 | 63.22 / 37.26 | 0.415 / 0.507 | 57.9 / 58.2 | 1.79 / 1.63 | 5.3 / 7.4 | 44.7 / 71.4 |
| Symfony + swoole-bundle (no coroutines) | 2128.4 / 3293.2 | 13.88 / 10.08 | 47.86 / 29.34 | 57.23 / 34.51 | 0.469 / 0.581 | 68.3 / 68.3 | 1.43 / 1.66 | 4.8 / 6.4 | 39.2 / 63.8 |
| Symfony + swoole-bundle (coroutines) | 2107.5 / 3466.7 | 18.60 / 11.88 | 23.27 / 17.05 | 23.75 / 18.23 | 0.475 / 0.576 | 74.5 / 82.9 | 1.64 / 1.80 | 4.7 / 7.3 | 40.6 / 69.0 |
| Symfony + FrankenPHP | 1993.4 / 2691.4 | 20.09 / 14.74 | 26.15 / 16.63 | 28.81 / 18.28 | 0.500 / 0.728 | 106.3 / 92.4 | 1.76 / 1.67 | 3.9 / 5.5 | 36.3 / 52.4 |
| Symfony + TrueAsync (Spawn) | 1977.9 / 1980.4 | 19.64 / 19.61 | 25.91 / 25.86 | 27.16 / 27.08 | 0.506 / 0.505 | 58.1 / 58.1 | 2.00 / 1.84 | 4.6 / 4.4 | 39.5 / 39.2 |
| Symfony + PHP-FPM | 615.8 / 989.2 | 65.10 / 40.43 | 67.87 / 42.64 | 69.22 / 43.57 | 1.624 / 1.999 | 87.7 / 87.7 | 2.72 / 2.71 | 1.7 / 2.2 | 14.2 / 22.9 |
| Symfony PHP | 610.0 / 930.1 | 65.52 / 42.90 | 72.99 / 46.32 | 76.26 / 48.27 | 1.637 / 2.133 | 95.8 / 98.9 | 2.90 / 2.77 | 1.3 / 2.2 | 14.0 / 21.5 |

### Raw SQL / Query Builder

| Framework/runtime | RPS | p50 (ms) | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Webman + Fiber | 4354.8 / 5102.5 | 8.64 / 6.83 | 16.20 / 13.49 | 19.98 / 16.50 | 0.229 / 0.371 | 65.9 / 80.3 | 1.60 / 1.69 | 9.0 / 10.8 | 74.6 / 97.0 |
| Webman + Swoole | 4292.6 / 5605.4 | 8.86 / 6.65 | 15.81 / 13.12 | 19.51 / 16.71 | 0.233 / 0.345 | 108.1 / 114.6 | 1.33 / 1.36 | 8.0 / 11.0 | 77.9 / 114.7 |
| Webman + Swow | 3947.4 / 5464.8 | 9.63 / 6.86 | 17.26 / 13.39 | 21.38 / 16.97 | 0.253 / 0.355 | 101.8 / 118.1 | 1.31 / 1.30 | 7.5 / 10.5 | 73.1 / 111.2 |
| Symfony + Swoole (DBAL) | 3244.9 / 4596.3 | 11.94 / 7.55 | 22.17 / 15.28 | 39.18 / 27.05 | 0.299 / 0.375 | 51.2 / 52.0 | 1.65 / 1.65 | 7.0 / 9.2 | 59.9 / 88.6 |
| Symfony + swoole-bundle (coroutines, DBAL) | 2929.5 / 4652.9 | 13.35 / 8.92 | 16.70 / 13.20 | 17.14 / 14.44 | 0.341 / 0.428 | 68.3 / 75.9 | 1.51 / 1.59 | 6.8 / 9.4 | 57.0 / 92.5 |
| Symfony + TrueAsync (Spawn, DBAL) | 2774.1 / 2778.8 | 13.99 / 13.96 | 18.49 / 18.46 | 19.46 / 19.45 | 0.360 / 0.360 | 52.1 / 52.0 | 1.77 / 1.74 | 6.3 / 6.3 | 53.8 / 54.3 |
| Symfony + swoole-bundle (no coroutines, DBAL) | 2757.2 / 3971.4 | 12.76 / 8.37 | 32.94 / 24.09 | 39.06 / 28.87 | 0.357 / 0.448 | 61.6 / 61.7 | 1.35 / 1.48 | 6.1 / 8.3 | 50.7 / 76.6 |
| Laravel Go (Query Builder) | 2535.9 / 3321.5 | 15.00 / 11.39 | 24.73 / 19.34 | 29.59 / 23.51 | 0.394 / 0.590 | 35.8 / 61.9 | 1.86 / 1.90 | 5.4 / 6.7 | 64.6 / 85.6 |
| Symfony + FrankenPHP (DBAL) | 2414.8 / 3323.1 | 16.46 / 11.90 | 21.02 / 13.74 | 23.88 / 15.48 | 0.411 / 0.583 | 105.9 / 79.1 | 1.73 / 1.60 | 5.0 / 7.0 | 44.4 / 64.9 |
| Symfony PHP (DBAL) | 1053.4 / 1630.2 | 37.81 / 24.42 | 43.50 / 26.89 | 46.67 / 28.44 | 0.942 / 1.200 | 96.3 / 82.1 | 2.08 / 2.19 | 2.4 / 3.7 | 23.4 / 36.3 |
| Laravel + Nitromethane (coroutines, projection) | 1012.2 / 1629.1 | 39.38 / 24.34 | 41.49 / 27.78 | 42.32 / 29.29 | 0.988 / 1.227 | 174.2 / 220.9 | 2.29 / 2.30 | 3.1 / 4.2 | 33.3 / 54.1 |
| FastLara (projection) | 947.5 / 1404.6 | 42.00 / 28.34 | 48.34 / 30.90 | 51.89 / 32.50 | 1.051 / 1.391 | 107.0 / 103.2 | 2.23 / 2.61 | 2.3 / 3.5 | 30.0 / 44.4 |
| Laravel + Octane (FrankenPHP, projection) | 793.7 / 1191.4 | 50.19 / 33.42 | 57.36 / 36.37 | 61.04 / 38.22 | 1.256 / 1.648 | 155.9 / 153.6 | 2.50 / 2.45 | 1.9 / 2.9 | 25.7 / 38.3 |
| Laravel + Octane (Swoole, projection) | 746.1 / 1119.9 | 42.74 / 32.20 | 139.84 / 75.10 | 167.87 / 91.23 | 1.334 / 1.740 | 175.0 / 175.3 | 2.82 / 2.85 | 2.0 / 2.9 | 23.9 / 35.7 |
| Tempest + FrankenPHP | 487.6 / 651.7 | 81.82 / 61.23 | 85.66 / 64.24 | 88.10 / 66.72 | 2.037 / 2.907 | 82.2 / 99.7 | 3.10 / 2.95 | 1.4 / 1.6 | 11.5 / 14.7 |

Every database reply held 250 µs, as a network round trip between servers in one data center or availability zone.

### Full ORM (entities / models), 250 µs database round trip

| Framework/runtime | RPS | p50 (ms) | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Laravel Rust | 3130.1 / 3833.0 | 12.12 / 10.15 | 17.35 / 14.72 | 20.28 / 18.20 | 0.319 / 0.508 | 36.7 / 64.9 | 2.65 / 2.77 | 7.0 / 9.1 | 50.3 / 68.1 |
| Laravel Go | 2296.5 / 2860.9 | 16.41 / 13.18 | 27.61 / 22.01 | 33.52 / 27.16 | 0.434 / 0.659 | 36.3 / 64.2 | 3.87 / 4.05 | 5.8 / 7.8 | 62.3 / 80.9 |
| Symfony + swoole-bundle (coroutines, entities) | 1249.3 / 1935.0 | 31.26 / 20.31 | 39.25 / 25.38 | 40.27 / 27.51 | 0.801 / 1.032 | 78.4 / 87.3 | 3.06 / 2.96 | 3.8 / 4.6 | 23.7 / 38.3 |
| Symfony + swoole-bundle (no coroutines, entities) | 1212.0 / 1617.1 | 28.47 / 20.97 | 79.39 / 56.78 | 95.71 / 66.40 | 0.795 / 0.997 | 68.5 / 68.7 | 3.24 / 3.00 | 3.5 / 3.9 | 20.5 / 29.1 |
| Symfony + Swoole (objects) | 1181.5 / 1393.0 | 20.89 / 16.39 | 66.40 / 51.38 | 122.98 / 98.02 | 0.744 / 0.917 | 57.8 / 58.8 | 2.82 / 3.06 | 3.1 / 3.8 | 19.5 / 24.3 |
| Symfony + FrankenPHP (objects) | 1090.5 / 1466.8 | 36.53 / 27.11 | 41.58 / 29.32 | 44.66 / 31.67 | 0.903 / 1.238 | 81.5 / 71.5 | 3.12 / 3.22 | 2.9 / 4.0 | 18.7 / 26.6 |
| Webman + Swoole | 1034.4 / 1303.7 | 38.38 / 29.46 | 63.95 / 49.84 | 71.14 / 56.72 | 0.967 / 1.533 | 88.9 / 98.3 | 3.56 / 3.76 | 2.3 / 3.1 | 24.0 / 31.5 |
| Webman + Swow | 922.4 / 1281.2 | 39.18 / 28.10 | 82.21 / 60.85 | 100.00 / 82.34 | 1.085 / 1.559 | 86.5 / 95.2 | 3.50 / 3.88 | 2.3 / 3.0 | 21.9 / 30.2 |
| Webman + Fiber | 876.1 / 1135.2 | 42.00 / 32.12 | 81.50 / 63.50 | 91.10 / 69.98 | 1.117 / 1.629 | 79.4 / 83.8 | 3.45 / 3.81 | 2.4 / 3.3 | 17.8 / 24.7 |
| [FastLara](https://github.com/FastLara/laravel) | 645.6 / 859.9 | 61.68 / 46.29 | 66.40 / 49.20 | 69.54 / 52.34 | 1.442 / 1.873 | 93.7 / 100.8 | 4.88 / 4.99 | 2.3 / 2.6 | 17.4 / 23.1 |
| Hypervel + Swoole | 551.8 / 833.0 | 99.68 / 49.01 | 110.37 / 60.34 | 115.74 / 65.70 | 1.812 / 2.395 | 92.6 / 93.3 | 4.97 / 4.85 | 1.8 / 2.2 | 16.3 / 24.2 |
| Symfony PHP (objects) | 529.8 / 770.5 | 75.30 / 51.76 | 81.89 / 55.06 | 85.86 / 57.36 | 1.871 / 2.433 | 87.1 / 91.4 | 4.81 / 4.33 | 1.6 / 2.1 | 11.0 / 15.6 |
| Yii3 + FrankenPHP | 437.8 / 620.1 | 91.10 / 64.40 | 97.82 / 68.83 | 101.92 / 71.07 | 2.231 / 3.012 | 61.4 / 61.3 | 4.74 / 4.94 | 1.7 / 2.0 | 9.5 / 12.7 |
| Laravel + Nitromethane (coroutines) | 416.9 / 613.1 | 95.58 / 64.75 | 100.45 / 73.25 | 102.62 / 77.15 | 2.402 / 3.263 | 127.1 / 140.0 | 5.71 / 5.59 | 1.7 / 1.8 | 13.4 / 19.5 |
| Laravel + Octane (FrankenPHP) | 337.7 / 471.2 | 118.18 / 84.64 | 126.24 / 89.31 | 130.27 / 92.19 | 2.852 / 3.885 | 147.6 / 158.4 | 5.88 / 6.42 | 1.0 / 1.5 | 9.8 / 13.3 |
| Laravel + Octane (Swoole) | 286.9 / 372.1 | 135.74 / 85.09 | 316.03 / 310.14 | 341.89 / 361.34 | 3.413 / 4.991 | 180.9 / 181.1 | 7.05 / 7.19 | 1.1 / 1.2 | 8.8 / 10.9 |
| Tempest + FrankenPHP | 253.6 / 319.9 | 157.25 / 124.64 | 162.88 / 129.25 | 166.98 / 133.44 | 3.731 / 5.064 | 77.6 / 89.8 | 6.41 / 6.13 | 1.0 / 1.0 | 6.3 / 7.5 |
| FastLara (classic) | 236.6 / 344.6 | 168.77 / 115.87 | 178.62 / 121.38 | 183.49 / 124.70 | 3.848 / 5.221 | 74.7 / 80.4 | 8.05 / 9.15 | 0.8 / 1.1 | 9.0 / 12.4 |
| Laravel PHP (classic) | 196.3 / 287.1 | 203.58 / 139.07 | 216.13 / 145.60 | 222.27 / 149.70 | 4.822 / 6.465 | 71.9 / 78.8 | 10.00 / 8.90 | 0.8 / 0.9 | 8.1 / 10.5 |

### ORM (projections), 250 µs database round trip

| Framework/runtime | RPS | p50 (ms) | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 2203.7 / 3372.7 | 17.72 / 12.12 | 22.20 / 15.14 | 22.86 / 16.41 | 0.454 / 0.588 | 74.5 / 85.1 | 2.53 / 2.77 | 5.8 / 8.2 | 39.6 / 69.4 |
| Symfony + TrueAsync (Spawn) | 1873.0 / 1918.8 | 20.71 / 20.22 | 27.37 / 26.74 | 28.63 / 27.96 | 0.533 / 0.521 | 58.1 / 58.2 | 2.96 / 2.71 | 5.1 / 5.0 | 37.9 / 38.5 |
| Symfony + swoole-bundle (no coroutines) | 1804.9 / 2215.3 | 17.67 / 16.90 | 53.26 / 37.26 | 64.21 / 48.18 | 0.483 / 0.579 | 68.3 / 68.2 | 2.78 / 2.92 | 4.6 / 5.5 | 29.1 / 39.7 |
| Symfony + Swoole | 1727.2 / 1889.9 | 19.30 / 16.82 | 43.54 / 34.86 | 71.65 / 64.18 | 0.421 / 0.487 | 58.0 / 58.4 | 2.77 / 2.56 | 4.5 / 4.6 | 27.3 / 31.6 |
| Symfony + FrankenPHP | 1705.2 / 2115.4 | 23.26 / 18.71 | 26.87 / 20.66 | 29.30 / 23.14 | 0.564 / 0.757 | 79.4 / 72.0 | 2.88 / 2.76 | 4.7 / 5.0 | 28.0 / 37.4 |
| Symfony + PHP-FPM | 625.9 / 902.6 | 63.63 / 44.21 | 66.98 / 46.42 | 69.02 / 48.91 | 1.550 / 1.982 | 87.6 / 87.5 | 4.21 / 4.40 | 1.7 / 2.5 | 12.0 / 17.9 |
| Symfony PHP | 611.2 / 876.2 | 65.30 / 45.55 | 71.58 / 48.62 | 75.04 / 50.99 | 1.624 / 2.122 | 86.7 / 84.0 | 4.53 / 4.48 | 1.5 / 2.2 | 11.9 / 17.4 |

### Raw SQL / Query Builder, 250 µs database round trip

| Framework/runtime | RPS | p50 (ms) | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Webman + Swoole | 3796.0 / 4779.8 | 9.95 / 7.85 | 17.93 / 14.32 | 21.83 / 18.33 | 0.262 / 0.388 | 94.7 / 109.4 | 2.55 / 2.54 | 8.6 / 11.9 | 76.1 / 108.6 |
| Webman + Swow | 3647.8 / 4641.7 | 10.39 / 8.06 | 18.62 / 14.70 | 22.68 / 18.76 | 0.273 / 0.403 | 91.2 / 106.9 | 2.48 / 2.65 | 8.1 / 11.4 | 72.0 / 105.0 |
| Symfony + swoole-bundle (coroutines, DBAL) | 2950.6 / 4321.7 | 13.23 / 10.56 | 16.62 / 14.76 | 17.13 / 16.62 | 0.339 / 0.440 | 67.2 / 78.5 | 2.53 / 2.49 | 7.9 / 11.4 | 57.1 / 92.6 |
| Symfony + TrueAsync (Spawn, DBAL) | 2598.2 / 2636.6 | 14.89 / 14.67 | 19.80 / 19.48 | 20.74 / 20.42 | 0.380 / 0.374 | 52.2 / 52.4 | 2.81 / 2.56 | 7.0 / 6.8 | 52.8 / 53.2 |
| Webman + Fiber | 2446.3 / 2842.8 | 14.23 / 12.60 | 29.02 / 25.18 | 47.34 / 26.86 | 0.314 / 0.416 | 55.2 / 58.7 | 2.50 / 2.46 | 6.5 / 7.1 | 41.6 / 51.3 |
| Laravel Go (Query Builder) | 2376.0 / 2987.0 | 15.89 / 12.64 | 26.58 / 21.06 | 32.22 / 25.62 | 0.420 / 0.635 | 36.4 / 57.7 | 3.93 / 3.79 | 6.1 / 8.2 | 62.9 / 82.3 |
| Symfony + swoole-bundle (no coroutines, DBAL) | 2054.4 / 2420.3 | 16.65 / 15.61 | 44.02 / 32.26 | 53.30 / 38.54 | 0.372 / 0.444 | 61.6 / 61.7 | 2.55 / 2.50 | 5.6 / 5.7 | 34.9 / 43.9 |
| Symfony + FrankenPHP (DBAL) | 2033.8 / 2361.2 | 19.45 / 16.76 | 22.50 / 18.52 | 24.58 / 21.11 | 0.454 / 0.612 | 68.9 / 66.9 | 2.64 / 2.77 | 5.3 / 6.0 | 34.6 / 43.7 |
| Symfony + Swoole (DBAL) | 1923.5 / 2036.2 | 14.48 / 17.62 | 32.70 / 27.00 | 61.71 / 44.18 | 0.313 / 0.354 | 51.9 / 52.2 | 2.61 / 2.56 | 5.1 / 4.9 | 31.6 / 34.7 |
| Laravel + Nitromethane (coroutines, projection) | 1033.2 / 1652.4 | 38.51 / 23.93 | 41.26 / 27.80 | 42.48 / 29.42 | 0.968 / 1.209 | 175.9 / 220.0 | 4.28 / 4.53 | 3.7 / 4.8 | 31.1 / 53.0 |
| Symfony PHP (DBAL) | 968.2 / 1307.6 | 41.14 / 30.39 | 45.04 / 32.62 | 47.57 / 35.38 | 0.959 / 1.230 | 79.7 / 90.2 | 3.66 / 3.59 | 2.9 / 3.4 | 19.1 / 25.5 |
| FastLara (projection) | 810.1 / 1032.0 | 49.10 / 38.51 | 53.26 / 41.07 | 55.86 / 44.69 | 1.102 / 1.413 | 89.0 / 110.5 | 5.10 / 4.29 | 2.9 / 3.0 | 22.3 / 28.2 |
| Laravel + Octane (FrankenPHP, projection) | 709.1 / 925.2 | 56.11 / 42.99 | 60.75 / 45.81 | 63.50 / 49.17 | 1.283 / 1.672 | 139.8 / 164.8 | 4.80 / 4.56 | 2.4 / 2.7 | 19.6 / 25.2 |
| Laravel + Octane (Swoole, projection) | 635.7 / 875.3 | 59.47 / 39.22 | 145.73 / 107.36 | 162.88 / 124.58 | 1.348 / 1.669 | 175.1 / 175.3 | 5.39 / 4.99 | 2.0 / 2.6 | 17.2 / 23.6 |
| Tempest + FrankenPHP | 420.6 / 507.9 | 94.75 / 78.50 | 98.85 / 82.40 | 102.50 / 86.50 | 2.069 / 2.752 | 75.0 / 95.1 | 4.65 / 4.56 | 1.5 / 1.5 | 8.9 / 10.5 |

⚠ Generator or database reached 85% average CPU in at least one capacity trial; scaling may be limited.

Median of three 60-second measurements per CPU profile.

<!-- BENCHMARK_RESULTS_END -->

## When your app has to wait

What coroutines are for: requests that wait. The [workflow](.github/workflows/waiting.yml) measures, on the Symfony and Laravel applications with blocking workers and with coroutines, a slow call to another service in every request, one slow service beside visitors who do not need it, a page of five slow queries, and how many database connections a coroutine worker needs.

FrankenPHP runs with two Go scheduler threads per CPU in this benchmark and the next. With Go's default of one it stalls once many workers wait: 16 workers on one CPU served 255 requests a second with it, and 1,621 with two.

<!-- WAITING_RESULTS_START -->

Latest complete run: [GitHub Actions #51122484084](https://github.com/symfony-swoole/framework-benchmarks/actions/runs/51122484084). [The same results as one page](https://symfony-swoole.github.io/framework-benchmarks/waiting/).

Most requests of a real application wait: for a payment provider, a search service, an AI model, a slow query. A blocking worker waits with them and serves nobody else; with coroutines the worker serves other requests meanwhile. These five experiments measure that, on one vCPU, with the database a millisecond away. Blocking runners have 8, 32 and 128 workers (PHP-FPM 256 as well), coroutine runners one.

All of it measured on one CPU type: Intel(R) Xeon(R) 6975P-C.

The experiments are chosen for what coroutines are for. Where a request hardly waits they gain little: see the workers against coroutines benchmarks, on the same applications.

### Symfony

- **Another service takes a second:** one coroutine worker serves 400 requests a second in 168 MiB. The best blocking setup, Symfony + PHP-FPM with 256 workers, serves 220 in 597 MiB.
- **Users one CPU carries while each waits two seconds:** 3,000 with one coroutine worker. With blocking workers, however many, not even the 400 of the smallest test.
- **A partner slows down to 3 seconds:** visitors who do not need it wait 5 ms at the 99th percentile with coroutines. With blocking workers: 25.0 s (Symfony + swoole-bundle (no coroutines), 8 workers), 25.5 s (Symfony + swoole-bundle (no coroutines), 32 workers), 5 ms (Symfony + swoole-bundle (no coroutines), 128 workers), 22.0 s (Symfony + FrankenPHP, 8 workers), 25.9 s (Symfony + FrankenPHP, 32 workers), 6 ms (Symfony + FrankenPHP, 128 workers), 22.1 s (Symfony + PHP-FPM, 8 workers), 26.1 s (Symfony + PHP-FPM, 32 workers), 9 ms (Symfony + PHP-FPM, 128 workers), 10 ms (Symfony + PHP-FPM, 256 workers).
- **A page of five slow queries:** 103 ms with coroutines, 510 ms without.

#### Symfony: waiting for another service

400 users, each sending the next request when the last one is answered, and giving up after 10 seconds. Every request first calls a service that takes this long, then reads the database. The most anyone could serve is 400 divided by the wait: 400 requests a second at one second, 200 at two. A runner that reaches that has nobody waiting for the application itself; its CPU shows how many more users it could take.

| Runner | Workers | Service takes | Served/s | Failed | p50 | p99 | CPU used | Peak RAM (MiB) | DB connections |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | 100 ms | 1,759.6 | 0% | 226 ms | 249 ms | 100% | 172 | 21 |
| Symfony + swoole-bundle (coroutines) | 1 | 500 ms | 790.4 | 0% | 506 ms | 683 ms | 54% | 173 | 21 |
| Symfony + swoole-bundle (coroutines) | 1 | 1.0 s | 399.9 | 0% | 1.0 s | 1.2 s | 27% | 168 | 21 |
| Symfony + swoole-bundle (coroutines) | 1 | 2.0 s | 200.0 | 0% | 2.0 s | 2.3 s | 14% | 163 | 21 |
| Symfony + swoole-bundle (no coroutines) | 8 | 100 ms | 75.4 | 0% | 5.3 s | 5.8 s | 7% | 94 | 8 |
| Symfony + swoole-bundle (no coroutines) | 8 | 500 ms | 5.9 | 82% | 10.0 s | 10.0 s | 2% | 94 | 8 |
| Symfony + swoole-bundle (no coroutines) | 8 | 1.0 s | 2.7 | 91% | 10.0 s | 10.0 s | 1% | 93 | 8 |
| Symfony + swoole-bundle (no coroutines) | 8 | 2.0 s | 1.1 | 96% | 10.0 s | 10.0 s | 0% | 93 | 8 |
| Symfony + swoole-bundle (no coroutines) | 32 | 100 ms | 302.8 | 0% | 1.2 s | 3.5 s | 25% | 184 | 32 |
| Symfony + swoole-bundle (no coroutines) | 32 | 500 ms | 64.0 | 0% | 6.1 s | 8.1 s | 6% | 187 | 32 |
| Symfony + swoole-bundle (no coroutines) | 32 | 1.0 s | 15.1 | 61% | 10.0 s | 10.0 s | 3% | 186 | 32 |
| Symfony + swoole-bundle (no coroutines) | 32 | 2.0 s | 5.2 | 84% | 10.0 s | 10.0 s | 2% | 189 | 32 |
| Symfony + swoole-bundle (no coroutines) | 128 | 100 ms | 1,162.5 | 0% | 312 ms | 966 ms | 98% | 446 | 128 |
| Symfony + swoole-bundle (no coroutines) | 128 | 500 ms | 255.4 | 0% | 1.5 s | 7.6 s | 22% | 447 | 128 |
| Symfony + swoole-bundle (no coroutines) | 128 | 1.0 s | 127.8 | 2% | 2.1 s | 10.0 s | 11% | 443 | 128 |
| Symfony + swoole-bundle (no coroutines) | 128 | 2.0 s | 61.4 | 10% | 4.1 s | 10.0 s | 6% | 464 | 128 |
| Symfony + FrankenPHP | 8 | 100 ms | 75.4 | 0% | 5.3 s | 5.3 s | 8% | 110 | 8 |
| Symfony + FrankenPHP | 8 | 500 ms | 5.2 | 84% | 10.0 s | 10.0 s | 2% | 109 | 8 |
| Symfony + FrankenPHP | 8 | 1.0 s | 2.5 | 92% | 10.0 s | 10.0 s | 1% | 106 | 8 |
| Symfony + FrankenPHP | 8 | 2.0 s | 1.1 | 96% | 10.0 s | 10.0 s | 1% | 103 | 8 |
| Symfony + FrankenPHP | 32 | 100 ms | 301.8 | 0% | 1.3 s | 1.4 s | 32% | 184 | 32 |
| Symfony + FrankenPHP | 32 | 500 ms | 64.0 | 0% | 6.1 s | 6.6 s | 7% | 177 | 32 |
| Symfony + FrankenPHP | 32 | 1.0 s | 9.9 | 74% | 10.0 s | 10.0 s | 4% | 170 | 32 |
| Symfony + FrankenPHP | 32 | 2.0 s | 4.6 | 86% | 10.0 s | 10.0 s | 2% | 178 | 32 |
| Symfony + FrankenPHP | 128 | 100 ms | 1,018.0 | 0% | 389 ms | 473 ms | 100% | 373 | 128 |
| Symfony + FrankenPHP | 128 | 500 ms | 252.5 | 0% | 1.5 s | 1.8 s | 28% | 362 | 128 |
| Symfony + FrankenPHP | 128 | 1.0 s | 128.0 | 0% | 3.0 s | 3.7 s | 14% | 336 | 128 |
| Symfony + FrankenPHP | 128 | 2.0 s | 64.0 | 0% | 6.0 s | 7.8 s | 8% | 315 | 128 |
| Symfony + PHP-FPM | 8 | 100 ms | 69.9 | 0% | 5.7 s | 6.0 s | 17% | 108 | 8 |
| Symfony + PHP-FPM | 8 | 500 ms | 5.2 | 84% | 10.0 s | 10.0 s | 4% | 110 | 8 |
| Symfony + PHP-FPM | 8 | 1.0 s | 2.5 | 92% | 10.0 s | 10.0 s | 2% | 110 | 8 |
| Symfony + PHP-FPM | 8 | 2.0 s | 1.1 | 96% | 10.0 s | 10.0 s | 1% | 111 | 8 |
| Symfony + PHP-FPM | 32 | 100 ms | 285.5 | 0% | 1.4 s | 1.5 s | 64% | 169 | 32 |
| Symfony + PHP-FPM | 32 | 500 ms | 62.7 | 0% | 6.3 s | 6.7 s | 16% | 163 | 32 |
| Symfony + PHP-FPM | 32 | 1.0 s | 9.9 | 74% | 10.0 s | 10.0 s | 8% | 168 | 32 |
| Symfony + PHP-FPM | 32 | 2.0 s | 4.6 | 86% | 10.0 s | 10.0 s | 4% | 171 | 32 |
| Symfony + PHP-FPM | 128 | 100 ms | 393.0 | 0% | 1.0 s | 1.2 s | 99% | 349 | 128 |
| Symfony + PHP-FPM | 128 | 500 ms | 232.8 | 0% | 1.7 s | 2.1 s | 56% | 340 | 128 |
| Symfony + PHP-FPM | 128 | 1.0 s | 125.7 | 0% | 3.2 s | 3.7 s | 30% | 347 | 128 |
| Symfony + PHP-FPM | 128 | 2.0 s | 64.0 | 0% | 6.2 s | 7.8 s | 15% | 359 | 128 |
| Symfony + PHP-FPM | 256 | 100 ms | 396.4 | 0% | 954 ms | 1.5 s | 100% | 603 | 256 |
| Symfony + PHP-FPM | 256 | 500 ms | 338.3 | 0% | 1.1 s | 1.8 s | 82% | 600 | 256 |
| Symfony + PHP-FPM | 256 | 1.0 s | 220.1 | 0% | 1.8 s | 2.7 s | 53% | 597 | 256 |
| Symfony + PHP-FPM | 256 | 2.0 s | 125.1 | 0% | 3.2 s | 4.8 s | 30% | 574 | 256 |

![](site/waiting/charts/symfony-external.svg)

#### Symfony: how many waiting users one CPU carries

Every request calls a service that takes 2 seconds, and there are more and more users. "Of" is the most that many users could be served. A runner carries them while no request fails and half of the answers come within 0.5 seconds of the service's. Eight workers are left out: they serve four requests a second.

| Runner | Workers | Users | Served/s | Failed | p50 | p99 | CPU used | Peak RAM (MiB) | DB connections |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | 400 | 200 of 200 | 0% | 2.0 s | 2.3 s | 14% | 162 | 21 |
| Symfony + swoole-bundle (coroutines) | 1 | 1,000 | 500 of 500 | 0% | 2.0 s | 3.2 s | 37% | 294 | 21 |
| Symfony + swoole-bundle (coroutines) | 1 | 2,000 | 981 of 1,000 | 0% | 2.0 s | 3.8 s | 78% | 516 | 21 |
| Symfony + swoole-bundle (coroutines) | 1 | 3,000 | 1,194 of 1,500 | 0% | 2.5 s | 5.1 s | 98% | 727 | 21 |
| Symfony + swoole-bundle (coroutines) | 1 | 5,000 | 961 of 2,500 | 1% | 4.7 s | 9.3 s | 98% | 1,081 | 21 |
| Symfony + swoole-bundle (no coroutines) | 32 | 400 | 5 of 200 | 85% | 10.0 s | 10.0 s | 2% | 186 | 32 |
| Symfony + swoole-bundle (no coroutines) | 32 | 1,000 | 6 of 500 | 93% | 10.0 s | 10.0 s | 2% | 196 | 32 |
| Symfony + swoole-bundle (no coroutines) | 32 | 2,000 | 6 of 1,000 | 96% | 10.0 s | 10.0 s | 2% | 205 | 32 |
| Symfony + swoole-bundle (no coroutines) | 32 | 3,000 | 6 of 1,500 | 97% | 10.0 s | 10.0 s | 2% | 218 | 32 |
| Symfony + swoole-bundle (no coroutines) | 32 | 5,000 | 6 of 2,500 | 98% | 10.0 s | 10.0 s | 3% | 236 | 32 |
| Symfony + swoole-bundle (no coroutines) | 128 | 400 | 61 of 200 | 7% | 6.0 s | 10.0 s | 6% | 449 | 128 |
| Symfony + swoole-bundle (no coroutines) | 128 | 1,000 | 27 of 500 | 71% | 10.0 s | 10.0 s | 6% | 454 | 128 |
| Symfony + swoole-bundle (no coroutines) | 128 | 2,000 | 25 of 1,000 | 85% | 10.0 s | 10.0 s | 7% | 479 | 128 |
| Symfony + swoole-bundle (no coroutines) | 128 | 3,000 | 24 of 1,500 | 90% | 10.0 s | 10.0 s | 7% | 475 | 128 |
| Symfony + swoole-bundle (no coroutines) | 128 | 5,000 | 28 of 2,500 | 93% | 10.0 s | 10.0 s | 9% | 494 | 128 |
| Symfony + FrankenPHP | 32 | 400 | 5 of 200 | 86% | 10.0 s | 10.0 s | 2% | 169 | 32 |
| Symfony + FrankenPHP | 32 | 1,000 | 5 of 500 | 94% | 10.0 s | 10.0 s | 3% | 209 | 32 |
| Symfony + FrankenPHP | 32 | 2,000 | 5 of 1,000 | 97% | 10.0 s | 10.0 s | 4% | 271 | 32 |
| Symfony + FrankenPHP | 32 | 3,000 | 6 of 1,500 | 97% | 10.0 s | 10.0 s | 5% | 337 | 32 |
| Symfony + FrankenPHP | 32 | 5,000 | 5 of 2,500 | 99% | 10.0 s | 10.0 s | 8% | 507 | 32 |
| Symfony + FrankenPHP | 128 | 400 | 64 of 200 | 0% | 6.0 s | 7.8 s | 8% | 328 | 128 |
| Symfony + FrankenPHP | 128 | 1,000 | 19 of 500 | 79% | 10.0 s | 10.0 s | 8% | 355 | 128 |
| Symfony + FrankenPHP | 128 | 2,000 | 19 of 1,000 | 88% | 10.0 s | 10.0 s | 10% | 430 | 128 |
| Symfony + FrankenPHP | 128 | 3,000 | 19 of 1,500 | 92% | 10.0 s | 10.0 s | 11% | 475 | 128 |
| Symfony + FrankenPHP | 128 | 5,000 | 20 of 2,500 | 95% | 10.0 s | 10.0 s | 14% | 621 | 128 |
| Symfony + PHP-FPM | 32 | 400 | 5 of 200 | 86% | 10.0 s | 10.0 s | 4% | 163 | 32 |
| Symfony + PHP-FPM | 32 | 1,000 | 5 of 500 | 94% | 10.0 s | 10.0 s | 4% | 187 | 32 |
| Symfony + PHP-FPM | 32 | 2,000 | 5 of 1,000 | 100% | 25 ms | 79 ms | 35% | 219 | 32 |
| Symfony + PHP-FPM | 32 | 3,000 | 5 of 1,500 | 100% | 37 ms | 96 ms | 67% | 232 | 32 |
| Symfony + PHP-FPM | 32 | 5,000 | 5 of 2,500 | 100% | 75 ms | 192 ms | 95% | 253 | 32 |
| Symfony + PHP-FPM | 128 | 400 | 64 of 200 | 0% | 6.2 s | 7.8 s | 15% | 368 | 128 |
| Symfony + PHP-FPM | 128 | 1,000 | 18 of 500 | 80% | 10.0 s | 10.0 s | 15% | 360 | 128 |
| Symfony + PHP-FPM | 128 | 2,000 | 18 of 1,000 | 100% | 10 ms | 76 ms | 43% | 370 | 128 |
| Symfony + PHP-FPM | 128 | 3,000 | 18 of 1,500 | 100% | 24 ms | 148 ms | 70% | 393 | 128 |
| Symfony + PHP-FPM | 128 | 5,000 | 18 of 2,500 | 100% | 72 ms | 328 ms | 96% | 434 | 128 |
| Symfony + PHP-FPM | 256 | 400 | 124 of 200 | 0% | 3.2 s | 4.8 s | 30% | 570 | 256 |
| Symfony + PHP-FPM | 256 | 1,000 | 124 of 500 | 0% | 7.9 s | 9.5 s | 31% | 593 | 256 |
| Symfony + PHP-FPM | 256 | 2,000 | 37 of 1,000 | 80% | 10.0 s | 10.0 s | 30% | 606 | 256 |
| Symfony + PHP-FPM | 256 | 3,000 | 37 of 1,500 | 100% | 15 ms | 508 ms | 75% | 631 | 256 |
| Symfony + PHP-FPM | 256 | 5,000 | 36 of 2,500 | 100% | 65 ms | 614 ms | 96% | 666 | 256 |

![](site/waiting/charts/symfony-users.svg)

#### Symfony: one slow service, everyone else

300 visitors a second open a page that needs the database alone. Beside them, 20 requests a second call another service, which answers in 20 ms, and then slows down to 3 seconds. The numbers are the visitors': nothing they asked for became slower.

| Runner | Workers | Service | Visitors served/s | Failed | p50 | p99 | Peak RAM (MiB) |
|---|---:|---|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | answers in 20 ms | 300 of 300 | 0% | 4 ms | 5 ms | 96 |
| Symfony + swoole-bundle (coroutines) | 1 | takes 3 s | 300 of 300 | 0% | 4 ms | 5 ms | 104 |
| Symfony + swoole-bundle (no coroutines) | 8 | answers in 20 ms | 300 of 300 | 0% | 4 ms | 5 ms | 92 |
| Symfony + swoole-bundle (no coroutines) | 8 | takes 3 s | 7 of 300 | 49% | 8.7 s | 25.0 s | 93 |
| Symfony + swoole-bundle (no coroutines) | 32 | answers in 20 ms | 300 of 300 | 0% | 4 ms | 5 ms | 186 |
| Symfony + swoole-bundle (no coroutines) | 32 | takes 3 s | 31 of 300 | 6% | 807 ms | 25.5 s | 185 |
| Symfony + swoole-bundle (no coroutines) | 128 | answers in 20 ms | 300 of 300 | 0% | 4 ms | 5 ms | 451 |
| Symfony + swoole-bundle (no coroutines) | 128 | takes 3 s | 300 of 300 | 0% | 4 ms | 5 ms | 469 |
| Symfony + FrankenPHP | 8 | answers in 20 ms | 300 of 300 | 0% | 4 ms | 6 ms | 95 |
| Symfony + FrankenPHP | 8 | takes 3 s | 7 of 300 | 49% | 2.7 s | 22.0 s | 96 |
| Symfony + FrankenPHP | 32 | answers in 20 ms | 300 of 300 | 0% | 4 ms | 6 ms | 161 |
| Symfony + FrankenPHP | 32 | takes 3 s | 29 of 300 | 10% | 1.5 s | 25.9 s | 162 |
| Symfony + FrankenPHP | 128 | answers in 20 ms | 300 of 300 | 0% | 4 ms | 6 ms | 252 |
| Symfony + FrankenPHP | 128 | takes 3 s | 300 of 300 | 0% | 4 ms | 6 ms | 262 |
| Symfony + PHP-FPM | 8 | answers in 20 ms | 300 of 300 | 0% | 6 ms | 8 ms | 103 |
| Symfony + PHP-FPM | 8 | takes 3 s | 7 of 300 | 49% | 2.7 s | 22.1 s | 107 |
| Symfony + PHP-FPM | 32 | answers in 20 ms | 300 of 300 | 0% | 6 ms | 9 ms | 162 |
| Symfony + PHP-FPM | 32 | takes 3 s | 29 of 300 | 10% | 1.5 s | 26.1 s | 174 |
| Symfony + PHP-FPM | 128 | answers in 20 ms | 300 of 300 | 0% | 6 ms | 9 ms | 334 |
| Symfony + PHP-FPM | 128 | takes 3 s | 300 of 300 | 0% | 6 ms | 9 ms | 327 |
| Symfony + PHP-FPM | 256 | answers in 20 ms | 300 of 300 | 0% | 6 ms | 9 ms | 564 |
| Symfony + PHP-FPM | 256 | takes 3 s | 300 of 300 | 0% | 6 ms | 10 ms | 573 |

![](site/waiting/charts/symfony-isolation.svg)

#### Symfony: a page of five slow queries

A report made from five database queries of 100 ms each. A connection runs one query at a time, so without coroutines they run one after the other. With coroutines each has a connection of its own and they run at once. (HTTP calls are different: curl can make several at once without coroutines.)

| Runner | Workers | Users | p50 | p99 | Pages/s | DB connections |
|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | 1 | 103 ms | 104 ms | 9.7 | 40 |
| Symfony + swoole-bundle (coroutines) | 1 | 20 | 103 ms | 105 ms | 193.3 | 100 |
| Symfony + swoole-bundle (no coroutines) | 32 | 1 | 510 ms | 511 ms | 1.9 | 32 |
| Symfony + swoole-bundle (no coroutines) | 32 | 20 | 511 ms | 514 ms | 38.7 | 32 |
| Symfony + FrankenPHP | 32 | 1 | 510 ms | 511 ms | 1.9 | 32 |
| Symfony + FrankenPHP | 32 | 20 | 510 ms | 516 ms | 38.7 | 32 |
| Symfony + PHP-FPM | 32 | 1 | 511 ms | 512 ms | 1.9 | 32 |
| Symfony + PHP-FPM | 32 | 20 | 513 ms | 528 ms | 38.7 | 32 |

![](site/waiting/charts/symfony-report.svg)

#### Symfony: how many database connections coroutines need

The standard feed, 40 users, one coroutine worker that may open this many connections. A request that needs one while all are in use waits for it. So a coroutine worker does not need a connection for each request.

| Runner | Connections allowed | RPS | p50 | p99 | CPU used | Connections open |
|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 4 | 1,307 | 31 ms | 35 ms | 69% | 5 |
| Symfony + swoole-bundle (coroutines) | 8 | 1,978 | 20 ms | 23 ms | 99% | 9 |
| Symfony + swoole-bundle (coroutines) | 16 | 2,216 | 18 ms | 20 ms | 100% | 17 |
| Symfony + swoole-bundle (coroutines) | 50 | 2,134 | 19 ms | 20 ms | 100% | 40 |

![](site/waiting/charts/symfony-pool.svg)

### Laravel

- **Another service takes a second:** one coroutine worker serves 390 requests a second in 218 MiB. The best blocking setup, Laravel + Octane (FrankenPHP) with 128 workers, serves 127 in 557 MiB.
- **Users one CPU carries while each waits two seconds:** 1,000 with one coroutine worker. With blocking workers, however many, not even the 400 of the smallest test.
- **A partner slows down to 3 seconds:** visitors who do not need it wait 12 ms at the 99th percentile with coroutines. With blocking workers: 23.9 s (Laravel + Octane (Swoole), 8 workers), 20.0 s (Laravel + Octane (Swoole), 32 workers), 14 ms (Laravel + Octane (Swoole), 128 workers), 24.6 s (Laravel + Octane (FrankenPHP), 8 workers), 20.8 s (Laravel + Octane (FrankenPHP), 32 workers), 14 ms (Laravel + Octane (FrankenPHP), 128 workers).
- **A page of five slow queries:** 105 ms with coroutines, 517 ms without.

#### Laravel: waiting for another service

400 users, each sending the next request when the last one is answered, and giving up after 10 seconds. Every request first calls a service that takes this long, then reads the database. The most anyone could serve is 400 divided by the wait: 400 requests a second at one second, 200 at two. A runner that reaches that has nobody waiting for the application itself; its CPU shows how many more users it could take.

| Runner | Workers | Service takes | Served/s | Failed | p50 | p99 | CPU used | Peak RAM (MiB) | DB connections |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 100 ms | 500.5 | 0% | 748 ms | 1.0 s | 100% | 165 | 20 |
| Laravel + Nitromethane (coroutines) | 1 | 500 ms | 486.4 | 0% | 858 ms | 1.1 s | 99% | 231 | 20 |
| Laravel + Nitromethane (coroutines) | 1 | 1.0 s | 389.5 | 0% | 1.0 s | 1.4 s | 75% | 218 | 20 |
| Laravel + Nitromethane (coroutines) | 1 | 2.0 s | 200.0 | 0% | 2.0 s | 2.5 s | 38% | 214 | 20 |
| Laravel + Octane (Swoole) | 8 | 100 ms | 64.1 | 0% | 6.2 s | 6.6 s | 24% | 304 | 8 |
| Laravel + Octane (Swoole) | 8 | 500 ms | 5.8 | 82% | 10.0 s | 10.0 s | 6% | 304 | 8 |
| Laravel + Octane (Swoole) | 8 | 1.0 s | 2.7 | 91% | 10.0 s | 10.0 s | 4% | 304 | 8 |
| Laravel + Octane (Swoole) | 8 | 2.0 s | 1.1 | 96% | 10.0 s | 10.0 s | 2% | 304 | 8 |
| Laravel + Octane (Swoole) | 32 | 100 ms | 154.5 | 0% | 1.9 s | 5.7 s | 56% | 930 | 32 |
| Laravel + Octane (Swoole) | 32 | 500 ms | 53.7 | 8% | 6.7 s | 10.0 s | 21% | 929 | 32 |
| Laravel + Octane (Swoole) | 32 | 1.0 s | 16.6 | 57% | 10.0 s | 10.0 s | 11% | 929 | 32 |
| Laravel + Octane (Swoole) | 32 | 2.0 s | 5.3 | 84% | 10.0 s | 10.0 s | 6% | 929 | 32 |
| Laravel + Octane (Swoole) | 128 | 100 ms | 247.5 | 1% | 1.0 s | 9.3 s | 99% | 3,446 | 128 |
| Laravel + Octane (Swoole) | 128 | 500 ms | 157.8 | 2% | 1.7 s | 10.0 s | 61% | 3,445 | 128 |
| Laravel + Octane (Swoole) | 128 | 1.0 s | 103.5 | 6% | 2.5 s | 10.0 s | 42% | 3,444 | 128 |
| Laravel + Octane (Swoole) | 128 | 2.0 s | 58.7 | 17% | 4.7 s | 10.0 s | 23% | 3,444 | 128 |
| Laravel + Octane (FrankenPHP) | 8 | 100 ms | 69.4 | 0% | 5.8 s | 5.8 s | 19% | 204 | 8 |
| Laravel + Octane (FrankenPHP) | 8 | 500 ms | 5.2 | 84% | 10.0 s | 10.0 s | 6% | 193 | 8 |
| Laravel + Octane (FrankenPHP) | 8 | 1.0 s | 2.5 | 92% | 10.0 s | 10.0 s | 3% | 200 | 8 |
| Laravel + Octane (FrankenPHP) | 8 | 2.0 s | 1.1 | 96% | 10.0 s | 10.0 s | 2% | 203 | 8 |
| Laravel + Octane (FrankenPHP) | 32 | 100 ms | 277.3 | 0% | 1.4 s | 1.5 s | 64% | 298 | 32 |
| Laravel + Octane (FrankenPHP) | 32 | 500 ms | 62.9 | 0% | 6.3 s | 6.7 s | 16% | 294 | 32 |
| Laravel + Octane (FrankenPHP) | 32 | 1.0 s | 9.9 | 74% | 10.0 s | 10.0 s | 9% | 287 | 32 |
| Laravel + Octane (FrankenPHP) | 32 | 2.0 s | 4.6 | 86% | 10.0 s | 10.0 s | 5% | 282 | 32 |
| Laravel + Octane (FrankenPHP) | 128 | 100 ms | 378.8 | 0% | 1.0 s | 1.4 s | 100% | 645 | 128 |
| Laravel + Octane (FrankenPHP) | 128 | 500 ms | 246.7 | 0% | 1.6 s | 1.9 s | 63% | 601 | 128 |
| Laravel + Octane (FrankenPHP) | 128 | 1.0 s | 126.7 | 0% | 3.1 s | 3.6 s | 34% | 557 | 128 |
| Laravel + Octane (FrankenPHP) | 128 | 2.0 s | 64.0 | 0% | 6.1 s | 7.8 s | 18% | 550 | 128 |

![](site/waiting/charts/laravel-external.svg)

#### Laravel: how many waiting users one CPU carries

Every request calls a service that takes 2 seconds, and there are more and more users. "Of" is the most that many users could be served. A runner carries them while no request fails and half of the answers come within 0.5 seconds of the service's. Eight workers are left out: they serve four requests a second.

| Runner | Workers | Users | Served/s | Failed | p50 | p99 | CPU used | Peak RAM (MiB) | DB connections |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 400 | 200 of 200 | 0% | 2.0 s | 2.5 s | 38% | 215 | 20 |
| Laravel + Nitromethane (coroutines) | 1 | 1,000 | 426 of 500 | 0% | 2.4 s | 3.2 s | 85% | 340 | 20 |
| Laravel + Nitromethane (coroutines) | 1 | 2,000 | 475 of 1,000 | 0% | 4.2 s | 5.4 s | 99% | 532 | 20 |
| Laravel + Nitromethane (coroutines) | 1 | 3,000 | 478 of 1,500 | 0% | 6.0 s | 7.6 s | 100% | 565 | 20 |
| Laravel + Nitromethane (coroutines) | 1 | 5,000 | 219 of 2,500 | 58% | 10.0 s | 10.0 s | 100% | 598 | 20 |
| Laravel + Octane (Swoole) | 32 | 400 | 6 of 200 | 83% | 10.0 s | 10.0 s | 6% | 928 | 32 |
| Laravel + Octane (Swoole) | 32 | 1,000 | 6 of 500 | 92% | 10.0 s | 10.0 s | 6% | 934 | 32 |
| Laravel + Octane (Swoole) | 32 | 2,000 | 5 of 1,000 | 97% | 10.0 s | 10.0 s | 7% | 946 | 32 |
| Laravel + Octane (Swoole) | 32 | 3,000 | 5 of 1,500 | 98% | 10.0 s | 10.0 s | 7% | 957 | 32 |
| Laravel + Octane (Swoole) | 32 | 5,000 | 5 of 2,500 | 99% | 10.0 s | 10.0 s | 9% | 976 | 32 |
| Laravel + Octane (Swoole) | 128 | 400 | 59 of 200 | 13% | 5.1 s | 10.0 s | 23% | 3,443 | 128 |
| Laravel + Octane (Swoole) | 128 | 1,000 | 30 of 500 | 68% | 10.0 s | 10.0 s | 24% | 3,450 | 128 |
| Laravel + Octane (Swoole) | 128 | 2,000 | 29 of 1,000 | 82% | 10.0 s | 10.0 s | 24% | 3,460 | 128 |
| Laravel + Octane (Swoole) | 128 | 3,000 | 29 of 1,500 | 88% | 10.0 s | 10.0 s | 24% | 3,471 | 128 |
| Laravel + Octane (Swoole) | 128 | 5,000 | 24 of 2,500 | 94% | 10.0 s | 10.0 s | 26% | 3,491 | 128 |
| Laravel + Octane (FrankenPHP) | 32 | 400 | 5 of 200 | 86% | 10.0 s | 10.0 s | 5% | 287 | 32 |
| Laravel + Octane (FrankenPHP) | 32 | 1,000 | 5 of 500 | 94% | 10.0 s | 10.0 s | 6% | 327 | 32 |
| Laravel + Octane (FrankenPHP) | 32 | 2,000 | 5 of 1,000 | 97% | 10.0 s | 10.0 s | 7% | 415 | 32 |
| Laravel + Octane (FrankenPHP) | 32 | 3,000 | 5 of 1,500 | 98% | 10.0 s | 10.0 s | 9% | 460 | 32 |
| Laravel + Octane (FrankenPHP) | 32 | 5,000 | 5 of 2,500 | 99% | 10.0 s | 10.0 s | 12% | 607 | 32 |
| Laravel + Octane (FrankenPHP) | 128 | 400 | 64 of 200 | 0% | 6.1 s | 7.7 s | 18% | 547 | 128 |
| Laravel + Octane (FrankenPHP) | 128 | 1,000 | 18 of 500 | 79% | 10.0 s | 10.0 s | 19% | 583 | 128 |
| Laravel + Octane (FrankenPHP) | 128 | 2,000 | 18 of 1,000 | 89% | 10.0 s | 10.0 s | 20% | 680 | 128 |
| Laravel + Octane (FrankenPHP) | 128 | 3,000 | 18 of 1,500 | 92% | 10.0 s | 10.0 s | 21% | 753 | 128 |
| Laravel + Octane (FrankenPHP) | 128 | 5,000 | 18 of 2,500 | 95% | 10.0 s | 10.0 s | 26% | 852 | 128 |

![](site/waiting/charts/laravel-users.svg)

#### Laravel: one slow service, everyone else

60 visitors a second open a page that needs the database alone. Beside them, 20 requests a second call another service, which answers in 20 ms, and then slows down to 3 seconds. The numbers are the visitors': nothing they asked for became slower.

| Runner | Workers | Service | Visitors served/s | Failed | p50 | p99 | Peak RAM (MiB) |
|---|---:|---|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | answers in 20 ms | 60 of 60 | 0% | 10 ms | 12 ms | 138 |
| Laravel + Nitromethane (coroutines) | 1 | takes 3 s | 60 of 60 | 0% | 10 ms | 12 ms | 146 |
| Laravel + Octane (Swoole) | 8 | answers in 20 ms | 60 of 60 | 0% | 12 ms | 14 ms | 304 |
| Laravel + Octane (Swoole) | 8 | takes 3 s | 5 of 60 | 55% | 10.1 s | 23.9 s | 304 |
| Laravel + Octane (Swoole) | 32 | answers in 20 ms | 60 of 60 | 0% | 11 ms | 14 ms | 934 |
| Laravel + Octane (Swoole) | 32 | takes 3 s | 16 of 60 | 14% | 2.0 s | 20.0 s | 934 |
| Laravel + Octane (Swoole) | 128 | answers in 20 ms | 60 of 60 | 0% | 11 ms | 14 ms | 3,470 |
| Laravel + Octane (Swoole) | 128 | takes 3 s | 60 of 60 | 0% | 11 ms | 14 ms | 3,471 |
| Laravel + Octane (FrankenPHP) | 8 | answers in 20 ms | 60 of 60 | 0% | 10 ms | 13 ms | 183 |
| Laravel + Octane (FrankenPHP) | 8 | takes 3 s | 3 of 60 | 68% | 13.6 s | 24.6 s | 185 |
| Laravel + Octane (FrankenPHP) | 32 | answers in 20 ms | 60 of 60 | 0% | 10 ms | 13 ms | 267 |
| Laravel + Octane (FrankenPHP) | 32 | takes 3 s | 15 of 60 | 14% | 2.9 s | 20.8 s | 265 |
| Laravel + Octane (FrankenPHP) | 128 | answers in 20 ms | 60 of 60 | 0% | 11 ms | 14 ms | 499 |
| Laravel + Octane (FrankenPHP) | 128 | takes 3 s | 60 of 60 | 0% | 11 ms | 14 ms | 499 |

![](site/waiting/charts/laravel-isolation.svg)

#### Laravel: a page of five slow queries

A report made from five database queries of 100 ms each. A connection runs one query at a time, so without coroutines they run one after the other. With coroutines each has a connection of its own and they run at once. (HTTP calls are different: curl can make several at once without coroutines.)

| Runner | Workers | Users | p50 | p99 | Pages/s | DB connections |
|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 1 | 105 ms | 106 ms | 9.5 | 22 |
| Laravel + Nitromethane (coroutines) | 1 | 20 | 106 ms | 108 ms | 188.0 | 100 |
| Laravel + Octane (Swoole) | 32 | 1 | 517 ms | 518 ms | 1.9 | 32 |
| Laravel + Octane (Swoole) | 32 | 20 | 524 ms | 544 ms | 37.3 | 32 |
| Laravel + Octane (FrankenPHP) | 32 | 1 | 518 ms | 520 ms | 1.9 | 32 |
| Laravel + Octane (FrankenPHP) | 32 | 20 | 520 ms | 534 ms | 37.3 | 32 |

![](site/waiting/charts/laravel-report.svg)

#### Laravel: how many database connections coroutines need

The standard feed, 40 users, one coroutine worker that may open this many connections. A request that needs one while all are in use waits for it. So a coroutine worker does not need a connection for each request.

| Runner | Connections allowed | RPS | p50 | p99 | CPU used | Connections open |
|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 4 | 302 | 132 ms | 141 ms | 80% | 4 |
| Laravel + Nitromethane (coroutines) | 8 | 367 | 109 ms | 115 ms | 96% | 8 |
| Laravel + Nitromethane (coroutines) | 16 | 380 | 105 ms | 110 ms | 100% | 16 |
| Laravel + Nitromethane (coroutines) | 50 | 376 | 106 ms | 111 ms | 100% | 23 |

![](site/waiting/charts/laravel-pool.svg)

Medians of three trials. Failed: the user gave up after 10 seconds, or the server answered with an error or refused the request. Failed requests count in p50 and p99 with the time until they failed, so a server that refuses most requests at once shows a short p50.

<!-- WAITING_RESULTS_END -->

## Queue workers that wait

The same question for queue workers: one Symfony Messenger consumer or Laravel worker that handles its messages in coroutines, next to ordinary Symfony and Laravel workers and to Messenger's own `--concurrency` with child processes and with threads, all on the same Redis and with the same work. The [workflow](.github/workflows/queues.yml) measures messages a second by how many are handled at once, how long a backlog takes, how long a message takes while others are slow, and how much memory and how many processes and connections that needs.

Symfony's coroutine consumer is `messenger:consume --concurrency` of [swoole-bundle](https://github.com/symfony-swoole/swoole-bundle), which is not in a release yet: the image installs its `develop` branch, at the commit in [`symfony-messenger/Dockerfile`](symfony-messenger/Dockerfile). It needs Symfony 8.2, runs in a task worker of the bundle's server, and is experimental. Laravel's is `nitro:work --concurrency` of [Nitromethane](https://github.com/symfony-swoole/laravel-nitromethane), installed from its `master` branch, at the commit in [`laravel-queue/Dockerfile.coroutines`](laravel-queue/Dockerfile.coroutines).

<!-- QUEUE_RESULTS_START -->

Latest complete run: [GitHub Actions #51782170340](https://github.com/symfony-swoole/framework-benchmarks/actions/runs/51782170340). [The same results as one page](https://symfony-swoole.github.io/framework-benchmarks/queues/).

A queue worker handles one message at a time. When the message waits, for a payment provider, a mail server or a slow query, so does the worker, and the answer is to run more of them. With coroutines one worker process handles many messages at once. These benchmarks measure what that changes: the same messages from the same Redis, in one CPU.

All of it measured on one CPU type: Intel(R) Xeon(R) 6975P-C.

Six ways to handle N messages at once:

- **Symfony, coroutines (swoole-bundle):** one `messenger:consume --concurrency=N` in a task worker of swoole-bundle, on OpenSwoole. Its container has four processes: the consumer, and the master, manager and HTTP worker of the server it runs in.
- **Symfony, messenger:consume processes:** N ordinary workers, as a supervisor runs them.
- **Symfony, --concurrency with child processes:** the same option as Symfony ships it: one consumer that hands its messages to N child processes (amphp/parallel).
- **Symfony, --concurrency with threads (ext-parallel):** the same again, on thread-safe PHP with the parallel extension: amphp/parallel then starts N threads in one process.
- **Laravel, coroutines (Nitromethane):** one `nitro:work --concurrency=N` of laravel-nitromethane, on OpenSwoole: one process.
- **Laravel, queue:work processes:** N ordinary workers. Horizon starts the same ones, and two processes of its own.

The experiments are chosen for what coroutines are for: messages that wait. A message that computes gains nothing, and the last experiment shows that.

### In short

- **100 messages at once, each waiting 200 ms:** one coroutine consumer handles 490 messages a second in 101 MiB. 100 Symfony workers handle 488 in 2,025 MiB, and 100 Laravel workers 385 in 3,622 MiB. What coroutines save is processes and memory: at the same number of messages at once, the speed is about the same.
- **The same in Laravel:** one coroutine worker handles 488 jobs a second in 87 MiB.
- **Symfony's own `--concurrency=100`:** 461 a second in 195 MiB with threads, 428 in 1,636 MiB with child processes. Threads save most of the memory as well, but need thread-safe PHP and the parallel extension.
- **How far one CPU goes:** one coroutine consumer with 500 messages at once handles 1,491 a second in 167 MiB. 200 Symfony workers handle 963 in 4,050 MiB; more were not tried. Threads get to 815 with 500 of them, in 711 MiB. In Laravel, one coroutine worker gets to 1,058 with 1,000 at once.
- **A backlog of 3,000 messages:** gone in 6 seconds with one coroutine consumer (100 MiB), in 61 with 10 ordinary workers (204 MiB).
- **One message in ten takes 3 seconds:** half of the others are done within 21 ms with coroutines, 4.2 s with 10 ordinary workers and 21 ms with 50, which take 1,013 MiB where the coroutine consumer takes 87.
- **Messages that only compute:** 260 a second with coroutines, 253 with one ordinary worker. Coroutines do not help there.

### The measurements

#### Waiting for another service

Every message calls a service that takes 200 ms, then writes a row. The most anyone could handle is five messages a second for each one handled at once: 500 a second at 100. The queue is full before the workers may start, so what is measured is how fast they empty it. Coroutines and threads were measured with up to 1,000 at once, ordinary Symfony workers with up to 200, child processes and Laravel's workers with up to 100: a line that ends there is where the benchmark stops, not a limit of the setup.

| Workers | At once | Messages/s | CPU per message | Peak RAM (MiB) | Processes | DB connections | Redis connections |
|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 10 | 49.3 | 0.76 ms | 80 | 4 | 10 | 1 |
| Symfony, coroutines (swoole-bundle) | 50 | 246 (245–246) | 0.59 ms | 89 | 4 | 23 | 1 |
| Symfony, coroutines (swoole-bundle) | 100 | 490 (490–491) | 0.57 ms | 101 | 4 | 55 | 1 |
| Symfony, coroutines (swoole-bundle) | 200 | 970 (969–973) | 0.59 ms | 125 | 4 | 19 | 1 |
| Symfony, coroutines (swoole-bundle) | 500 | 1,491 (1,446–1,491) | 0.58 ms | 167 | 4 | 44 | 1 |
| Symfony, coroutines (swoole-bundle) | 1,000 | 1,481 (1,425–1,524) | 0.58 ms | 171 | 4 | 53 | 1 |
| Symfony, messenger:consume processes | 1 | 4.9 (4.9–5.0) | 1.09 ms | 22 | 1 | 1 | 1 |
| Symfony, messenger:consume processes | 10 | 49.3 (49.3–49.4) | 0.88 ms | 204 | 10 | 10 | 10 |
| Symfony, messenger:consume processes | 50 | 245 (245–246) | 0.90 ms | 1,013 | 50 | 50 | 50 |
| Symfony, messenger:consume processes | 100 | 488 (488–490) | 0.89 ms | 2,025 | 100 | 100 | 100 |
| Symfony, messenger:consume processes | 200 | 963 (962–964) | 0.90 ms | 4,050 | 200 | 200 | 200 |
| Symfony, --concurrency with child processes | 10 | 49.0 | 1.39 ms | 198 | 11 | 10 | 1 |
| Symfony, --concurrency with child processes | 50 | 234 (229–235) | 1.33 ms | 837 | 51 | 50 | 1 |
| Symfony, --concurrency with child processes | 100 | 428 (399–447) | 1.30 ms | 1,636 | 101 | 100 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 10 | 49.0 (49.0–49.1) | 1.10 ms | 76 | 1 | 10 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 50 | 241 (239–241) | 0.97 ms | 132 | 1 | 50 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 100 | 461 (457–461) | 0.88 ms | 195 | 1 | 100 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 200 | 655 (652–671) | 0.88 ms | 330 | 1 | 200 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 500 | 815 (805–832) | 1.15 ms | 711 | 1 | 500 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 1,000 | 664 (649–666) | 1.43 ms | 1,290 | 1 | 1000 | 1 |
| Laravel, coroutines (Nitromethane) | 10 | 49.0 (49.0–49.1) | 1.22 ms | 71 | 1 | 5 | 5 |
| Laravel, coroutines (Nitromethane) | 50 | 245 (244–245) | 0.92 ms | 78 | 1 | 10 | 7 |
| Laravel, coroutines (Nitromethane) | 100 | 488 (487–489) | 0.88 ms | 87 | 1 | 27 | 18 |
| Laravel, coroutines (Nitromethane) | 200 | 945 (944–951) | 0.88 ms | 104 | 1 | 15 | 9 |
| Laravel, coroutines (Nitromethane) | 500 | 1,052 (1,040–1,070) | 0.87 ms | 113 | 1 | 13 | 10 |
| Laravel, coroutines (Nitromethane) | 1,000 | 1,058 (1,045–1,060) | 0.87 ms | 113 | 1 | 18 | 9 |
| Laravel, queue:work processes | 1 | 4.9 | 2.13 ms | 39 | 1 | 1 | 1 |
| Laravel, queue:work processes | 10 | 47.8 (47.6–47.9) | 1.95 ms | 364 | 10 | 10 | 10 |
| Laravel, queue:work processes | 50 | 228 (225–229) | 1.90 ms | 1,812 | 50 | 50 | 50 |
| Laravel, queue:work processes | 100 | 385 (375–395) | 2.03 ms | 3,622 | 100 | 100 | 100 |

![](site/queues/charts/concurrency.svg)

#### Waiting for the database, and waiting several times

The same 200 ms in another shape: as one slow query, and as a call of 100 ms, a query of 50 ms and a call of 50 ms, one after the other. A message in a slow query needs a database connection of its own, with coroutines as with processes.

| Workers | At once | Each message waits for | Messages/s | CPU per message | Peak RAM (MiB) | Processes | DB connections | Redis connections |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 100 | one query of 200 ms | 493 | 0.31 ms | 90 | 4 | 100 | 1 |
| Symfony, messenger:consume processes | 10 | one query of 200 ms | 49.4 | 0.57 ms | 197 | 10 | 10 | 10 |
| Symfony, messenger:consume processes | 100 | one query of 200 ms | 492 (492–493) | 0.54 ms | 1,959 | 100 | 100 | 100 |
| Symfony, --concurrency with child processes | 100 | one query of 200 ms | 444 (437–451) | 0.93 ms | 1,605 | 101 | 100 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 100 | one query of 200 ms | 460 (459–463) | 0.64 ms | 180 | 1 | 100 | 1 |
| Laravel, coroutines (Nitromethane) | 100 | one query of 200 ms | 491 | 0.48 ms | 74 | 1 | 100 | 10 |
| Laravel, queue:work processes | 10 | one query of 200 ms | 48.8 (48.6–48.8) | 0.95 ms | 329 | 10 | 10 | 10 |
| Laravel, queue:work processes | 100 | one query of 200 ms | 477 (476–477) | 0.92 ms | 3,271 | 100 | 100 | 100 |
| Symfony, coroutines (swoole-bundle) | 100 | a call, a query and a call | 487 | 0.74 ms | 103 | 4 | 100 | 1 |
| Symfony, messenger:consume processes | 10 | a call, a query and a call | 48.7 (48.6–48.7) | 1.39 ms | 204 | 10 | 10 | 10 |
| Symfony, messenger:consume processes | 100 | a call, a query and a call | 482 | 1.40 ms | 2,029 | 100 | 100 | 100 |
| Symfony, --concurrency with child processes | 100 | a call, a query and a call | 389 (376–390) | 1.79 ms | 1,638 | 101 | 100 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 100 | a call, a query and a call | 436 (433–439) | 1.04 ms | 195 | 1 | 100 | 1 |
| Laravel, coroutines (Nitromethane) | 100 | a call, a query and a call | 483 (482–483) | 1.31 ms | 90 | 1 | 100 | 17 |
| Laravel, queue:work processes | 10 | a call, a query and a call | 47.1 (47.1–47.3) | 3.05 ms | 365 | 10 | 10 | 10 |
| Laravel, queue:work processes | 100 | a call, a query and a call | 281 (267–282) | 3.44 ms | 3,625 | 100 | 100 | 100 |

![](site/queues/charts/waits.svg)

#### A backlog of 3,000 messages

How long until the last of 3,000 messages is done. Each waits 200 ms for a service.

| Workers | At once | Queue empty after | Peak RAM (MiB) | Processes |
|---|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 100 | 6.2 (6.1–6.2) s | 100 | 4 |
| Symfony, messenger:consume processes | 10 | 60.9 (60.8–60.9) s | 204 | 10 |
| Symfony, messenger:consume processes | 100 | 6.2 s | 2,025 | 100 |
| Symfony, --concurrency with child processes | 100 | 7.0 (6.9–7.2) s | 1,636 | 101 |
| Symfony, --concurrency with threads (ext-parallel) | 100 | 7.0 (6.8–7.0) s | 192 | 1 |
| Laravel, coroutines (Nitromethane) | 100 | 6.2 s | 86 | 1 |
| Laravel, queue:work processes | 10 | 62.2 (62.1–62.2) s | 365 | 10 |
| Laravel, queue:work processes | 100 | 8.7 (8.4–8.7) s | 3,621 | 100 |

![](site/queues/charts/drain.svg)

#### How long a message takes

40 messages a second for 30 seconds, and the time from sending one to its being done. First every message waits 200 ms, which keeps eight workers busy. Then most wait 20 ms and one in ten waits 3 seconds, which keeps thirteen busy: ten workers fall behind, and the quick messages queue behind the slow ones. The numbers of the second case are the quick messages'. Fifty ordinary workers keep up as well, with a lower p99 than coroutines, for the memory of fifty. Nitromethane's worker looks at an empty queue every 100 ms (`--sleep=0.1`), as each ordinary worker does, but there is only one of it, and that wait is in its numbers.

| Workers | At once | Messages | p50 | p99 | Peak RAM (MiB) |
|---|---:|---|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 50 | all 200 ms | 201 ms | 206 ms | 88 |
| Symfony, messenger:consume processes | 10 | all 200 ms | 211 ms | 237 ms | 204 |
| Symfony, messenger:consume processes | 50 | all 200 ms | 202 ms | 223 ms | 1,013 |
| Symfony, --concurrency with child processes | 50 | all 200 ms | 202 ms | 209 ms | 843 |
| Symfony, --concurrency with threads (ext-parallel) | 50 | all 200 ms | 202 ms | 206 ms | 135 |
| Laravel, coroutines (Nitromethane) | 50 | all 200 ms | 252 ms | 301 ms | 78 |
| Laravel, queue:work processes | 10 | all 200 ms | 233 ms | 286 ms | 364 |
| Laravel, queue:work processes | 50 | all 200 ms | 211 ms | 257 ms | 1,811 |
| Symfony, coroutines (swoole-bundle) | 50 | 20 ms, beside one in ten of 3 s | 21 ms | 73 ms | 87 |
| Symfony, messenger:consume processes | 10 | 20 ms, beside one in ten of 3 s | 4.2 s | 7.7 s | 204 |
| Symfony, messenger:consume processes | 50 | 20 ms, beside one in ten of 3 s | 21 ms | 44 ms | 1,013 |
| Symfony, --concurrency with child processes | 50 | 20 ms, beside one in ten of 3 s | 21 ms | 78 ms | 826 |
| Symfony, --concurrency with threads (ext-parallel) | 50 | 20 ms, beside one in ten of 3 s | 21 ms | 76 ms | 125 |
| Laravel, coroutines (Nitromethane) | 50 | 20 ms, beside one in ten of 3 s | 73 ms | 122 ms | 77 |
| Laravel, queue:work processes | 10 | 20 ms, beside one in ten of 3 s | 4.2 s | 7.8 s | 365 |
| Laravel, queue:work processes | 50 | 20 ms, beside one in ten of 3 s | 24 ms | 57 ms | 1,811 |

![](site/queues/charts/arrivals.svg)

#### How many database connections 200 coroutines need

200 messages at once, which wait 200 ms for a service and then write a row. The consumer may open this many database connections, and a message that needs one while all are in use waits for it. So messages that wait for something other than the database do not need a connection each; those in a slow query do. Symfony's consumer opened one more than allowed.

| Workers | Connections allowed | Open | Messages/s | Peak RAM (MiB) |
|---|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 5 | 6 | 972 (970–972) | 123 |
| Symfony, coroutines (swoole-bundle) | 20 | 21 | 969 (967–971) | 125 |
| Symfony, coroutines (swoole-bundle) | 200 | 24 | 969 (969–971) | 125 |
| Laravel, coroutines (Nitromethane) | 5 | 5 | 945 (944–951) | 104 |
| Laravel, coroutines (Nitromethane) | 20 | 15 | 944 (939–952) | 103 |
| Laravel, coroutines (Nitromethane) | 200 | 14 | 947 (946–953) | 102 |

#### The control: messages that compute

Every message computes 20,000 hashes and waits for nothing but the row it writes. One CPU has the same work to do in every setup, and more messages at once do not make it faster.

| Workers | At once | Messages/s | CPU per message | Peak RAM (MiB) | Processes | DB connections | Redis connections |
|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 50 | 260 (258–261) | 3.73 ms | 76 | 4 | 4 | 1 |
| Symfony, messenger:consume processes | 1 | 253 (248–254) | 3.70 ms | 21 | 1 | 1 | 1 |
| Symfony, messenger:consume processes | 10 | 261 (257–263) | 3.84 ms | 197 | 10 | 10 | 10 |
| Symfony, --concurrency with child processes | 10 | 238 (231–240) | 4.19 ms | 191 | 11 | 10 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 10 | 237 (233–237) | 4.25 ms | 71 | 1 | 10 | 1 |
| Laravel, coroutines (Nitromethane) | 50 | 255 (254–256) | 3.85 ms | 63 | 1 | 5 | 5 |
| Laravel, queue:work processes | 1 | 234 (233–237) | 3.89 ms | 35 | 1 | 1 | 1 |
| Laravel, queue:work processes | 10 | 244 (238–248) | 4.11 ms | 329 | 10 | 10 | 10 |

![](site/queues/charts/cpu.svg)

Medians of 3 trials, with the lowest and highest in brackets where they differ. Every message writes a row when it is done, and a measurement counts only if each message sent has exactly one row and the queue is empty. The workers are booted, connected and warmed up first. Memory is the container's peak, processes are its PHP processes, and CPU is all the container used, divided by its messages. Ordinary workers run without OPcache, PHP's default on the command line: with it and its JIT they took more memory and more CPU per message here. The coroutine workers and the threads, one process each, run with both.

<!-- QUEUE_RESULTS_END -->

## Queue workers with ordinary messages

The same workers on the same Redis, with messages that have nothing slow in them: each one reads an order, its customer, its lines and their products from MySQL, prices the order in the model and saves it in a transaction, with Doctrine entities in Symfony and Eloquent in Laravel. The [same workflow](.github/workflows/queues.yml), started for `ordinary` messages, measures messages a second by how many are handled at once and by how far away the database is, and how long a message takes at a steady rate.

<!-- ORDER_RESULTS_START -->

Latest complete run: [GitHub Actions #51935291196](https://github.com/symfony-swoole/framework-benchmarks/actions/runs/51935291196). [The same results as one page](https://symfony-swoole.github.io/framework-benchmarks/orders/).

Most messages do nothing special: they read a few rows, compute something in the model and save it. These benchmarks measure such messages with the same workers as [Queue workers that wait](https://symfony-swoole.github.io/framework-benchmarks/queues/), where every message waits for something slow. Here nothing is slow: the only waits are the short ones for the answers of the database, so how far away the database is decides how much there is to gain from handling several messages at once.

All of it measured on one CPU type: Intel(R) Xeon(R) 6975P-C.

Every message prices an order. It reads the order with its customer, and its 5 lines with their products; the model computes discounts, VAT, shipping and the total; and a transaction saves the order. Symfony does it with Doctrine entities and two queries that join, Laravel with Eloquent and four queries, one a relation. So compare the setups of one framework with each other, and not Symfony with Laravel.

Six ways to handle N messages at once, in one CPU:

- **Symfony, coroutines (swoole-bundle):** one `messenger:consume --concurrency=N` in a task worker of swoole-bundle, on OpenSwoole.
- **Symfony, messenger:consume processes:** N ordinary workers, as a supervisor runs them.
- **Symfony, --concurrency with child processes:** one consumer that hands its messages to N child processes (amphp/parallel).
- **Symfony, --concurrency with threads (ext-parallel):** the same with N threads, on thread-safe PHP.
- **Laravel, coroutines (Nitromethane):** one `nitro:work --concurrency=N`, on OpenSwoole.
- **Laravel, queue:work processes:** N ordinary workers.

### In short

- **Coroutines against ordinary workers, the highest rate of each:** Symfony -1% (same host), +2% (250 µs away), +21% (1 ms away); Laravel +14% (same host), +21% (250 µs away), +43% (1 ms away). The further away the database, the more ordinary workers that takes, and each needs its own memory. Below, "at their best" is the fewest at once that come within 3% of the highest rate.
- **Symfony, database on the same host:** at their best, one coroutine worker prices 1,426 (1,423–1,468) a second in 83 MiB with 5 at once, and ordinary workers 1,458 (1,421–1,476) a second in 192 MiB with 5 at once. A single ordinary worker prices 919 in 39 MiB.
- **Symfony, database 250 µs away:** at their best, one coroutine worker prices 1,358 (1,346–1,358) a second in 84 MiB with 10 at once, and ordinary workers 1,354 (1,352–1,368) a second in 382 MiB with 10 at once. A single ordinary worker prices 337 in 39 MiB.
- **Symfony, database 1 ms away:** at their best, one coroutine worker prices 1,361 (1,342–1,371) a second in 85 MiB with 20 at once, and ordinary workers 1,102 (970–1,113) a second in 382 MiB with 10 at once. A single ordinary worker prices 129 in 39 MiB.
- **Laravel, database on the same host:** at their best, one coroutine worker prices 632 (629–635) a second in 69 MiB with 5 at once, and ordinary workers 552 (549–557) a second in 120 MiB with 2 at once. A single ordinary worker prices 447 in 61 MiB.
- **Laravel, database 250 µs away:** at their best, one coroutine worker prices 623 (617–630) a second in 69 MiB with 10 at once, and ordinary workers 520 (440–522) a second in 588 MiB with 10 at once. A single ordinary worker prices 153 in 61 MiB.
- **Laravel, database 1 ms away:** at their best, one coroutine worker prices 633 (603–639) a second in 70 MiB with 20 at once, and ordinary workers 444 (403–458) a second in 1,174 MiB with 20 at once. A single ordinary worker prices 57 in 61 MiB.
- **Symfony's own `--concurrency`, database 250 µs away:** at their best, threads (ext-parallel) price 1,240 (1,161–1,253) a second in 88 MiB with 20 at once, and child processes 944 (918–953) a second in 380 MiB with 10 at once.
- **Symfony, 100 orders a second:** half are done within 2.8 ms with coroutines (84 MiB), 2.9 ms with two ordinary workers (78 MiB) and 2.9 ms with ten (382 MiB).
- **Laravel, 100 orders a second:** half are done within 59.0 ms with coroutines (69 MiB), 51.9 ms with two ordinary workers (119 MiB) and 45.9 ms with ten (588 MiB).

### The measurements

#### Orders a second

The queue is full before the workers may start, and what is measured is how fast they empty it. While one message waits for the database, another can compute; once the CPU is busy all the time, handling more at once does not help any more, and many processes make it slower. With twenty and more processes the trials, each on a machine of its own, differ much more than with coroutines: the brackets show the lowest and the highest.

| Workers | At once | Messages/s, same host | Messages/s, 250 µs away | Messages/s, 1 ms away |
|---|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 1 | 815 (813–834) | 325 (319–326) | 127 (126–128) |
| Symfony, coroutines (swoole-bundle) | 2 | 1,191 (1,170–1,204) | 629 (620–636) | 258 (255–258) |
| Symfony, coroutines (swoole-bundle) | 5 | 1,426 (1,423–1,468) | 1,210 (1,198–1,217) | 623 (617–623) |
| Symfony, coroutines (swoole-bundle) | 10 | 1,428 (1,424–1,462) | 1,358 (1,346–1,358) | 1,118 (1,109–1,121) |
| Symfony, coroutines (swoole-bundle) | 20 | 1,444 (1,423–1,477) | 1,374 (1,359–1,379) | 1,361 (1,342–1,371) |
| Symfony, coroutines (swoole-bundle) | 50 | 1,441 (1,430–1,444) | 1,362 (1,360–1,363) | 1,363 (1,332–1,372) |
| Symfony, messenger:consume processes | 1 | 919 (900–948) | 337 (335–337) | 129 (127–130) |
| Symfony, messenger:consume processes | 2 | 1,276 (1,223–1,310) | 628 (628–631) | 257 (250–258) |
| Symfony, messenger:consume processes | 5 | 1,458 (1,421–1,476) | 1,208 (1,208–1,212) | 618 (596–622) |
| Symfony, messenger:consume processes | 10 | 1,396 (1,377–1,405) | 1,354 (1,352–1,368) | 1,102 (970–1,113) |
| Symfony, messenger:consume processes | 20 | 1,288 (1,220–1,331) | 1,262 (1,235–1,335) | 1,126 (810–1,348) |
| Symfony, messenger:consume processes | 50 | 798 (773–835) | 976 (832–1,090) | 878 (611–926) |
| Symfony, --concurrency with child processes | 2 | 822 (807–832) | 528 (522–539) | 242 (233–243) |
| Symfony, --concurrency with child processes | 5 | 968 (965–969) | 871 (837–887) | 557 (507–558) |
| Symfony, --concurrency with child processes | 10 | 998 (979–1,006) | 944 (918–953) | 848 (696–851) |
| Symfony, --concurrency with child processes | 20 | 920 (899–981) | 946 (870–951) | 854 (610–886) |
| Symfony, --concurrency with child processes | 50 | 841 (829–911) | 794 (793–871) | 821 (596–828) |
| Symfony, --concurrency with threads (ext-parallel) | 2 | 840 (825–854) | 532 (529–544) | 243 (236–243) |
| Symfony, --concurrency with threads (ext-parallel) | 5 | 1,086 (1,066–1,102) | 919 (906–951) | 565 (546–567) |
| Symfony, --concurrency with threads (ext-parallel) | 10 | 1,271 (1,225–1,284) | 1,129 (1,121–1,155) | 914 (866–930) |
| Symfony, --concurrency with threads (ext-parallel) | 20 | 1,292 (1,272–1,303) | 1,240 (1,161–1,253) | 1,164 (1,022–1,181) |
| Symfony, --concurrency with threads (ext-parallel) | 50 | 1,291 (1,274–1,328) | 1,215 (1,209–1,246) | 1,219 (1,023–1,240) |
| Laravel, coroutines (Nitromethane) | 1 | 396 (395–405) | 147 (146–148) | 56 (54–57) |
| Laravel, coroutines (Nitromethane) | 2 | 564 (563–584) | 285 (284–287) | 113 (109–113) |
| Laravel, coroutines (Nitromethane) | 5 | 632 (629–635) | 537 (530–541) | 275 (270–277) |
| Laravel, coroutines (Nitromethane) | 10 | 633 (631–636) | 623 (617–630) | 496 (486–500) |
| Laravel, coroutines (Nitromethane) | 20 | 633 (627–637) | 625 (625–630) | 633 (603–639) |
| Laravel, coroutines (Nitromethane) | 50 | 632 (632–633) | 627 (625–633) | 632 (605–636) |
| Laravel, queue:work processes | 1 | 447 (444–459) | 153 (151–154) | 57 (55–57) |
| Laravel, queue:work processes | 2 | 552 (549–557) | 285 (283–287) | 113 (111–113) |
| Laravel, queue:work processes | 5 | 554 (544–561) | 482 (476–488) | 268 (266–269) |
| Laravel, queue:work processes | 10 | 524 (478–534) | 520 (440–522) | 426 (415–434) |
| Laravel, queue:work processes | 20 | 437 (372–484) | 464 (359–472) | 444 (403–458) |
| Laravel, queue:work processes | 50 | 319 (292–336) | 329 (262–352) | 321 (263–323) |

![](site/orders/charts/throughput.svg)

#### What they take

The same measurements with the database 250 µs away: the CPU time of a message, and what the container holds.

| Workers | At once | CPU per message | Peak RAM (MiB) | Processes | DB connections | Redis connections |
|---|---:|---:|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 1 | 0.69 ms | 79 | 4 | 1 | 1 |
| Symfony, coroutines (swoole-bundle) | 2 | 0.67 ms | 82 | 4 | 2 | 1 |
| Symfony, coroutines (swoole-bundle) | 5 | 0.67 ms | 83 | 4 | 5 | 1 |
| Symfony, coroutines (swoole-bundle) | 10 | 0.65 ms | 84 | 4 | 10 | 1 |
| Symfony, coroutines (swoole-bundle) | 20 | 0.65 ms | 85 | 4 | 20 | 1 |
| Symfony, coroutines (swoole-bundle) | 50 | 0.65 ms | 86 | 4 | 23 | 1 |
| Symfony, messenger:consume processes | 1 | 0.55 ms | 39 | 1 | 1 | 1 |
| Symfony, messenger:consume processes | 2 | 0.63 ms | 78 | 2 | 2 | 2 |
| Symfony, messenger:consume processes | 5 | 0.68 ms | 192 | 5 | 5 | 5 |
| Symfony, messenger:consume processes | 10 | 0.71 ms | 382 | 10 | 10 | 10 |
| Symfony, messenger:consume processes | 20 | 0.79 ms | 763 | 20 | 20 | 20 |
| Symfony, messenger:consume processes | 50 | 1.03 ms | 1,904 | 50 | 50 | 50 |
| Symfony, --concurrency with child processes | 2 | 1.03 ms | 125 | 3 | 2 | 1 |
| Symfony, --concurrency with child processes | 5 | 1.05 ms | 220 | 6 | 5 | 1 |
| Symfony, --concurrency with child processes | 10 | 0.99 ms | 380 | 11 | 10 | 1 |
| Symfony, --concurrency with child processes | 20 | 1.00 ms | 705 | 21 | 20 | 1 |
| Symfony, --concurrency with child processes | 50 | 1.20 ms | 1,658 | 51 | 50 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 2 | 1.01 ms | 66 | 1 | 2 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 5 | 0.97 ms | 70 | 1 | 5 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 10 | 0.80 ms | 75 | 1 | 10 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 20 | 0.74 ms | 88 | 1 | 20 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 50 | 0.76 ms | 129 | 1 | 50 | 1 |
| Laravel, coroutines (Nitromethane) | 1 | 1.72 ms | 69 | 1 | 1 | 2 |
| Laravel, coroutines (Nitromethane) | 2 | 1.61 ms | 69 | 1 | 2 | 3 |
| Laravel, coroutines (Nitromethane) | 5 | 1.59 ms | 69 | 1 | 5 | 5 |
| Laravel, coroutines (Nitromethane) | 10 | 1.56 ms | 69 | 1 | 10 | 6 |
| Laravel, coroutines (Nitromethane) | 20 | 1.56 ms | 70 | 1 | 18 | 7 |
| Laravel, coroutines (Nitromethane) | 50 | 1.56 ms | 70 | 1 | 16 | 7 |
| Laravel, queue:work processes | 1 | 1.40 ms | 61 | 1 | 1 | 1 |
| Laravel, queue:work processes | 2 | 1.66 ms | 120 | 2 | 2 | 2 |
| Laravel, queue:work processes | 5 | 1.84 ms | 295 | 5 | 5 | 5 |
| Laravel, queue:work processes | 10 | 1.91 ms | 588 | 10 | 10 | 10 |
| Laravel, queue:work processes | 20 | 2.15 ms | 1,174 | 20 | 20 | 20 |
| Laravel, queue:work processes | 50 | 3.04 ms | 2,933 | 50 | 50 | 50 |

![](site/orders/charts/cost.svg)

#### How long a message takes

100 orders a second for 30 seconds, the database 250 µs away, and the time from sending a message to its being done. No setup is busy with that: this is a queue on a normal day. Most of the difference is how a worker waits for the next message. A Laravel worker that finds the queue empty looks again after 100 ms (`--sleep=0.1`), so a message waits for that. A Messenger worker reads its Redis stream with a blocking read, and gets most messages the moment they are sent; when that read ends without one it sleeps for 100 ms as well, which is the p99 of the ordinary workers.

| Workers | At once | p50 | p99 | CPU per message | Peak RAM (MiB) |
|---|---:|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 10 | 2.8 ms | 11 ms | 0.94 ms | 84 |
| Symfony, messenger:consume processes | 2 | 2.9 ms | 97 ms | 0.79 ms | 78 |
| Symfony, messenger:consume processes | 10 | 2.9 ms | 85 ms | 1.09 ms | 382 |
| Symfony, --concurrency with child processes | 10 | 3.0 ms | 9 ms | 1.39 ms | 384 |
| Symfony, --concurrency with threads (ext-parallel) | 10 | 3.0 ms | 12 ms | 1.38 ms | 83 |
| Laravel, coroutines (Nitromethane) | 10 | 59.0 ms | 111 ms | 1.73 ms | 69 |
| Laravel, queue:work processes | 2 | 51.9 ms | 104 ms | 1.78 ms | 119 |
| Laravel, queue:work processes | 10 | 45.9 ms | 95 ms | 2.53 ms | 588 |

![](site/orders/charts/arrivals.svg)

#### Ordinary workers without OPcache

All setups above run with OPcache and its tracing JIT. PHP's command line has both off unless they are turned on, so many workers run without. Ten at once, the database 250 µs away:

| Workers | OPcache and JIT | Messages/s | CPU per message | Peak RAM (MiB) |
|---|---|---:|---:|---:|
| Symfony, messenger:consume processes | on | 1,354 (1,352–1,368) | 0.71 ms | 382 |
| Symfony, messenger:consume processes | off | 1,241 (1,224–1,258) | 0.79 ms | 233 |
| Symfony, --concurrency with child processes | on | 944 (918–953) | 0.99 ms | 380 |
| Symfony, --concurrency with child processes | off | 867 (834–871) | 1.09 ms | 229 |
| Laravel, queue:work processes | on | 520 (440–522) | 1.91 ms | 588 |
| Laravel, queue:work processes | off | 467 (438–483) | 2.12 ms | 350 |

Medians of 3 trials, with the lowest and highest in brackets where they differ. A measurement counts only if every message was handled exactly once and every order has the right total, which the database computes again by itself. The workers are booted, connected and warmed up with at least 500 orders first. MySQL, Redis and the sender are on other CPUs than the workers. Redis is on the same host throughout: only the database moves away. Memory is the container's peak, processes are its PHP processes, and CPU is all the container used, divided by its messages.

<!-- ORDER_RESULTS_END -->

## Workers against coroutines

What coroutines change, measured on applications that run both ways: the Symfony application on Swoole, FrankenPHP and swoole-bundle (coroutines off and on), both through ORM projections and with Doctrine entities, and the Laravel application with Eloquent on Octane (FrankenPHP and Swoole) and Nitromethane. In these runs every request also reads half a megabyte from MySQL (`BENCHMARK_PAYLOAD=heavy`), so that a request in flight holds real data in memory. The [workflow](.github/workflows/workers.yml) measures a sweep of worker counts, throughput as the database gets further away, and the same arrival rate for every runner.

<!-- COROUTINE_RESULTS_START -->

Latest complete run: [GitHub Actions #51094377642](https://github.com/symfony-swoole/framework-benchmarks/actions/runs/51094377642). [The same results as one page](https://symfony-swoole.github.io/framework-benchmarks/coroutines/).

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

![](site/coroutines/charts/light-symfony-orm-projections-workers-0us.svg)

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

![](site/coroutines/charts/light-symfony-doctrine-entities-full-orm-workers-0us.svg)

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

![](site/coroutines/charts/light-laravel-eloquent-full-orm-workers-0us.svg)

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

![](site/coroutines/charts/light-symfony-orm-projections-workers-250us.svg)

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

![](site/coroutines/charts/light-symfony-doctrine-entities-full-orm-workers-250us.svg)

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

![](site/coroutines/charts/light-laravel-eloquent-full-orm-workers-250us.svg)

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

![](site/coroutines/charts/light-symfony-orm-projections-latency.svg)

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

![](site/coroutines/charts/light-symfony-doctrine-entities-full-orm-latency.svg)

#### Database latency: Laravel, Eloquent (full ORM)

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 419 / 618 | 422 / 619 | 421 / 617 | 424 / 618 | 418 / 605 |
| Laravel + Octane (Swoole) | 1 | 291 / 385 | 192 / 313 | 101 / 189 | 59 / 118 | 27 / 55 |
| Laravel + Octane (Swoole) | 8 | 282 / 371 | 283 / 352 | 287 / 348 | 257 / 338 | 181 / 319 |
| Laravel + Octane (FrankenPHP) | 1 | 307 / 486 | 203 / 364 | 104 / 198 | 61 / 124 | 27 / 57 |
| Laravel + Octane (FrankenPHP) | 8 | 326 / 486 | 337 / 501 | 321 / 488 | 290 / 472 | 199 / 390 |

![](site/coroutines/charts/light-laravel-eloquent-full-orm-latency.svg)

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

![](site/coroutines/charts/light-symfony-orm-projections-load.svg)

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

![](site/coroutines/charts/light-symfony-doctrine-entities-full-orm-load.svg)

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

![](site/coroutines/charts/light-laravel-eloquent-full-orm-load.svg)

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

![](site/coroutines/charts/heavy-symfony-orm-projections-workers-0us.svg)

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

![](site/coroutines/charts/heavy-symfony-doctrine-entities-full-orm-workers-0us.svg)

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

![](site/coroutines/charts/heavy-laravel-eloquent-full-orm-workers-0us.svg)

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

![](site/coroutines/charts/heavy-symfony-orm-projections-workers-250us.svg)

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

![](site/coroutines/charts/heavy-symfony-doctrine-entities-full-orm-workers-250us.svg)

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

![](site/coroutines/charts/heavy-laravel-eloquent-full-orm-workers-250us.svg)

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

![](site/coroutines/charts/heavy-symfony-orm-projections-latency.svg)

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

![](site/coroutines/charts/heavy-symfony-doctrine-entities-full-orm-latency.svg)

#### Database latency: Laravel, Eloquent (full ORM)

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 328 / 478 | 335 / 479 | 335 / 480 | 331 / 487 | 333 / 475 |
| Laravel + Octane (Swoole) | 1 | 221 / 304 | 148 / 245 | 77 / 145 | 45 / 90 | 21 / 42 |
| Laravel + Octane (Swoole) | 8 | 212 / 270 | 227 / 265 | 210 / 282 | 198 / 276 | 143 / 240 |
| Laravel + Octane (FrankenPHP) | 1 | 238 / 373 | 156 / 284 | 77 / 152 | 47 / 94 | 21 / 43 |
| Laravel + Octane (FrankenPHP) | 8 | 270 / 377 | 269 / 403 | 249 / 384 | 232 / 371 | 157 / 300 |

![](site/coroutines/charts/heavy-laravel-eloquent-full-orm-latency.svg)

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

![](site/coroutines/charts/heavy-symfony-orm-projections-load.svg)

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

![](site/coroutines/charts/heavy-symfony-doctrine-entities-full-orm-load.svg)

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

![](site/coroutines/charts/heavy-laravel-eloquent-full-orm-load.svg)

⚠ A trial had failed requests or errors.

<!-- COROUTINE_RESULTS_END -->

## Methodology

| Resource | Allocation |
| --- | --- |
| Application | 1 or 2 vCPU / 4 GiB |
| Database | 2 vCPU / 4 GiB |
| Load generator | 1 vCPU (zrk 3.0.5), shared with the database |

- Identical datasets and API contracts.
- Every request runs several statements, and one request in ten writes. The mix is 50% latest feed page, 20% next page, 10% previous page, 10% chirp detail and 10% likes:
  - `GET /api/v1/chirps`: the count, the page of 50 chirps and that page's authors (3 SELECTs).
  - `GET /api/v1/chirps/{id}`: the chirp, its author and how many chirps the author has (3 SELECTs).
  - `POST /api/v1/chirps/{id}/likes`: one more like, counted in the database (1 UPDATE), then the chirp as above (3 SELECTs). The reads that follow return it.
- The contract check reads MySQL's statement counters around each endpoint, so a runner that joins, caches or skips a statement fails, and it checks that a like given by one request is read by the next.
- MySQL commits without waiting for the disk (`innodb_flush_log_at_trx_commit=2`, `sync_binlog=0`), so the likes measure the runners and not the host's storage.
- 15-second warmup, 60-second measurements, three repetitions on parallel runners.
- Closed-loop throughput with 40 concurrent clients and no RPS cap; fixed-rate latency at 50 RPS.
- Median RPS, p50/p95/p99 latency, CPU per request and peak memory.

Symfony + TrueAsync uses Symfony 8.2, Spawn 0.2.3 and TrueAsync 1.1.0 (PHP 8.6 development build), with one native server worker, function JIT and Spawn’s PDO pool. Both ORM scalar projections and DBAL reuse the existing Symfony application.

Symfony + swoole-bundle uses the same application on [swoole-bundle](https://github.com/symfony-swoole/swoole-bundle) 0.38.0 with coroutines enabled, on PHP 8.6 (Debian): one OpenSwoole 26.11.1 worker per application CPU in reactor mode, each serving up to 50 requests at once from up to 50 pooled Doctrine connections that it keeps between requests. Its resetter bundle checks a connection at most once in 20 seconds rather than with a ping before every request.

Symfony + swoole-bundle (no coroutines) is the same image built with coroutines off: four blocking workers, like Symfony + Swoole, each with one Doctrine connection. The master process hands every request to a worker that is idle (process mode, preemptive dispatch), as blocking workers need. The two swoole-bundle runners differ only in coroutines.

Laravel + Octane (Swoole) runs the Laravel application on Octane's Swoole server (Swoole 6.2.6, PHP 8.5): four blocking workers, one request each, tracing JIT.

Laravel + Nitromethane runs the same application on [Nitromethane](https://github.com/symfony-swoole/laravel-nitromethane) (its master branch) with coroutines: one OpenSwoole 26.11.1 worker per application CPU, each serving up to 50 requests at once from up to 50 pooled connections, PHP 8.5 on Debian, tracing JIT.

Symfony + PHP-FPM runs the same application on nginx and PHP-FPM (PHP 8.5): a fixed number of workers, a unix socket, OPcache with the container preloaded, tracing JIT, and database connections each worker keeps. FPM boots the kernel for every request. Symfony PHP is FrankenPHP in classic mode, which does the same without FPM.

The queue workers ([`k6/run-queues.py`](k6/run-queues.py)) are applications of their own: [`symfony-messenger`](symfony-messenger) for the four Symfony setups, and [`laravel-queue`](laravel-queue), which adds a job to the Laravel application. All run on PHP 8.6 on Debian, the threads on its thread-safe build, and take their messages from one Redis: a stream for Messenger, lists for Laravel, as each framework's Redis transport does. The workers share one CPU; MySQL, Redis, the slow service and the sender are on others. A backlog is queued while the workers' container is paused, so they start on a full queue, already booted. The coroutine consumer has no `max_service_instances`: with the concurrency plus one, which the bundle's documentation gives as the least, it handled one message fewer at once than `--concurrency` says. Not measured: Horizon, whose workers are `queue:work` processes.

With ordinary messages ([`k6/run-orders.py`](k6/run-orders.py)) the database holds 10,000 orders of five lines, 2,000 products and 1,000 customers, the same in every run. Doctrine reads an order with two queries, which join, and Eloquent with four, one a relation, as each is commonly used; both save it in a transaction. To be further away, the database answers through [`delayproxy`](delayproxy), which holds each reply for 250 µs or 1 ms. After each measurement the database computes every total again, and one that differs from the model's fails the run.

## Multi-CPU profile

The [multi-CPU workflow](.github/workflows/multicpu.yml) compares 1 and 2 application vCPUs on the same free four-vCPU runner, with the application on one core (its first thread, or both), and MySQL on the other core with zrk 3.0.5 on that core's second thread. The runner's four vCPUs are two cores of two threads, numbered differently from one CPU model to another, so the CPUs are chosen from the machine's own core layout and the application never shares a core with the database. MySQL has two CPUs because every request runs several statements: on one, the database and not the runner would set the pace of the fastest runners. zrk needs about a tenth of a CPU and shares the second one. Both profiles use the same 40 concurrent connections and 50 RPS fixed-rate latency test. Full response contract validation runs before each measurement; during load zrk checks status, gzip and content type. Vary is checked in the full contract because zrk’s Lua API collapses repeated header fields. Generator and database utilization are reported, and trials with either reaching 85% of what it may use are flagged as potentially limited. Three repetitions run in parallel, each comparing all selected variants sequentially on the same runner: first the complete 1-vCPU pass, then the complete 2-vCPU pass. In both passes zrk stays on one CPU with one load thread; the unused CPU in the single-core pass remains outside the application, database and generator allocations. The combined report has separate ORM and Raw SQL tables, with every value shown as `1 vCPU / 2 vCPU`. Previous single-core k6 results are available in the [historical benchmark run](https://github.com/ihxnnxs/framework-benchmarks/actions/runs/48231214173).

## Database latency

On one host, an application reaches its MySQL in a few microseconds, so a query costs only the CPU it takes. In
production the database is another server: in one data center, or one availability zone of a cloud, a round trip is
about 100–500 µs. A runtime that blocks a worker on every query loses that time on each request; one that serves
other requests while a query is in flight, with coroutines or an event loop, does not.

[`compose.latency.yaml`](compose.latency.yaml) puts [`delayproxy`](delayproxy/delayproxy.c) in front of every
database. It holds each reply for `DELAY_US` microseconds (250 by default), and no application's settings change:

```bash
python3 k6/run-multicpu.py --variants all --db-latency-us 250
DELAY_US=250 docker compose -f compose.yaml -f compose.latency.yaml up -d symfony
```

Both workflows measure every runner twice, each on runners of its own: as it is, and with a 250 µs round trip
(their `db_latency_us` input; 0 skips it). Each summary, and the published results, then have a second set of
table with the latency. GitHub's runners differ in CPU, so the two halves of a shard can land on different machines:
compare rankings within a table, or dispatch the multi-CPU workflow with `same_runner`, which measures both latencies
back to back on each runner (`--db-latency-us 0,250`) and takes twice as long. The proxy shares the database's CPU and logs every ten seconds how late its replies went out. It sleeps on a timer until a reply is due;
on a virtual machine whose timers wake up late, `SPIN=1` makes it busy-poll instead, which uses a CPU.

## Rules

- Production-grade implementations must use normal HTTP routing, request handling and JSON serialization.
- Each request must query the database. Hardcoded responses and caching query results or HTTP responses are prohibited.
- Every implementation must pass response validation, including JSON, gzip, all 200 seeded records and live database updates.
- **Full ORM:** the ORM hydrates its entities or models (Doctrine entities, Eloquent models, ...) and the response is made from them. **ORM (projections):** the ORM's query API, read as scalar projections or arrays without hydrating objects. **Raw SQL / Query Builder:** direct SQL, DBAL and query builders. Results are ranked separately.
- Prepared statements, connection pools, JIT, eager loading and production-safe framework optimizations are allowed.
- Within each repetition, all implementations run sequentially on the same runner.
- Failed requests, checks or dropped iterations invalidate a trial.

## Contributing

All languages, frameworks and runtimes are welcome. Submit a [pull request](https://github.com/ihxnnxs/framework-benchmarks/pulls) with your implementation, Docker configuration and an entry in [`benchmarks.json`](benchmarks.json) declaring `orm` or `raw`. GitHub Actions automatically validates and benchmarks new or changed implementations.

## Run locally

```bash
python3 k6/run-multicpu.py --variants all
```

Requirements: Linux, Docker, cgroup v2, four available CPU cores and zrk 3.0.5.

The queue workers need no zrk, and 12 GiB of memory:

```bash
python3 k6/run-queues.py                             # three trials, over two hours; results/queues/summary.md
python3 k6/run-queues.py --trials 1 --only backlog:http --workers 100
python3 k6/run-orders.py                             # the same workers with ordinary messages; results/orders/summary.md
```

A run that was stopped goes on where it was. On a Mac, run it in a container that sees the Docker host's processes and cgroups:

```bash
printf 'FROM docker:cli\nRUN apk add --no-cache python3 util-linux\n' | docker build -t queues-harness -
docker run --rm --privileged --pid=host --cgroupns=host -v /sys/fs/cgroup:/sys/fs/cgroup:ro \
    -v /var/run/docker.sock:/var/run/docker.sock -v "$PWD:$PWD" -w "$PWD" queues-harness python3 k6/run-queues.py
```

Based on [Laravel's original benchmark](https://github.com/laravel/laravel-framework-benchmarking-2026). [Historical results](https://github.com/ihxnnxs/framework-benchmarks/blob/9207832/README.md#reproduce-the-http-benchmarks).
