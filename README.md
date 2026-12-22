# Framework Benchmarks

An open, community-driven benchmark project comparing web frameworks, runtimes, and programming languages under identical workloads and resource constraints.

Explore the results on the [benchmark site](https://symfony-swoole.github.io/framework-benchmarks/):

- [All runners on 1 and 2 CPUs](https://symfony-swoole.github.io/framework-benchmarks/cpu/), as charts and interactive tables
- [When your app has to wait](https://symfony-swoole.github.io/framework-benchmarks/waiting/), as charts and tables
- [Workers against coroutines](https://symfony-swoole.github.io/framework-benchmarks/coroutines/), as charts and tables

[![Benchmarks](https://github.com/symfony-swoole/framework-benchmarks/actions/workflows/multicpu.yml/badge.svg)](https://github.com/symfony-swoole/framework-benchmarks/actions/workflows/multicpu.yml)

## Results

<!-- BENCHMARK_RESULTS_START -->

Latest complete benchmark: [GitHub Actions #50923606376](https://github.com/symfony-swoole/framework-benchmarks/actions/runs/50923606376).

All paired values are **1 vCPU / 2 vCPU**. Ranked by 1 vCPU throughput.

### Full ORM (entities / models)

| Framework/runtime | RPS | p50 (ms) | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Laravel Rust | 1698.5 / 2205.6 | 23.13 / 17.75 | 30.18 / 25.26 | 33.62 / 30.58 | 0.589 / 0.894 | 34.8 / 66.3 | 1.65 / 1.91 | 7.4 / 11.6 | 58.4 / 81.1 |
| Laravel Go | 1322.9 / 1627.3 | 28.68 / 23.45 | 47.44 / 38.42 | 57.33 / 46.64 | 0.756 / 1.202 | 36.7 / 66.8 | 2.41 / 2.55 | 5.9 / 8.6 | 69.1 / 87.8 |
| Symfony + Swoole (objects) | 941.3 / 1237.6 | 22.73 / 16.46 | 77.41 / 54.61 | 121.25 / 100.00 | 1.053 / 1.483 | 58.0 / 58.3 | 2.39 / 2.37 | 4.7 / 6.8 | 36.2 / 48.1 |
| Symfony + swoole-bundle (no coroutines, entities) | 904.8 / 1246.8 | 29.98 / 24.15 | 106.14 / 71.39 | 123.10 / 86.94 | 1.105 / 1.569 | 68.9 / 69.0 | 2.36 / 2.56 | 4.4 / 6.7 | 34.3 / 49.7 |
| Symfony + swoole-bundle (coroutines, entities) | 868.5 / 1222.1 | 44.40 / 32.25 | 55.76 / 45.65 | 59.31 / 51.57 | 1.152 / 1.184 | 78.5 / 90.3 | 2.53 / 2.44 | 4.3 / 4.4 | 33.8 / 38.9 |
| Symfony + FrankenPHP (objects) | 794.7 / 1008.0 | 50.13 / 39.50 | 58.13 / 43.28 | 63.02 / 45.58 | 1.257 / 1.967 | 91.7 / 84.5 | 2.85 / 3.16 | 3.8 / 5.7 | 28.7 / 40.4 |
| Webman + Fiber | 596.6 / 817.3 | 57.94 / 44.78 | 122.40 / 87.26 | 138.94 / 102.50 | 1.677 / 2.436 | 78.7 / 84.0 | 3.37 / 3.34 | 3.0 / 4.6 | 25.9 / 35.3 |
| Webman + Swoole | 590.1 / 795.3 | 52.94 / 49.58 | 117.28 / 72.99 | 131.26 / 85.34 | 1.695 / 2.510 | 89.1 / 94.1 | 3.39 / 3.60 | 2.9 / 4.5 | 27.3 / 36.3 |
| Webman + Swow | 572.6 / 758.0 | 58.06 / 51.76 | 102.30 / 76.38 | 120.99 / 92.51 | 1.747 / 2.633 | 86.2 / 93.0 | 3.72 / 3.53 | 2.8 / 4.3 | 26.2 / 33.5 |
| [FastLara](https://github.com/FastLara/laravel) | 545.3 / 691.8 | 72.99 / 57.58 | 81.12 / 62.03 | 86.24 / 64.59 | 1.824 / 2.839 | 107.8 / 102.3 | 3.14 / 4.03 | 2.6 / 4.2 | 34.4 / 44.9 |
| Symfony PHP (objects) | 417.5 / 554.5 | 95.39 / 71.90 | 106.08 / 77.22 | 112.99 / 80.29 | 2.392 / 3.584 | 90.7 / 100.4 | 4.57 / 5.09 | 2.3 / 3.4 | 19.0 / 25.2 |
| Hypervel + Swoole | 356.1 / 389.0 | 120.35 / 175.30 | 141.89 / 202.43 | 148.80 / 210.37 | 2.812 / 4.864 | 93.5 / 94.2 | 4.59 / 4.83 | 2.2 / 2.6 | 24.2 / 25.6 |
| Yii3 + FrankenPHP | 319.5 / 394.9 | 124.58 / 101.09 | 136.26 / 109.09 | 143.17 / 113.50 | 3.126 / 5.039 | 65.1 / 66.5 | 4.69 / 6.05 | 2.1 / 3.1 | 15.1 / 18.1 |
| Laravel + Nitromethane (coroutines) | 267.1 / 338.7 | 148.80 / 116.70 | 156.74 / 131.65 | 162.50 / 138.56 | 3.748 / 5.901 | 126.3 / 138.5 | 5.61 / 5.22 | 1.5 / 1.9 | 19.0 / 22.3 |
| Laravel + Octane (FrankenPHP) | 235.7 / 269.9 | 168.90 / 148.03 | 184.00 / 157.89 | 195.39 / 164.67 | 4.239 / 7.384 | 155.2 / 158.7 | 5.81 / 7.45 | 1.2 / 1.6 | 16.3 / 17.8 |
| FastLara (classic) | 195.1 / 242.6 | 203.84 / 164.16 | 223.04 / 177.47 | 238.02 / 184.38 | 5.105 / 8.187 | 75.3 / 80.2 | 7.44 / 8.88 | 1.3 / 1.6 | 17.3 / 21.0 |
| Laravel + Octane (Swoole) | 181.9 / 233.6 | 168.26 / 107.10 | 370.56 / 336.51 | 396.16 / 386.69 | 5.496 / 8.527 | 180.8 / 180.9 | 7.37 / 7.55 | 1.3 / 1.7 | 13.7 / 16.7 |
| Tempest + FrankenPHP | 176.2 / 186.1 | 225.98 / 214.85 | 239.94 / 223.04 | 253.50 / 229.06 | 5.663 / 10.366 | 81.5 / 88.0 | 7.89 / 8.36 | 1.3 / 1.5 | 10.0 / 10.7 |
| Laravel PHP (classic) | 138.0 / 173.1 | 289.15 / 230.85 | 316.80 / 245.31 | 331.65 / 252.48 | 7.238 / 11.516 | 73.4 / 77.1 | 10.34 / 10.81 | 1.1 / 1.4 | 14.1 / 15.8 |

### ORM (projections)

| Framework/runtime | RPS | p50 (ms) | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Symfony + Swoole | 1644.7 / 2439.8 | 15.78 / 15.44 | 43.73 / 27.86 | 62.86 / 48.72 | 0.606 / 0.734 | 57.2 / 57.0 | 1.82 / 1.78 | 7.8 / 12.1 | 60.3 / 96.9 |
| Symfony + swoole-bundle (no coroutines) | 1462.2 / 2182.9 | 18.65 / 14.33 | 60.50 / 42.45 | 69.47 / 53.62 | 0.683 / 0.838 | 68.4 / 68.4 | 1.91 / 1.94 | 6.8 / 10.7 | 53.6 / 86.8 |
| Symfony + swoole-bundle (coroutines) | 1462.2 / 2335.3 | 26.60 / 13.84 | 33.23 / 24.17 | 34.06 / 26.66 | 0.684 / 0.851 | 74.6 / 84.2 | 1.74 / 1.95 | 6.8 / 11.7 | 52.7 / 91.4 |
| Symfony + TrueAsync (Spawn) | 1387.3 / 1387.0 | 27.83 / 27.83 | 36.66 / 36.69 | 38.38 / 38.35 | 0.721 / 0.721 | 58.3 / 58.1 | 2.22 / 2.16 | 6.8 / 6.8 | 54.6 / 54.6 |
| Symfony + FrankenPHP | 1314.5 / 1785.9 | 30.31 / 22.15 | 37.58 / 25.24 | 41.55 / 27.85 | 0.759 / 1.094 | 104.0 / 84.8 | 2.17 / 2.36 | 5.3 / 9.6 | 38.9 / 68.9 |
| Symfony PHP | 510.1 / 703.0 | 78.18 / 56.72 | 86.62 / 61.17 | 92.13 / 63.79 | 1.958 / 2.818 | 93.2 / 82.5 | 3.37 / 4.28 | 2.4 / 4.0 | 21.6 / 30.2 |

### Raw SQL / Query Builder

| Framework/runtime | RPS | p50 (ms) | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Webman + Fiber | 2076.0 / 2696.6 | 18.98 / 7.80 | 35.18 / 26.46 | 38.90 / 30.54 | 0.481 / 0.686 | 60.8 / 81.2 | 1.64 / 1.82 | 9.5 / 14.0 | 79.2 / 107.8 |
| Symfony + Swoole (DBAL) | 2000.8 / 2724.5 | 20.49 / 6.85 | 35.18 / 29.35 | 62.80 / 53.39 | 0.479 / 0.574 | 51.0 / 51.5 | 1.65 / 1.61 | 9.5 / 14.0 | 78.3 / 111.0 |
| Webman + Swoole | 1888.5 / 2844.0 | 19.67 / 13.35 | 36.88 / 25.03 | 39.89 / 31.27 | 0.529 / 0.665 | 83.4 / 119.1 | 1.76 / 1.86 | 8.4 / 13.9 | 74.8 / 121.2 |
| Symfony + swoole-bundle (coroutines, DBAL) | 1837.1 / 2942.2 | 21.14 / 14.71 | 26.50 / 22.52 | 27.06 / 26.71 | 0.544 / 0.664 | 68.9 / 78.5 | 1.60 / 1.71 | 8.7 / 15.1 | 69.8 / 128.9 |
| Symfony + TrueAsync (Spawn, DBAL) | 1810.5 / 1816.3 | 21.30 / 21.26 | 28.12 / 28.07 | 29.64 / 29.61 | 0.552 / 0.551 | 52.2 / 52.4 | 1.95 / 1.88 | 8.9 / 8.7 | 70.0 / 69.2 |
| Webman + Swow | 1796.7 / 2715.1 | 19.94 / 13.82 | 37.78 / 26.18 | 40.72 / 32.58 | 0.556 / 0.702 | 75.2 / 115.4 | 1.89 / 1.87 | 8.0 / 13.6 | 71.7 / 119.0 |
| Symfony + swoole-bundle (no coroutines, DBAL) | 1793.8 / 2510.1 | 14.47 / 13.64 | 59.15 / 35.73 | 69.60 / 42.48 | 0.545 / 0.667 | 61.0 / 61.2 | 1.53 / 1.65 | 8.8 / 12.3 | 69.5 / 101.7 |
| Symfony + FrankenPHP (DBAL) | 1542.2 / 2131.7 | 25.69 / 18.49 | 32.01 / 21.51 | 35.63 / 23.66 | 0.642 / 0.893 | 92.3 / 76.1 | 1.95 / 2.10 | 7.5 / 11.2 | 59.5 / 84.5 |
| Laravel Go (Query Builder) | 1370.5 / 1690.7 | 27.61 / 22.54 | 45.78 / 37.10 | 55.06 / 44.78 | 0.729 / 1.158 | 39.7 / 67.5 | 2.03 / 2.51 | 6.1 / 9.1 | 70.2 / 89.8 |
| Symfony PHP (DBAL) | 787.2 / 1120.3 | 50.48 / 35.50 | 57.78 / 39.02 | 62.45 / 41.33 | 1.259 / 1.739 | 94.0 / 80.3 | 2.88 / 3.27 | 4.0 / 6.3 | 34.6 / 49.4 |
| Laravel + Nitromethane (coroutines, projection) | 728.2 / 1113.4 | 54.45 / 35.57 | 57.74 / 40.37 | 60.59 / 42.67 | 1.369 / 1.793 | 159.2 / 191.1 | 2.96 / 2.95 | 3.7 / 6.0 | 47.5 / 71.8 |
| FastLara (projection) | 681.6 / 931.3 | 58.32 / 42.64 | 65.89 / 46.77 | 70.69 / 49.84 | 1.455 / 2.081 | 102.7 / 101.7 | 3.36 / 3.49 | 3.6 / 5.5 | 43.1 / 60.7 |
| Laravel + Octane (FrankenPHP, projection) | 583.6 / 795.6 | 67.94 / 50.03 | 77.47 / 54.13 | 85.09 / 56.85 | 1.703 / 2.460 | 151.4 / 150.4 | 3.55 / 2.91 | 3.1 / 4.2 | 38.2 / 50.8 |
| Laravel + Octane (Swoole, projection) | 536.0 / 777.8 | 54.99 / 36.21 | 187.58 / 140.22 | 221.89 / 162.11 | 1.851 / 2.481 | 175.0 / 175.3 | 3.12 / 2.85 | 3.0 / 4.5 | 35.0 / 51.5 |
| Tempest + FrankenPHP | 329.0 / 354.6 | 120.86 / 112.67 | 128.48 / 116.70 | 134.85 / 120.86 | 3.021 / 5.320 | 80.5 / 92.2 | 4.19 / 5.22 | 1.7 / 2.3 | 14.9 / 16.6 |

Every database reply held 250 µs, as a network round trip between servers in one data center or availability zone.

### Full ORM (entities / models), 250 µs database round trip

| Framework/runtime | RPS | p50 (ms) | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Laravel Rust | 3180.2 / 3850.8 | 12.08 / 10.09 | 16.70 / 14.48 | 19.37 / 17.69 | 0.314 / 0.505 | 34.5 / 62.1 | 2.58 / 2.70 | 6.9 / 9.2 | 50.7 / 69.9 |
| Laravel Go | 2341.1 / 2844.3 | 16.10 / 13.28 | 27.02 / 22.09 | 32.88 / 27.13 | 0.426 / 0.665 | 36.8 / 65.8 | 3.75 / 4.05 | 5.8 / 8.0 | 63.9 / 81.7 |
| Symfony + swoole-bundle (coroutines, entities) | 1293.7 / 1952.2 | 30.17 / 20.63 | 37.94 / 27.61 | 38.83 / 31.66 | 0.773 / 1.023 | 78.8 / 87.3 | 2.92 / 3.13 | 3.6 / 4.8 | 23.7 / 39.1 |
| Symfony + swoole-bundle (no coroutines, entities) | 1234.2 / 1622.3 | 26.87 / 22.74 | 78.75 / 51.22 | 100.13 / 65.23 | 0.779 / 0.988 | 68.7 / 68.8 | 2.90 / 2.93 | 3.3 / 4.0 | 20.7 / 29.3 |
| Symfony + FrankenPHP (objects) | 1108.6 / 1468.1 | 35.92 / 27.06 | 40.91 / 29.37 | 43.66 / 31.58 | 0.888 / 1.218 | 81.2 / 73.1 | 3.14 / 3.38 | 2.9 / 4.0 | 18.9 / 26.9 |
| Symfony + Swoole (objects) | 1024.3 / 1400.0 | 36.05 / 19.40 | 60.14 / 48.85 | 114.14 / 93.02 | 0.744 / 0.897 | 58.1 / 58.6 | 2.88 / 2.99 | 2.8 / 3.5 | 16.4 / 24.5 |
| Webman + Swoole | 950.5 / 1376.1 | 41.33 / 29.05 | 71.01 / 53.58 | 79.20 / 61.84 | 1.053 / 1.450 | 89.4 / 101.1 | 3.56 / 3.40 | 2.4 / 3.0 | 22.4 / 31.4 |
| Webman + Swow | 938.6 / 1337.5 | 41.55 / 28.62 | 67.17 / 53.68 | 78.24 / 67.81 | 1.066 / 1.494 | 86.4 / 93.0 | 3.39 / 3.58 | 2.3 / 2.9 | 22.6 / 30.3 |
| Webman + Fiber | 851.4 / 1195.2 | 43.66 / 30.54 | 84.06 / 58.70 | 95.97 / 65.95 | 1.152 / 1.531 | 79.5 / 83.8 | 3.58 / 3.53 | 2.5 / 3.1 | 17.3 / 25.5 |
| [FastLara](https://github.com/FastLara/laravel) | 655.0 / 866.4 | 60.82 / 45.94 | 65.42 / 48.88 | 68.32 / 51.82 | 1.416 / 1.847 | 94.6 / 109.1 | 4.87 / 4.98 | 2.2 / 2.6 | 17.4 / 23.0 |
| Hypervel + Swoole | 560.4 / 599.4 | 96.86 / 65.70 | 107.17 / 77.34 | 112.42 / 78.69 | 1.784 / 1.650 | 92.6 / 93.2 | 4.99 / 5.23 | 1.7 / 1.8 | 16.2 / 16.7 |
| Symfony PHP (objects) | 544.7 / 779.2 | 73.31 / 51.22 | 79.65 / 54.42 | 83.36 / 56.34 | 1.818 / 2.404 | 91.4 / 84.1 | 4.54 / 4.51 | 1.6 / 2.1 | 10.9 / 15.8 |
| Yii3 + FrankenPHP | 441.6 / 625.3 | 90.21 / 63.86 | 96.99 / 68.32 | 100.83 / 70.56 | 2.209 / 2.985 | 60.1 / 67.0 | 4.77 / 4.58 | 1.8 / 2.1 | 9.6 / 13.1 |
| Laravel + Nitromethane (coroutines) | 422.2 / 620.5 | 94.37 / 63.98 | 99.04 / 72.29 | 101.28 / 76.13 | 2.371 / 3.223 | 127.0 / 139.9 | 5.73 / 5.63 | 1.6 / 1.9 | 13.4 / 19.8 |
| Laravel + Octane (FrankenPHP) | 337.5 / 473.8 | 118.24 / 84.26 | 126.50 / 88.74 | 131.14 / 91.49 | 2.857 / 3.857 | 146.3 / 161.6 | 6.11 / 6.11 | 1.2 / 1.5 | 10.0 / 13.1 |
| Laravel + Octane (Swoole) | 289.9 / 375.0 | 132.03 / 82.91 | 303.23 / 262.53 | 362.37 / 290.69 | 3.376 / 4.948 | 180.7 / 180.8 | 7.03 / 6.91 | 1.1 / 1.2 | 8.9 / 10.8 |
| Tempest + FrankenPHP | 255.3 / 322.6 | 156.22 / 123.68 | 161.60 / 128.35 | 165.82 / 132.29 | 3.702 / 5.014 | 81.1 / 89.6 | 6.34 / 6.25 | 0.9 / 1.0 | 6.2 / 7.6 |
| FastLara (classic) | 240.6 / 349.9 | 165.95 / 114.08 | 175.94 / 119.52 | 180.67 / 123.04 | 3.782 / 5.114 | 78.0 / 80.5 | 7.85 / 8.06 | 0.8 / 1.1 | 9.0 / 12.5 |
| Laravel PHP (classic) | 201.0 / 287.9 | 198.98 / 138.69 | 211.01 / 145.22 | 216.90 / 149.18 | 4.715 / 6.439 | 74.6 / 78.9 | 8.89 / 8.65 | 0.8 / 1.0 | 8.0 / 10.6 |

### ORM (projections), 250 µs database round trip

| Framework/runtime | RPS | p50 (ms) | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 2241.4 / 3405.9 | 17.43 / 15.30 | 21.85 / 20.58 | 22.47 / 21.90 | 0.446 / 0.581 | 73.5 / 82.9 | 2.65 / 2.64 | 6.0 / 8.4 | 40.8 / 70.2 |
| Symfony + TrueAsync (Spawn) | 1952.4 / 1913.2 | 19.86 / 20.26 | 26.28 / 26.79 | 27.48 / 28.01 | 0.512 / 0.522 | 58.0 / 58.4 | 2.84 / 2.78 | 5.0 / 4.9 | 39.0 / 38.2 |
| Symfony + swoole-bundle (no coroutines) | 1828.7 / 2229.3 | 19.99 / 15.36 | 46.32 / 40.98 | 57.52 / 50.80 | 0.475 / 0.572 | 68.2 / 68.2 | 2.68 / 2.69 | 4.7 / 5.4 | 29.5 / 39.7 |
| Symfony + Swoole | 1753.3 / 1881.9 | 17.80 / 16.22 | 36.40 / 31.88 | 63.34 / 60.50 | 0.411 / 0.476 | 57.7 / 58.1 | 2.67 / 2.62 | 4.4 / 4.4 | 27.9 / 31.9 |
| Symfony + FrankenPHP | 1718.7 / 2124.9 | 23.06 / 18.63 | 26.71 / 20.60 | 29.18 / 22.97 | 0.559 / 0.750 | 79.6 / 75.9 | 2.75 / 2.79 | 4.4 / 5.3 | 28.4 / 38.1 |
| Symfony PHP | 616.8 / 886.5 | 64.69 / 44.98 | 70.88 / 48.05 | 74.59 / 50.61 | 1.608 / 2.091 | 86.8 / 82.1 | 4.13 / 4.57 | 1.6 / 2.4 | 12.0 / 17.4 |

### Raw SQL / Query Builder, 250 µs database round trip

| Framework/runtime | RPS | p50 (ms) | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Webman + Swoole | 3865.0 / 4732.6 | 9.82 / 7.91 | 17.54 / 14.36 | 21.43 / 18.38 | 0.258 / 0.392 | 93.9 / 114.3 | 2.39 / 2.61 | 8.7 / 12.2 | 76.1 / 110.2 |
| Webman + Swow | 3754.7 / 4641.9 | 10.15 / 8.10 | 18.07 / 14.71 | 22.01 / 18.71 | 0.265 / 0.403 | 90.1 / 109.4 | 2.45 / 2.58 | 8.3 / 11.6 | 74.1 / 105.2 |
| Symfony + swoole-bundle (coroutines, DBAL) | 2962.7 / 4302.3 | 13.18 / 12.48 | 16.57 / 16.44 | 17.06 / 18.36 | 0.337 / 0.437 | 68.9 / 79.3 | 2.56 / 2.81 | 8.2 / 11.4 | 57.9 / 92.9 |
| Symfony + TrueAsync (Spawn, DBAL) | 2583.4 / 2672.0 | 14.99 / 14.48 | 19.90 / 19.22 | 20.82 / 20.15 | 0.382 / 0.369 | 52.2 / 51.9 | 2.68 / 2.58 | 6.7 / 7.0 | 52.1 / 53.6 |
| Laravel Go (Query Builder) | 2473.8 / 2988.5 | 15.24 / 12.64 | 25.58 / 21.06 | 31.02 / 25.48 | 0.404 / 0.634 | 35.8 / 54.9 | 3.73 / 3.75 | 6.1 / 8.3 | 65.3 / 82.7 |
| Webman + Fiber | 2465.5 / 2863.4 | 14.89 / 8.68 | 28.74 / 29.18 | 31.86 / 54.70 | 0.309 / 0.411 | 55.7 / 58.5 | 2.64 / 2.65 | 6.4 / 7.1 | 42.0 / 51.0 |
| Symfony + swoole-bundle (no coroutines, DBAL) | 2090.2 / 2432.9 | 16.42 / 13.79 | 45.30 / 37.46 | 56.62 / 44.34 | 0.364 / 0.439 | 61.5 / 61.7 | 2.54 / 2.53 | 5.3 / 5.7 | 35.1 / 44.2 |
| Symfony + FrankenPHP (DBAL) | 2070.2 / 2378.8 | 19.11 / 16.63 | 21.98 / 18.36 | 24.06 / 21.03 | 0.445 / 0.600 | 73.0 / 67.0 | 2.48 / 2.51 | 5.3 / 6.0 | 35.2 / 43.9 |
| Symfony + Swoole (DBAL) | 1926.9 / 2036.4 | 19.29 / 9.48 | 37.10 / 31.77 | 49.49 / 61.33 | 0.308 / 0.361 | 51.4 / 51.7 | 2.45 / 2.48 | 4.8 / 5.1 | 31.6 / 34.9 |
| Laravel + Nitromethane (coroutines, projection) | 1040.4 / 1675.6 | 38.22 / 23.59 | 41.01 / 27.46 | 42.32 / 29.08 | 0.961 / 1.192 | 177.2 / 220.9 | 4.45 / 4.41 | 3.9 / 5.1 | 31.7 / 54.0 |
| Symfony PHP (DBAL) | 990.4 / 1320.2 | 40.21 / 30.10 | 44.02 / 32.36 | 46.45 / 34.93 | 0.933 / 1.213 | 79.5 / 75.7 | 3.36 / 3.68 | 2.7 / 3.5 | 19.2 / 25.7 |
| FastLara (projection) | 826.0 / 1042.9 | 48.18 / 38.13 | 52.05 / 40.66 | 54.74 / 44.05 | 1.072 / 1.394 | 90.4 / 98.3 | 4.62 / 4.33 | 2.8 / 3.0 | 22.3 / 28.1 |
| Laravel + Octane (FrankenPHP, projection) | 721.5 / 932.3 | 55.22 / 42.64 | 59.44 / 45.49 | 62.16 / 48.94 | 1.255 / 1.656 | 143.5 / 148.9 | 4.63 / 4.54 | 2.3 / 2.8 | 19.3 / 25.3 |
| Laravel + Octane (Swoole, projection) | 650.6 / 884.2 | 56.53 / 35.38 | 131.90 / 119.78 | 157.25 / 137.28 | 1.324 / 1.643 | 175.1 / 175.1 | 5.16 / 4.77 | 2.0 / 2.6 | 17.2 / 23.7 |
| Tempest + FrankenPHP | 425.9 / 510.9 | 93.60 / 78.05 | 97.63 / 82.08 | 100.77 / 86.62 | 2.032 / 2.720 | 75.3 / 95.7 | 4.55 / 4.22 | 1.3 / 1.5 | 8.8 / 10.4 |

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

| Runner | Workers | Service takes | Served/s | Gave up | p50 | p99 | CPU used | Peak RAM (MiB) | DB connections |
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

Every request calls a service that takes 2 seconds, and there are more and more users. "Of" is the most that many users could be served. A runner carries them while nobody gives up and half of the answers come within 0.5 seconds of the service's. Eight workers are left out: they serve four requests a second.

| Runner | Workers | Users | Served/s | Gave up | p50 | p99 | CPU used | Peak RAM (MiB) | DB connections |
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

| Runner | Workers | Service | Visitors served/s | Gave up | p50 | p99 | Peak RAM (MiB) |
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

| Runner | Workers | Service takes | Served/s | Gave up | p50 | p99 | CPU used | Peak RAM (MiB) | DB connections |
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

Every request calls a service that takes 2 seconds, and there are more and more users. "Of" is the most that many users could be served. A runner carries them while nobody gives up and half of the answers come within 0.5 seconds of the service's. Eight workers are left out: they serve four requests a second.

| Runner | Workers | Users | Served/s | Gave up | p50 | p99 | CPU used | Peak RAM (MiB) | DB connections |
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

| Runner | Workers | Service | Visitors served/s | Gave up | p50 | p99 | Peak RAM (MiB) |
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

Medians of three trials. A request that was given up counts with the time its user waited.

<!-- WAITING_RESULTS_END -->

## Workers against coroutines

What coroutines change, measured on applications that run both ways: the Symfony application on Swoole, FrankenPHP and swoole-bundle (coroutines off and on), both through ORM projections and with Doctrine entities, and the Laravel application with Eloquent on Octane (FrankenPHP and Swoole) and Nitromethane. In these runs every request also reads half a megabyte from MySQL (`BENCHMARK_PAYLOAD=heavy`), so that a request in flight holds real data in memory. The [workflow](.github/workflows/workers.yml) measures a sweep of worker counts, throughput as the database gets further away, and the same arrival rate for every runner.

<!-- COROUTINE_RESULTS_START -->

Latest complete run: [GitHub Actions #50930466524](https://github.com/symfony-swoole/framework-benchmarks/actions/runs/50930466524). [The same results as one page](https://symfony-swoole.github.io/framework-benchmarks/coroutines/).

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

![](site/coroutines/charts/light-symfony-orm-projections-workers-0us.svg)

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

![](site/coroutines/charts/light-symfony-doctrine-entities-full-orm-workers-0us.svg)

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

![](site/coroutines/charts/light-laravel-eloquent-full-orm-workers-0us.svg)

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

![](site/coroutines/charts/light-symfony-orm-projections-workers-250us.svg)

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

![](site/coroutines/charts/light-symfony-doctrine-entities-full-orm-workers-250us.svg)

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

![](site/coroutines/charts/light-laravel-eloquent-full-orm-workers-250us.svg)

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

![](site/coroutines/charts/light-symfony-orm-projections-latency.svg)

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

![](site/coroutines/charts/light-symfony-doctrine-entities-full-orm-latency.svg)

#### Database latency: Laravel, Eloquent (full ORM)

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 403 / 581 | 263 / 332 | 422 / 646 | 287 / 390 | 339 / 455 |
| Laravel + Octane (Swoole) | 1 | 278 / 372 | 132 / 207 | 103 / 190 | 56 / 108 | 28 / 54 |
| Laravel + Octane (Swoole) | 8 | 277 / 339 | 176 / 229 | 284 / 383 | 184 / 262 | 165 / 289 |
| Laravel + Octane (FrankenPHP) | 1 | 310 / 454 | 156 / 228 | 110 / 200 | 58 / 112 | 28 / 56 |
| Laravel + Octane (FrankenPHP) | 8 | 323 / 465 | 232 / 263 | 368 / 512 | 233 / 319 | 186 / 340 |

![](site/coroutines/charts/light-laravel-eloquent-full-orm-latency.svg)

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

![](site/coroutines/charts/light-symfony-orm-projections-load.svg)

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

![](site/coroutines/charts/light-symfony-doctrine-entities-full-orm-load.svg)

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

![](site/coroutines/charts/light-laravel-eloquent-full-orm-load.svg)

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

![](site/coroutines/charts/heavy-symfony-orm-projections-workers-0us.svg)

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

![](site/coroutines/charts/heavy-symfony-doctrine-entities-full-orm-workers-0us.svg)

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

![](site/coroutines/charts/heavy-laravel-eloquent-full-orm-workers-0us.svg)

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

![](site/coroutines/charts/heavy-symfony-orm-projections-workers-250us.svg)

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

![](site/coroutines/charts/heavy-symfony-doctrine-entities-full-orm-workers-250us.svg)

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

![](site/coroutines/charts/heavy-laravel-eloquent-full-orm-workers-250us.svg)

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

![](site/coroutines/charts/heavy-symfony-orm-projections-latency.svg)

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

![](site/coroutines/charts/heavy-symfony-doctrine-entities-full-orm-latency.svg)

#### Database latency: Laravel, Eloquent (full ORM)

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 290 / 397 | 326 / 473 | 336 / 485 | 295 / 400 | 291 / 362 |
| Laravel + Octane (Swoole) | 1 | 199 / 282 | 146 / 242 | 77 / 144 | 45 / 89 | 21 / 41 |
| Laravel + Octane (Swoole) | 8 | 186 / 257 | 201 / 251 | 217 / 279 | 175 / 264 | 136 / 225 |
| Laravel + Octane (FrankenPHP) | 1 | 228 / 308 | 160 / 282 | 81 / 153 | 47 / 92 | 21 / 43 |
| Laravel + Octane (FrankenPHP) | 8 | 244 / 315 | 264 / 375 | 270 / 384 | 222 / 319 | 155 / 266 |

![](site/coroutines/charts/heavy-laravel-eloquent-full-orm-latency.svg)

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

![](site/coroutines/charts/heavy-symfony-orm-projections-load.svg)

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

![](site/coroutines/charts/heavy-symfony-doctrine-entities-full-orm-load.svg)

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

Based on [Laravel's original benchmark](https://github.com/laravel/laravel-framework-benchmarking-2026). [Historical results](https://github.com/ihxnnxs/framework-benchmarks/blob/9207832/README.md#reproduce-the-http-benchmarks).
