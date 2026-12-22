# Framework Benchmarks

An open, community-driven benchmark project comparing web frameworks, runtimes, and programming languages under identical workloads and resource constraints.

[Explore the interactive benchmark tables](https://symfony-swoole.github.io/framework-benchmarks/).

[![Benchmarks](https://github.com/symfony-swoole/framework-benchmarks/actions/workflows/multicpu.yml/badge.svg)](https://github.com/symfony-swoole/framework-benchmarks/actions/workflows/multicpu.yml)

## Results

<!-- BENCHMARK_RESULTS_START -->

Latest complete benchmark: [GitHub Actions #50923606376](https://github.com/symfony-swoole/framework-benchmarks/actions/runs/50923606376).

All paired values are **1 vCPU / 2 vCPU**. Ranked by 1 vCPU throughput.

### Full ORM (entities / models)

| Framework/runtime | RPS | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Laravel Rust | 1698.5 / 2205.6 | 30.18 / 25.26 | 33.62 / 30.58 | 0.589 / 0.894 | 34.8 / 66.3 | 1.65 / 1.91 | 7.4 / 11.6 | 58.4 / 81.1 |
| Laravel Go | 1322.9 / 1627.3 | 47.44 / 38.42 | 57.33 / 46.64 | 0.756 / 1.202 | 36.7 / 66.8 | 2.41 / 2.55 | 5.9 / 8.6 | 69.1 / 87.8 |
| Symfony + Swoole (objects) | 941.3 / 1237.6 | 77.41 / 54.61 | 121.25 / 100.00 | 1.053 / 1.483 | 58.0 / 58.3 | 2.39 / 2.37 | 4.7 / 6.8 | 36.2 / 48.1 |
| Symfony + swoole-bundle (no coroutines, entities) | 904.8 / 1246.8 | 106.14 / 71.39 | 123.10 / 86.94 | 1.105 / 1.569 | 68.9 / 69.0 | 2.36 / 2.56 | 4.4 / 6.7 | 34.3 / 49.7 |
| Symfony + swoole-bundle (coroutines, entities) | 868.5 / 1222.1 | 55.76 / 45.65 | 59.31 / 51.57 | 1.152 / 1.184 | 78.5 / 90.3 | 2.53 / 2.44 | 4.3 / 4.4 | 33.8 / 38.9 |
| Symfony + FrankenPHP (objects) | 794.7 / 1008.0 | 58.13 / 43.28 | 63.02 / 45.58 | 1.257 / 1.967 | 91.7 / 84.5 | 2.85 / 3.16 | 3.8 / 5.7 | 28.7 / 40.4 |
| Webman + Fiber | 596.6 / 817.3 | 122.40 / 87.26 | 138.94 / 102.50 | 1.677 / 2.436 | 78.7 / 84.0 | 3.37 / 3.34 | 3.0 / 4.6 | 25.9 / 35.3 |
| Webman + Swoole | 590.1 / 795.3 | 117.28 / 72.99 | 131.26 / 85.34 | 1.695 / 2.510 | 89.1 / 94.1 | 3.39 / 3.60 | 2.9 / 4.5 | 27.3 / 36.3 |
| Webman + Swow | 572.6 / 758.0 | 102.30 / 76.38 | 120.99 / 92.51 | 1.747 / 2.633 | 86.2 / 93.0 | 3.72 / 3.53 | 2.8 / 4.3 | 26.2 / 33.5 |
| [FastLara](https://github.com/FastLara/laravel) | 545.3 / 691.8 | 81.12 / 62.03 | 86.24 / 64.59 | 1.824 / 2.839 | 107.8 / 102.3 | 3.14 / 4.03 | 2.6 / 4.2 | 34.4 / 44.9 |
| Symfony PHP (objects) | 417.5 / 554.5 | 106.08 / 77.22 | 112.99 / 80.29 | 2.392 / 3.584 | 90.7 / 100.4 | 4.57 / 5.09 | 2.3 / 3.4 | 19.0 / 25.2 |
| Hypervel + Swoole | 356.1 / 389.0 | 141.89 / 202.43 | 148.80 / 210.37 | 2.812 / 4.864 | 93.5 / 94.2 | 4.59 / 4.83 | 2.2 / 2.6 | 24.2 / 25.6 |
| Yii3 + FrankenPHP | 319.5 / 394.9 | 136.26 / 109.09 | 143.17 / 113.50 | 3.126 / 5.039 | 65.1 / 66.5 | 4.69 / 6.05 | 2.1 / 3.1 | 15.1 / 18.1 |
| Laravel + Nitromethane (coroutines) | 267.1 / 338.7 | 156.74 / 131.65 | 162.50 / 138.56 | 3.748 / 5.901 | 126.3 / 138.5 | 5.61 / 5.22 | 1.5 / 1.9 | 19.0 / 22.3 |
| Laravel PHP | 235.7 / 269.9 | 184.00 / 157.89 | 195.39 / 164.67 | 4.239 / 7.384 | 155.2 / 158.7 | 5.81 / 7.45 | 1.2 / 1.6 | 16.3 / 17.8 |
| FastLara (classic) | 195.1 / 242.6 | 223.04 / 177.47 | 238.02 / 184.38 | 5.105 / 8.187 | 75.3 / 80.2 | 7.44 / 8.88 | 1.3 / 1.6 | 17.3 / 21.0 |
| Laravel + Octane (Swoole) | 181.9 / 233.6 | 370.56 / 336.51 | 396.16 / 386.69 | 5.496 / 8.527 | 180.8 / 180.9 | 7.37 / 7.55 | 1.3 / 1.7 | 13.7 / 16.7 |
| Tempest + FrankenPHP | 176.2 / 186.1 | 239.94 / 223.04 | 253.50 / 229.06 | 5.663 / 10.366 | 81.5 / 88.0 | 7.89 / 8.36 | 1.3 / 1.5 | 10.0 / 10.7 |
| Laravel PHP (classic) | 138.0 / 173.1 | 316.80 / 245.31 | 331.65 / 252.48 | 7.238 / 11.516 | 73.4 / 77.1 | 10.34 / 10.81 | 1.1 / 1.4 | 14.1 / 15.8 |

### ORM (projections)

| Framework/runtime | RPS | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Symfony + Swoole | 1644.7 / 2439.8 | 43.73 / 27.86 | 62.86 / 48.72 | 0.606 / 0.734 | 57.2 / 57.0 | 1.82 / 1.78 | 7.8 / 12.1 | 60.3 / 96.9 |
| Symfony + swoole-bundle (no coroutines) | 1462.2 / 2182.9 | 60.50 / 42.45 | 69.47 / 53.62 | 0.683 / 0.838 | 68.4 / 68.4 | 1.91 / 1.94 | 6.8 / 10.7 | 53.6 / 86.8 |
| Symfony + swoole-bundle (coroutines) | 1462.2 / 2335.3 | 33.23 / 24.17 | 34.06 / 26.66 | 0.684 / 0.851 | 74.6 / 84.2 | 1.74 / 1.95 | 6.8 / 11.7 | 52.7 / 91.4 |
| Symfony + TrueAsync (Spawn) | 1387.3 / 1387.0 | 36.66 / 36.69 | 38.38 / 38.35 | 0.721 / 0.721 | 58.3 / 58.1 | 2.22 / 2.16 | 6.8 / 6.8 | 54.6 / 54.6 |
| Symfony + FrankenPHP | 1314.5 / 1785.9 | 37.58 / 25.24 | 41.55 / 27.85 | 0.759 / 1.094 | 104.0 / 84.8 | 2.17 / 2.36 | 5.3 / 9.6 | 38.9 / 68.9 |
| Symfony PHP | 510.1 / 703.0 | 86.62 / 61.17 | 92.13 / 63.79 | 1.958 / 2.818 | 93.2 / 82.5 | 3.37 / 4.28 | 2.4 / 4.0 | 21.6 / 30.2 |

### Raw SQL / Query Builder

| Framework/runtime | RPS | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Webman + Fiber | 2076.0 / 2696.6 | 35.18 / 26.46 | 38.90 / 30.54 | 0.481 / 0.686 | 60.8 / 81.2 | 1.64 / 1.82 | 9.5 / 14.0 | 79.2 / 107.8 |
| Symfony + Swoole (DBAL) | 2000.8 / 2724.5 | 35.18 / 29.35 | 62.80 / 53.39 | 0.479 / 0.574 | 51.0 / 51.5 | 1.65 / 1.61 | 9.5 / 14.0 | 78.3 / 111.0 |
| Webman + Swoole | 1888.5 / 2844.0 | 36.88 / 25.03 | 39.89 / 31.27 | 0.529 / 0.665 | 83.4 / 119.1 | 1.76 / 1.86 | 8.4 / 13.9 | 74.8 / 121.2 |
| Symfony + swoole-bundle (coroutines, DBAL) | 1837.1 / 2942.2 | 26.50 / 22.52 | 27.06 / 26.71 | 0.544 / 0.664 | 68.9 / 78.5 | 1.60 / 1.71 | 8.7 / 15.1 | 69.8 / 128.9 |
| Symfony + TrueAsync (Spawn, DBAL) | 1810.5 / 1816.3 | 28.12 / 28.07 | 29.64 / 29.61 | 0.552 / 0.551 | 52.2 / 52.4 | 1.95 / 1.88 | 8.9 / 8.7 | 70.0 / 69.2 |
| Webman + Swow | 1796.7 / 2715.1 | 37.78 / 26.18 | 40.72 / 32.58 | 0.556 / 0.702 | 75.2 / 115.4 | 1.89 / 1.87 | 8.0 / 13.6 | 71.7 / 119.0 |
| Symfony + swoole-bundle (no coroutines, DBAL) | 1793.8 / 2510.1 | 59.15 / 35.73 | 69.60 / 42.48 | 0.545 / 0.667 | 61.0 / 61.2 | 1.53 / 1.65 | 8.8 / 12.3 | 69.5 / 101.7 |
| Symfony + FrankenPHP (DBAL) | 1542.2 / 2131.7 | 32.01 / 21.51 | 35.63 / 23.66 | 0.642 / 0.893 | 92.3 / 76.1 | 1.95 / 2.10 | 7.5 / 11.2 | 59.5 / 84.5 |
| Laravel Go (Query Builder) | 1370.5 / 1690.7 | 45.78 / 37.10 | 55.06 / 44.78 | 0.729 / 1.158 | 39.7 / 67.5 | 2.03 / 2.51 | 6.1 / 9.1 | 70.2 / 89.8 |
| Symfony PHP (DBAL) | 787.2 / 1120.3 | 57.78 / 39.02 | 62.45 / 41.33 | 1.259 / 1.739 | 94.0 / 80.3 | 2.88 / 3.27 | 4.0 / 6.3 | 34.6 / 49.4 |
| Laravel + Nitromethane (coroutines, projection) | 728.2 / 1113.4 | 57.74 / 40.37 | 60.59 / 42.67 | 1.369 / 1.793 | 159.2 / 191.1 | 2.96 / 2.95 | 3.7 / 6.0 | 47.5 / 71.8 |
| FastLara (projection) | 681.6 / 931.3 | 65.89 / 46.77 | 70.69 / 49.84 | 1.455 / 2.081 | 102.7 / 101.7 | 3.36 / 3.49 | 3.6 / 5.5 | 43.1 / 60.7 |
| Laravel PHP (projection) | 583.6 / 795.6 | 77.47 / 54.13 | 85.09 / 56.85 | 1.703 / 2.460 | 151.4 / 150.4 | 3.55 / 2.91 | 3.1 / 4.2 | 38.2 / 50.8 |
| Laravel + Octane (Swoole, projection) | 536.0 / 777.8 | 187.58 / 140.22 | 221.89 / 162.11 | 1.851 / 2.481 | 175.0 / 175.3 | 3.12 / 2.85 | 3.0 / 4.5 | 35.0 / 51.5 |
| Tempest + FrankenPHP | 329.0 / 354.6 | 128.48 / 116.70 | 134.85 / 120.86 | 3.021 / 5.320 | 80.5 / 92.2 | 4.19 / 5.22 | 1.7 / 2.3 | 14.9 / 16.6 |

Every database reply held 250 µs, as a network round trip between servers in one data center or availability zone.

### Full ORM (entities / models), 250 µs database round trip

| Framework/runtime | RPS | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Laravel Rust | 3180.2 / 3850.8 | 16.70 / 14.48 | 19.37 / 17.69 | 0.314 / 0.505 | 34.5 / 62.1 | 2.58 / 2.70 | 6.9 / 9.2 | 50.7 / 69.9 |
| Laravel Go | 2341.1 / 2844.3 | 27.02 / 22.09 | 32.88 / 27.13 | 0.426 / 0.665 | 36.8 / 65.8 | 3.75 / 4.05 | 5.8 / 8.0 | 63.9 / 81.7 |
| Symfony + swoole-bundle (coroutines, entities) | 1293.7 / 1952.2 | 37.94 / 27.61 | 38.83 / 31.66 | 0.773 / 1.023 | 78.8 / 87.3 | 2.92 / 3.13 | 3.6 / 4.8 | 23.7 / 39.1 |
| Symfony + swoole-bundle (no coroutines, entities) | 1234.2 / 1622.3 | 78.75 / 51.22 | 100.13 / 65.23 | 0.779 / 0.988 | 68.7 / 68.8 | 2.90 / 2.93 | 3.3 / 4.0 | 20.7 / 29.3 |
| Symfony + FrankenPHP (objects) | 1108.6 / 1468.1 | 40.91 / 29.37 | 43.66 / 31.58 | 0.888 / 1.218 | 81.2 / 73.1 | 3.14 / 3.38 | 2.9 / 4.0 | 18.9 / 26.9 |
| Symfony + Swoole (objects) | 1024.3 / 1400.0 | 60.14 / 48.85 | 114.14 / 93.02 | 0.744 / 0.897 | 58.1 / 58.6 | 2.88 / 2.99 | 2.8 / 3.5 | 16.4 / 24.5 |
| Webman + Swoole | 950.5 / 1376.1 | 71.01 / 53.58 | 79.20 / 61.84 | 1.053 / 1.450 | 89.4 / 101.1 | 3.56 / 3.40 | 2.4 / 3.0 | 22.4 / 31.4 |
| Webman + Swow | 938.6 / 1337.5 | 67.17 / 53.68 | 78.24 / 67.81 | 1.066 / 1.494 | 86.4 / 93.0 | 3.39 / 3.58 | 2.3 / 2.9 | 22.6 / 30.3 |
| Webman + Fiber | 851.4 / 1195.2 | 84.06 / 58.70 | 95.97 / 65.95 | 1.152 / 1.531 | 79.5 / 83.8 | 3.58 / 3.53 | 2.5 / 3.1 | 17.3 / 25.5 |
| [FastLara](https://github.com/FastLara/laravel) | 655.0 / 866.4 | 65.42 / 48.88 | 68.32 / 51.82 | 1.416 / 1.847 | 94.6 / 109.1 | 4.87 / 4.98 | 2.2 / 2.6 | 17.4 / 23.0 |
| Hypervel + Swoole | 560.4 / 599.4 | 107.17 / 77.34 | 112.42 / 78.69 | 1.784 / 1.650 | 92.6 / 93.2 | 4.99 / 5.23 | 1.7 / 1.8 | 16.2 / 16.7 |
| Symfony PHP (objects) | 544.7 / 779.2 | 79.65 / 54.42 | 83.36 / 56.34 | 1.818 / 2.404 | 91.4 / 84.1 | 4.54 / 4.51 | 1.6 / 2.1 | 10.9 / 15.8 |
| Yii3 + FrankenPHP | 441.6 / 625.3 | 96.99 / 68.32 | 100.83 / 70.56 | 2.209 / 2.985 | 60.1 / 67.0 | 4.77 / 4.58 | 1.8 / 2.1 | 9.6 / 13.1 |
| Laravel + Nitromethane (coroutines) | 422.2 / 620.5 | 99.04 / 72.29 | 101.28 / 76.13 | 2.371 / 3.223 | 127.0 / 139.9 | 5.73 / 5.63 | 1.6 / 1.9 | 13.4 / 19.8 |
| Laravel PHP | 337.5 / 473.8 | 126.50 / 88.74 | 131.14 / 91.49 | 2.857 / 3.857 | 146.3 / 161.6 | 6.11 / 6.11 | 1.2 / 1.5 | 10.0 / 13.1 |
| Laravel + Octane (Swoole) | 289.9 / 375.0 | 303.23 / 262.53 | 362.37 / 290.69 | 3.376 / 4.948 | 180.7 / 180.8 | 7.03 / 6.91 | 1.1 / 1.2 | 8.9 / 10.8 |
| Tempest + FrankenPHP | 255.3 / 322.6 | 161.60 / 128.35 | 165.82 / 132.29 | 3.702 / 5.014 | 81.1 / 89.6 | 6.34 / 6.25 | 0.9 / 1.0 | 6.2 / 7.6 |
| FastLara (classic) | 240.6 / 349.9 | 175.94 / 119.52 | 180.67 / 123.04 | 3.782 / 5.114 | 78.0 / 80.5 | 7.85 / 8.06 | 0.8 / 1.1 | 9.0 / 12.5 |
| Laravel PHP (classic) | 201.0 / 287.9 | 211.01 / 145.22 | 216.90 / 149.18 | 4.715 / 6.439 | 74.6 / 78.9 | 8.89 / 8.65 | 0.8 / 1.0 | 8.0 / 10.6 |

### ORM (projections), 250 µs database round trip

| Framework/runtime | RPS | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 2241.4 / 3405.9 | 21.85 / 20.58 | 22.47 / 21.90 | 0.446 / 0.581 | 73.5 / 82.9 | 2.65 / 2.64 | 6.0 / 8.4 | 40.8 / 70.2 |
| Symfony + TrueAsync (Spawn) | 1952.4 / 1913.2 | 26.28 / 26.79 | 27.48 / 28.01 | 0.512 / 0.522 | 58.0 / 58.4 | 2.84 / 2.78 | 5.0 / 4.9 | 39.0 / 38.2 |
| Symfony + swoole-bundle (no coroutines) | 1828.7 / 2229.3 | 46.32 / 40.98 | 57.52 / 50.80 | 0.475 / 0.572 | 68.2 / 68.2 | 2.68 / 2.69 | 4.7 / 5.4 | 29.5 / 39.7 |
| Symfony + Swoole | 1753.3 / 1881.9 | 36.40 / 31.88 | 63.34 / 60.50 | 0.411 / 0.476 | 57.7 / 58.1 | 2.67 / 2.62 | 4.4 / 4.4 | 27.9 / 31.9 |
| Symfony + FrankenPHP | 1718.7 / 2124.9 | 26.71 / 20.60 | 29.18 / 22.97 | 0.559 / 0.750 | 79.6 / 75.9 | 2.75 / 2.79 | 4.4 / 5.3 | 28.4 / 38.1 |
| Symfony PHP | 616.8 / 886.5 | 70.88 / 48.05 | 74.59 / 50.61 | 1.608 / 2.091 | 86.8 / 82.1 | 4.13 / 4.57 | 1.6 / 2.4 | 12.0 / 17.4 |

### Raw SQL / Query Builder, 250 µs database round trip

| Framework/runtime | RPS | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Webman + Swoole | 3865.0 / 4732.6 | 17.54 / 14.36 | 21.43 / 18.38 | 0.258 / 0.392 | 93.9 / 114.3 | 2.39 / 2.61 | 8.7 / 12.2 | 76.1 / 110.2 |
| Webman + Swow | 3754.7 / 4641.9 | 18.07 / 14.71 | 22.01 / 18.71 | 0.265 / 0.403 | 90.1 / 109.4 | 2.45 / 2.58 | 8.3 / 11.6 | 74.1 / 105.2 |
| Symfony + swoole-bundle (coroutines, DBAL) | 2962.7 / 4302.3 | 16.57 / 16.44 | 17.06 / 18.36 | 0.337 / 0.437 | 68.9 / 79.3 | 2.56 / 2.81 | 8.2 / 11.4 | 57.9 / 92.9 |
| Symfony + TrueAsync (Spawn, DBAL) | 2583.4 / 2672.0 | 19.90 / 19.22 | 20.82 / 20.15 | 0.382 / 0.369 | 52.2 / 51.9 | 2.68 / 2.58 | 6.7 / 7.0 | 52.1 / 53.6 |
| Laravel Go (Query Builder) | 2473.8 / 2988.5 | 25.58 / 21.06 | 31.02 / 25.48 | 0.404 / 0.634 | 35.8 / 54.9 | 3.73 / 3.75 | 6.1 / 8.3 | 65.3 / 82.7 |
| Webman + Fiber | 2465.5 / 2863.4 | 28.74 / 29.18 | 31.86 / 54.70 | 0.309 / 0.411 | 55.7 / 58.5 | 2.64 / 2.65 | 6.4 / 7.1 | 42.0 / 51.0 |
| Symfony + swoole-bundle (no coroutines, DBAL) | 2090.2 / 2432.9 | 45.30 / 37.46 | 56.62 / 44.34 | 0.364 / 0.439 | 61.5 / 61.7 | 2.54 / 2.53 | 5.3 / 5.7 | 35.1 / 44.2 |
| Symfony + FrankenPHP (DBAL) | 2070.2 / 2378.8 | 21.98 / 18.36 | 24.06 / 21.03 | 0.445 / 0.600 | 73.0 / 67.0 | 2.48 / 2.51 | 5.3 / 6.0 | 35.2 / 43.9 |
| Symfony + Swoole (DBAL) | 1926.9 / 2036.4 | 37.10 / 31.77 | 49.49 / 61.33 | 0.308 / 0.361 | 51.4 / 51.7 | 2.45 / 2.48 | 4.8 / 5.1 | 31.6 / 34.9 |
| Laravel + Nitromethane (coroutines, projection) | 1040.4 / 1675.6 | 41.01 / 27.46 | 42.32 / 29.08 | 0.961 / 1.192 | 177.2 / 220.9 | 4.45 / 4.41 | 3.9 / 5.1 | 31.7 / 54.0 |
| Symfony PHP (DBAL) | 990.4 / 1320.2 | 44.02 / 32.36 | 46.45 / 34.93 | 0.933 / 1.213 | 79.5 / 75.7 | 3.36 / 3.68 | 2.7 / 3.5 | 19.2 / 25.7 |
| FastLara (projection) | 826.0 / 1042.9 | 52.05 / 40.66 | 54.74 / 44.05 | 1.072 / 1.394 | 90.4 / 98.3 | 4.62 / 4.33 | 2.8 / 3.0 | 22.3 / 28.1 |
| Laravel PHP (projection) | 721.5 / 932.3 | 59.44 / 45.49 | 62.16 / 48.94 | 1.255 / 1.656 | 143.5 / 148.9 | 4.63 / 4.54 | 2.3 / 2.8 | 19.3 / 25.3 |
| Laravel + Octane (Swoole, projection) | 650.6 / 884.2 | 131.90 / 119.78 | 157.25 / 137.28 | 1.324 / 1.643 | 175.1 / 175.1 | 5.16 / 4.77 | 2.0 / 2.6 | 17.2 / 23.7 |
| Tempest + FrankenPHP | 425.9 / 510.9 | 97.63 / 82.08 | 100.77 / 86.62 | 2.032 / 2.720 | 75.3 / 95.7 | 4.55 / 4.22 | 1.3 / 1.5 | 8.8 / 10.4 |

⚠ Generator or database reached 85% average CPU in at least one capacity trial; scaling may be limited.

Median of three 60-second measurements per CPU profile.

<!-- BENCHMARK_RESULTS_END -->

## Workers against coroutines

What coroutines change, measured on applications that run both ways: the Symfony application on Swoole, FrankenPHP and swoole-bundle (coroutines off and on), both through ORM projections and with Doctrine entities, and the Laravel application with Eloquent on Octane (FrankenPHP and Swoole) and Nitromethane. In these runs every request also reads half a megabyte from MySQL (`BENCHMARK_PAYLOAD=heavy`), so that a request in flight holds real data in memory. The [workflow](.github/workflows/workers.yml) measures a sweep of worker counts, throughput as the database gets further away, and the same arrival rate for every runner.

<!-- COROUTINE_RESULTS_START -->

Latest complete run: [GitHub Actions #50895340440](https://github.com/symfony-swoole/framework-benchmarks/actions/runs/50895340440). [The same results as one page](https://symfony-swoole.github.io/framework-benchmarks/coroutines/).

What coroutines change, measured on applications that run with blocking workers and with coroutines. A blocking worker serves one request at a time and is idle while it waits for the database; a coroutine worker serves many, so one worker for each CPU is all it needs. Each experiment runs twice: with the benchmark's standard workload, and with every request also reading half a megabyte from MySQL. Paired values are **1 vCPU / 2 vCPU**; peak RAM is the application container's.

### Standard workload

Three small SELECTs a request and an UPDATE in one request of ten: a request holds a few kilobytes, so memory is mostly what a worker itself takes.

#### Workers: Symfony, ORM projections

With the database on the same host a query costs almost no waiting, so blocking workers keep a CPU busy with few of them: this is the case coroutines gain least in.

| Runner | Workers serve | Workers per CPU | RPS | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | coroutines | 1 | 2102.6 / 3461.5 | 23.82 / 17.32 | 100 / 199 | 0.475 / 0.577 | 73.9 / 83.0 |
| Symfony + swoole-bundle (coroutines) | coroutines | 2 | 2183.8 / 3328.5 | 29.21 / 29.51 | 100 / 200 | 0.458 / 0.599 | 87.1 / 93.9 |
| Symfony + swoole-bundle (no coroutines) | blocking | 1 | 1611.9 / 2529.1 | 30.62 / 29.86 | 77 / 149 | 0.476 / 0.591 | 58.8 / 62.2 |
| Symfony + swoole-bundle (no coroutines) | blocking | 2 | 2040.5 / 3311.3 | 39.18 / 35.98 | 94 / 191 | 0.459 / 0.579 | 62.6 / 69.3 |
| Symfony + swoole-bundle (no coroutines) | blocking | 4 | 2106.6 / 3367.7 | 63.82 / 32.85 | 100 / 199 | 0.474 / 0.591 | 69.3 / 80.9 |
| Symfony + swoole-bundle (no coroutines) | blocking | 8 | 2059.1 / 3347.0 | 50.83 / 39.47 | 100 / 199 | 0.486 / 0.596 | 80.0 / 105.7 |
| Symfony + Swoole | blocking | 1 | 1696.6 / 2733.3 | 29.30 / 29.78 | 75 / 148 | 0.445 / 0.541 | 45.9 / 49.8 |
| Symfony + Swoole | blocking | 2 | 2158.7 / 3473.9 | 36.94 / 33.23 | 93 / 190 | 0.433 / 0.551 | 49.0 / 55.9 |
| Symfony + Swoole | blocking | 4 | 2247.6 / 3496.4 | 60.34 / 35.63 | 100 / 199 | 0.444 / 0.570 | 55.8 / 69.6 |
| Symfony + Swoole | blocking | 8 | 2150.9 / 3416.6 | 58.54 / 36.11 | 100 / 200 | 0.465 / 0.584 | 68.9 / 95.1 |
| Symfony + FrankenPHP | blocking | 1 | 1348.1 / 2282.9 | 35.44 / 21.08 | 91 / 175 | 0.671 / 0.766 | 55.5 / 65.5 |
| Symfony + FrankenPHP | blocking | 2 | 1665.4 / 2679.4 | 28.68 / 18.50 | 97 / 197 | 0.582 / 0.734 | 71.6 / 86.6 |
| Symfony + FrankenPHP | blocking | 4 | 1597.3 / 2742.8 | 40.66 / 23.56 | 95 / 199 | 0.534 / 0.725 | 96.9 / 131.9 |
| Symfony + FrankenPHP | blocking | 8 | 1386.3 / 2735.8 | 43.44 / 25.45 | 78 / 198 | 0.566 / 0.725 | 74.7 / 127.6 |

![](site/coroutines/charts/light-symfony-orm-projections-workers-0us-rps.svg)

![](site/coroutines/charts/light-symfony-orm-projections-workers-0us-ram.svg)

#### Workers: Laravel, Eloquent

With the database on the same host a query costs almost no waiting, so blocking workers keep a CPU busy with few of them: this is the case coroutines gain least in.

| Runner | Workers serve | Workers per CPU | RPS | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | coroutines | 1 | 413.1 / 611.0 | 100.90 / 77.54 | 100 / 200 | 2.423 / 3.274 | 126.2 / 138.7 |
| Laravel + Nitromethane (coroutines) | coroutines | 2 | 408.7 / 601.5 | 113.18 / 100.77 | 100 / 200 | 2.450 / 3.324 | 133.3 / 148.5 |
| Laravel + Octane (Swoole) | blocking | 1 | 288.0 / 382.3 | 144.70 / 191.68 | 92 / 189 | 3.207 / 4.952 | 112.1 / 135.4 |
| Laravel + Octane (Swoole) | blocking | 2 | 300.2 / 388.1 | 224.96 / 235.71 | 98 / 199 | 3.287 / 5.130 | 135.1 / 181.0 |
| Laravel + Octane (Swoole) | blocking | 4 | 293.1 / 385.4 | 362.88 / 318.85 | 100 / 200 | 3.411 / 5.187 | 180.6 / 272.3 |
| Laravel + Octane (Swoole) | blocking | 8 | 253.7 / 375.9 | 484.48 / 307.84 | 100 / 200 | 3.943 / 5.321 | 272.0 / 451.7 |
| Laravel PHP | blocking | 1 | 313.9 / 484.2 | 135.36 / 88.54 | 94 / 189 | 2.994 / 3.895 | 132.6 / 154.5 |
| Laravel PHP | blocking | 2 | 337.8 / 496.6 | 127.14 / 89.31 | 99 / 199 | 2.918 / 4.005 | 144.2 / 159.2 |
| Laravel PHP | blocking | 4 | 342.7 / 501.9 | 132.03 / 99.36 | 100 / 200 | 2.914 / 3.983 | 149.9 / 185.0 |
| Laravel PHP | blocking | 8 | 320.5 / 490.9 | 164.29 / 132.29 | 100 / 181 | 2.955 / 3.685 | 172.6 / 208.6 |

![](site/coroutines/charts/light-laravel-eloquent-workers-0us-rps.svg)

![](site/coroutines/charts/light-laravel-eloquent-workers-0us-ram.svg)

#### Workers: Symfony, ORM projections, 250 µs database round trip

With as many workers as the coroutine runner has (1 per CPU), the difference in throughput is what coroutines do; further down the rows, blocking workers are added until the CPUs are busy, and the difference moves to memory and to the p99.

| Runner | Workers serve | Workers per CPU | RPS | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | coroutines | 1 | 1901.3 / 2994.0 | 27.00 / 21.19 | 100 / 188 | 0.525 / 0.628 | 73.9 / 85.0 |
| Symfony + swoole-bundle (coroutines) | coroutines | 2 | 1789.2 / 2762.4 | 42.96 / 39.60 | 100 / 190 | 0.558 / 0.687 | 84.9 / 94.1 |
| Symfony + swoole-bundle (no coroutines) | blocking | 1 | 616.4 / 1154.4 | 74.46 / 69.02 | 33 / 69 | 0.511 / 0.568 | 59.0 / 62.3 |
| Symfony + swoole-bundle (no coroutines) | blocking | 2 | 1081.2 / 1892.1 | 73.82 / 53.01 | 57 / 129 | 0.530 / 0.661 | 62.3 / 69.4 |
| Symfony + swoole-bundle (no coroutines) | blocking | 4 | 1631.2 / 2651.7 | 57.52 / 41.17 | 88 / 176 | 0.540 / 0.660 | 69.2 / 80.7 |
| Symfony + swoole-bundle (no coroutines) | blocking | 8 | 1877.7 / 2749.6 | 60.88 / 45.84 | 99 / 191 | 0.519 / 0.677 | 81.0 / 103.8 |
| Symfony + Swoole | blocking | 1 | 625.1 / 1174.1 | 75.10 / 67.23 | 31 / 64 | 0.490 / 0.543 | 45.9 / 49.8 |
| Symfony + Swoole | blocking | 2 | 1114.0 / 2046.0 | 59.09 / 56.43 | 57 / 122 | 0.511 / 0.589 | 49.2 / 56.2 |
| Symfony + Swoole | blocking | 4 | 1722.5 / 2880.4 | 64.02 / 40.21 | 87 / 174 | 0.507 / 0.602 | 56.1 / 69.5 |
| Symfony + Swoole | blocking | 8 | 1826.5 / 3016.2 | 61.81 / 38.90 | 100 / 190 | 0.545 / 0.630 | 68.6 / 95.1 |
| Symfony + FrankenPHP | blocking | 1 | 618.4 / 1095.9 | 79.14 / 44.78 | 43 / 91 | 0.669 / 0.823 | 53.8 / 64.2 |
| Symfony + FrankenPHP | blocking | 2 | 1103.9 / 1851.2 | 44.11 / 26.71 | 73 / 158 | 0.653 / 0.846 | 59.9 / 72.2 |
| Symfony + FrankenPHP | blocking | 4 | 1464.2 / 2136.8 | 34.64 / 24.86 | 96 / 193 | 0.646 / 0.902 | 79.9 / 97.2 |
| Symfony + FrankenPHP | blocking | 8 | 1081.8 / 2120.1 | 87.97 / 31.06 | 80 / 192 | 0.674 / 0.914 | 117.3 / 125.2 |

![](site/coroutines/charts/light-symfony-orm-projections-workers-250us-rps.svg)

![](site/coroutines/charts/light-symfony-orm-projections-workers-250us-ram.svg)

#### Workers: Laravel, Eloquent, 250 µs database round trip

With as many workers as the coroutine runner has (1 per CPU), the difference in throughput is what coroutines do; further down the rows, blocking workers are added until the CPUs are busy, and the difference moves to memory and to the p99.

| Runner | Workers serve | Workers per CPU | RPS | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | coroutines | 1 | 342.6 / 498.9 | 130.46 / 98.46 | 100 / 200 | 2.923 / 4.010 | 127.0 / 139.3 |
| Laravel + Nitromethane (coroutines) | coroutines | 2 | 335.1 / 479.0 | 152.77 / 136.26 | 100 / 200 | 2.988 / 4.163 | 134.1 / 148.7 |
| Laravel + Octane (Swoole) | blocking | 1 | 157.2 / 278.7 | 298.37 / 234.69 | 62 / 138 | 3.967 / 4.955 | 112.3 / 135.4 |
| Laravel + Octane (Swoole) | blocking | 2 | 226.9 / 350.0 | 378.24 / 295.04 | 85 / 185 | 3.737 / 5.281 | 135.1 / 181.0 |
| Laravel + Octane (Swoole) | blocking | 4 | 245.9 / 339.8 | 382.34 / 339.58 | 98 / 199 | 3.995 / 5.868 | 180.7 / 272.2 |
| Laravel + Octane (Swoole) | blocking | 8 | 211.8 / 293.8 | 404.10 / 399.74 | 99 / 200 | 4.674 / 6.812 | 272.0 / 451.6 |
| Laravel PHP | blocking | 1 | 187.9 / 318.6 | 229.95 / 143.42 | 63 / 137 | 3.329 / 4.301 | 125.8 / 148.8 |
| Laravel PHP | blocking | 2 | 255.7 / 393.7 | 181.18 / 111.84 | 85 / 187 | 3.338 / 4.743 | 138.9 / 158.1 |
| Laravel PHP | blocking | 4 | 298.1 / 407.8 | 158.14 / 117.79 | 97 / 199 | 3.253 / 4.870 | 152.0 / 175.7 |
| Laravel PHP | blocking | 8 | 297.1 / 386.6 | 167.10 / 148.80 | 100 / 200 | 3.366 / 5.170 | 178.3 / 217.0 |

![](site/coroutines/charts/light-laravel-eloquent-workers-250us-rps.svg)

![](site/coroutines/charts/light-laravel-eloquent-workers-250us-ram.svg)

#### Database latency: Symfony, ORM projections

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | 1868 / 2988 | 2168 / 3305 | 2099 / 3343 | 1967 / 2804 | 2141 / 2332 |
| Symfony + swoole-bundle (no coroutines) | 1 | 1396 / 2315 | 662 / 1256 | 258 / 509 | 140 / 278 | 59 / 118 |
| Symfony + swoole-bundle (no coroutines) | 8 | 1673 / 2707 | 2003 / 3253 | 1646 / 3043 | 1073 / 2076 | 482 / 971 |
| Symfony + Swoole | 1 | 1388 / 2334 | 675 / 1289 | 260 / 512 | 140 / 279 | 59 / 118 |
| Symfony + Swoole | 8 | 1782 / 2537 | 2133 / 3384 | 1713 / 3110 | 1076 / 2086 | 481 / 968 |
| Symfony + FrankenPHP | 1 | 1277 / 1902 | 661 / 1224 | 259 / 514 | 141 / 279 | 60 / 120 |
| Symfony + FrankenPHP | 8 | 1269 / 1882 | 1518 / 2693 | 1636 / 2609 | 1089 / 2002 | 487 / 972 |

![](site/coroutines/charts/light-symfony-orm-projections-latency.svg)

#### Database latency: Laravel, Eloquent

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 357 / 481 | 416 / 610 | 419 / 612 | 374 / 503 | 398 / 603 |
| Laravel + Octane (Swoole) | 1 | 265 / 340 | 190 / 313 | 101 / 189 | 60 / 117 | 28 / 55 |
| Laravel + Octane (Swoole) | 8 | 244 / 301 | 252 / 376 | 271 / 382 | 232 / 335 | 186 / 306 |
| Laravel PHP | 1 | 286 / 371 | 208 / 365 | 105 / 199 | 62 / 122 | 28 / 56 |
| Laravel PHP | 8 | 273 / 380 | 340 / 364 | 335 / 506 | 290 / 416 | 205 / 396 |

![](site/coroutines/charts/light-laravel-eloquent-latency.svg)

#### Same load: Symfony, ORM projections, 1 ms database round trip

Every runner gets the same arrival rate, 70% of what the coroutine runner served: which worker counts sustain it, how long requests take, and what it costs.

| Runner | Workers per CPU | Requests/s asked | Sustained | p50 (ms) | p95 (ms) | p99 (ms) | Peak RAM (MiB) | DB connections |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | 1230 / 1974 | yes / yes | 4.3 / 5.3 | 5.8 / 8.5 | 6.8 / 13.1 | 73.9 / 84.3 | 40 / 49 |
| Symfony + swoole-bundle (no coroutines) | 1 | 1230 / 1974 | no / no | 11939.8 / 11276.3 | 22782.0 / 21504.0 | 23748.6 / 22454.3 | 59.0 / 62.0 | 1 / 2 |
| Symfony + swoole-bundle (no coroutines) | 2 | 1230 / 1974 | no / no | 9138.2 / 7837.7 | 17408.0 / 14716.9 | 18423.8 / 15347.7 | 62.3 / 68.9 | 2 / 4 |
| Symfony + swoole-bundle (no coroutines) | 4 | 1230 / 1974 | no / no | 3793.9 / 1039.1 | 7481.3 / 2151.4 | 8255.5 / 2499.6 | 68.6 / 80.7 | 4 / 8 |
| Symfony + swoole-bundle (no coroutines) | 8 | 1230 / 1974 | yes / yes | 4.9 / 5.4 | 6.7 / 8.2 | 8.6 / 16.1 | 81.1 / 104.8 | 8 / 16 |
| Symfony + swoole-bundle (no coroutines) | 16 | 1230 / 1974 | yes / yes | 5.3 / 5.6 | 7.5 / 9.5 | 9.5 / 14.9 | 106.1 / 146.5 | 16 / 32 |
| Symfony + Swoole | 1 | 1230 / 1974 | no / no | 12103.7 / 11120.6 | 22929.4 / 21258.2 | 23863.3 / 22175.7 | 45.9 / 49.5 | 1 / 2 |
| Symfony + Swoole | 2 | 1230 / 1974 | no / no | 9113.6 / 7530.5 | 17326.1 / 14299.1 | 18358.3 / 14962.7 | 49.0 / 55.9 | 2 / 4 |
| Symfony + Swoole | 4 | 1230 / 1974 | no / no | 3900.4 / 625.9 | 7616.5 / 1703.4 | 8259.6 / 2135.0 | 55.4 / 68.9 | 4 / 8 |
| Symfony + Swoole | 8 | 1230 / 1974 | yes / yes | 4.6 / 4.7 | 6.3 / 6.5 | 8.0 / 8.3 | 68.8 / 94.1 | 8 / 16 |
| Symfony + Swoole | 16 | 1230 / 1974 | yes / yes | 5.8 / 5.4 | 10.2 / 7.7 | 14.0 / 11.3 | 94.7 / 143.3 | 16 / 32 |
| Symfony + FrankenPHP | 1 | 1230 / 1974 | no / no | 12038.1 / 11194.4 | 22847.5 / 21323.8 | 23814.1 / 22224.9 | 54.0 / 63.1 | 1 / 2 |
| Symfony + FrankenPHP | 2 | 1230 / 1974 | no / no | 9130.0 / 7632.9 | 17309.7 / 14495.7 | 17997.8 / 15102.0 | 58.8 / 75.2 | 2 / 4 |
| Symfony + FrankenPHP | 4 | 1230 / 1974 | no / no | 3712.0 / 1796.6 | 7006.2 / 3515.4 | 7301.1 / 3671.0 | 68.8 / 85.2 | 4 / 8 |
| Symfony + FrankenPHP | 8 | 1230 / 1974 | no / no | 6.0 / 705.3 | 10.4 / 1118.7 | 14.9 / 1262.1 | 87.2 / 119.2 | 8 / 16 |
| Symfony + FrankenPHP | 16 | 1230 / 1974 | no / no | 12144.6 / 267.9 | 23093.2 / 494.5 | 24076.3 / 607.5 | 90.7 / 132.8 | 16 / 32 |

![](site/coroutines/charts/light-symfony-orm-projections-load-p99.svg)

![](site/coroutines/charts/light-symfony-orm-projections-load-ram.svg)

#### Same load: Laravel, Eloquent, 1 ms database round trip

Every runner gets the same arrival rate, 70% of what the coroutine runner served: which worker counts sustain it, how long requests take, and what it costs.

| Runner | Workers per CPU | Requests/s asked | Sustained | p50 (ms) | p95 (ms) | p99 (ms) | Peak RAM (MiB) | DB connections |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 233 / 385 | yes / yes | 14.5 / 14.1 | 17.6 / 18.4 | 20.5 / 21.2 | 129.3 / 139.1 | 31 / 40 |
| Laravel + Octane (Swoole) | 1 | 233 / 385 | no / no | 9261.1 / 8304.6 | 17457.2 / 15749.1 | 18178.0 / 16756.7 | 112.3 / 135.3 | 1 / 2 |
| Laravel + Octane (Swoole) | 2 | 233 / 385 | no / no | 5261.3 / 4700.2 | 10702.8 / 9031.7 | 11735.0 / 9613.3 | 135.1 / 181.0 | 2 / 4 |
| Laravel + Octane (Swoole) | 4 | 233 / 385 | no / no | 2171.9 / 3017.7 | 4978.7 / 6043.6 | 5883.9 / 6928.4 | 180.6 / 269.0 | 4 / 8 |
| Laravel + Octane (Swoole) | 8 | 233 / 385 | no / no | 830.2 / 3748.9 | 2956.3 / 7665.7 | 3558.4 / 8523.8 | 272.2 / 451.2 | 8 / 16 |
| Laravel + Octane (Swoole) | 16 | 233 / 385 | no / no | 2120.7 / 3922.9 | 5232.6 / 7428.1 | 6101.0 / 8466.4 | 451.4 / 813.2 | 16 / 32 |
| Laravel PHP | 1 | 233 / 385 | no / no | 9130.0 / 7931.9 | 17276.9 / 15110.1 | 18014.2 / 15732.7 | 125.8 / 141.7 | 1 / 2 |
| Laravel PHP | 2 | 233 / 385 | no / no | 4368.4 / 2739.2 | 8466.4 / 5122.0 | 8843.3 / 5335.0 | 133.4 / 155.7 | 2 / 4 |
| Laravel PHP | 4 | 233 / 385 | no / yes | 621.3 / 15.5 | 854.3 / 34.0 | 920.3 / 144.6 | 145.4 / 171.0 | 4 / 8 |
| Laravel PHP | 8 | 233 / 385 | yes / yes | 16.3 / 17.0 | 23.3 / 148.4 | 28.9 / 232.0 | 164.2 / 215.8 | 8 / 16 |
| Laravel PHP | 16 | 233 / 385 | yes / no | 16.7 / 521.6 | 23.5 / 1618.4 | 29.5 / 1826.3 | 199.9 / 246.7 | 16 / 32 |

![](site/coroutines/charts/light-laravel-eloquent-load-p99.svg)

![](site/coroutines/charts/light-laravel-eloquent-load-ram.svg)

### Half a megabyte a request

The same requests, each also reading 0.5 MB from MySQL (64 rows of 8 KiB) and answering with its size and checksum: every request in flight holds that data, in a blocking worker and in a coroutine alike.

#### Workers: Symfony, ORM projections

With the database on the same host a query costs almost no waiting, so blocking workers keep a CPU busy with few of them: this is the case coroutines gain least in.

| Runner | Workers serve | Workers per CPU | RPS | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | coroutines | 1 | 1284.5 / 2193.3 | 42.16 / 41.17 | 100 / 194 | 0.779 / 0.887 | 87.7 / 99.4 |
| Symfony + swoole-bundle (coroutines) | coroutines | 2 | 1153.2 / 2018.0 | 52.94 / 65.57 | 100 / 198 | 0.868 / 0.980 | 100.8 / 122.7 |
| Symfony + swoole-bundle (no coroutines) | blocking | 1 | 958.8 / 1503.6 | 63.79 / 45.81 | 77 / 148 | 0.808 / 0.997 | 59.7 / 64.3 |
| Symfony + swoole-bundle (no coroutines) | blocking | 2 | 1283.7 / 1929.1 | 58.51 / 64.56 | 94 / 174 | 0.735 / 0.902 | 64.4 / 74.0 |
| Symfony + swoole-bundle (no coroutines) | blocking | 4 | 1302.7 / 1937.5 | 103.71 / 62.29 | 100 / 191 | 0.766 / 0.987 | 74.2 / 92.5 |
| Symfony + swoole-bundle (no coroutines) | blocking | 8 | 1100.5 / 1723.2 | 106.91 / 74.40 | 100 / 195 | 0.909 / 1.133 | 92.6 / 128.9 |
| Symfony + Swoole | blocking | 1 | 990.8 / 1491.9 | 64.98 / 56.34 | 78 / 149 | 0.793 / 0.997 | 46.4 / 52.9 |
| Symfony + Swoole | blocking | 2 | 1355.4 / 1898.5 | 44.40 / 54.64 | 94 / 177 | 0.692 / 0.931 | 51.1 / 60.9 |
| Symfony + Swoole | blocking | 4 | 1448.5 / 1998.0 | 75.49 / 62.03 | 99 / 194 | 0.685 / 0.973 | 60.4 / 78.1 |
| Symfony + Swoole | blocking | 8 | 1222.4 / 1750.2 | 127.46 / 69.15 | 100 / 197 | 0.818 / 1.126 | 78.0 / 112.9 |
| Symfony + FrankenPHP | blocking | 1 | 870.4 / 1331.0 | 63.70 / 40.98 | 87 / 166 | 1.021 / 1.258 | 56.6 / 67.9 |
| Symfony + FrankenPHP | blocking | 2 | 1141.5 / 1641.0 | 44.34 / 33.20 | 97 / 189 | 0.853 / 1.150 | 68.8 / 86.5 |
| Symfony + FrankenPHP | blocking | 4 | 1201.0 / 1604.7 | 46.54 / 38.13 | 100 / 196 | 0.832 / 1.219 | 95.0 / 121.1 |
| Symfony + FrankenPHP | blocking | 8 | 873.6 / 1308.6 | 69.02 / 53.62 | 80 / 152 | 0.924 / 1.162 | 82.7 / 135.1 |

![](site/coroutines/charts/heavy-symfony-orm-projections-workers-0us-rps.svg)

![](site/coroutines/charts/heavy-symfony-orm-projections-workers-0us-ram.svg)

#### Workers: Laravel, Eloquent

With the database on the same host a query costs almost no waiting, so blocking workers keep a CPU busy with few of them: this is the case coroutines gain least in.

| Runner | Workers serve | Workers per CPU | RPS | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | coroutines | 1 | 296.4 / 444.4 | 160.83 / 114.08 | 100 / 200 | 3.377 / 4.500 | 132.0 / 147.4 |
| Laravel + Nitromethane (coroutines) | coroutines | 2 | 266.3 / 414.9 | 194.37 / 134.85 | 100 / 200 | 3.760 / 4.822 | 141.0 / 162.0 |
| Laravel + Octane (Swoole) | blocking | 1 | 222.2 / 300.6 | 236.61 / 272.26 | 91 / 187 | 4.092 / 6.127 | 113.9 / 139.1 |
| Laravel + Octane (Swoole) | blocking | 2 | 225.2 / 286.5 | 284.54 / 384.90 | 98 / 197 | 4.336 / 6.857 | 138.3 / 188.5 |
| Laravel + Octane (Swoole) | blocking | 4 | 210.0 / 268.1 | 408.19 / 435.58 | 100 / 200 | 4.756 / 7.447 | 188.8 / 286.6 |
| Laravel + Octane (Swoole) | blocking | 8 | 187.9 / 257.2 | 654.08 / 395.90 | 100 / 200 | 5.324 / 7.779 | 286.8 / 479.0 |
| Laravel PHP | blocking | 1 | 220.0 / 327.5 | 232.64 / 153.41 | 93 / 187 | 4.248 / 5.638 | 127.1 / 149.7 |
| Laravel PHP | blocking | 2 | 245.4 / 329.4 | 209.86 / 152.38 | 98 / 198 | 4.010 / 5.950 | 136.6 / 165.5 |
| Laravel PHP | blocking | 4 | 240.1 / 330.3 | 200.51 / 154.82 | 100 / 200 | 4.158 / 6.037 | 157.4 / 185.5 |
| Laravel PHP | blocking | 8 | 240.2 / 321.6 | 268.93 / 168.38 | 100 / 200 | 4.068 / 6.219 | 181.7 / 224.5 |

![](site/coroutines/charts/heavy-laravel-eloquent-workers-0us-rps.svg)

![](site/coroutines/charts/heavy-laravel-eloquent-workers-0us-ram.svg)

#### Workers: Symfony, ORM projections, 250 µs database round trip

With as many workers as the coroutine runner has (1 per CPU), the difference in throughput is what coroutines do; further down the rows, blocking workers are added until the CPUs are busy, and the difference moves to memory and to the p99.

| Runner | Workers serve | Workers per CPU | RPS | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | coroutines | 1 | 1398.4 / 1431.5 | 43.89 / 45.33 | 96 / 121 | 0.693 / 0.865 | 84.6 / 98.8 |
| Symfony + swoole-bundle (coroutines) | coroutines | 2 | 1316.2 / 1402.4 | 55.50 / 47.60 | 99 / 131 | 0.752 / 0.933 | 104.9 / 116.4 |
| Symfony + swoole-bundle (no coroutines) | blocking | 1 | 450.7 / 765.3 | 116.00 / 106.46 | 33 / 58 | 0.751 / 0.823 | 59.8 / 64.1 |
| Symfony + swoole-bundle (no coroutines) | blocking | 2 | 743.5 / 1068.1 | 113.57 / 96.67 | 49 / 87 | 0.735 / 0.861 | 64.3 / 73.7 |
| Symfony + swoole-bundle (no coroutines) | blocking | 4 | 1024.7 / 1319.2 | 109.86 / 87.33 | 70 / 114 | 0.730 / 0.883 | 73.8 / 91.8 |
| Symfony + swoole-bundle (no coroutines) | blocking | 8 | 1210.3 / 1470.2 | 96.99 / 70.88 | 92 / 131 | 0.757 / 0.904 | 91.8 / 128.1 |
| Symfony + Swoole | blocking | 1 | 454.6 / 776.0 | 116.32 / 99.94 | 32 / 56 | 0.730 / 0.790 | 46.4 / 52.6 |
| Symfony + Swoole | blocking | 2 | 696.3 / 1116.8 | 100.19 / 91.68 | 49 / 82 | 0.705 / 0.828 | 51.0 / 60.3 |
| Symfony + Swoole | blocking | 4 | 967.6 / 1380.1 | 137.79 / 82.27 | 71 / 105 | 0.739 / 0.863 | 60.0 / 77.5 |
| Symfony + Swoole | blocking | 8 | 1174.2 / 1478.9 | 96.22 / 74.14 | 91 / 134 | 0.777 / 0.907 | 77.2 / 111.5 |
| Symfony + FrankenPHP | blocking | 1 | 451.0 / 779.9 | 118.50 / 63.73 | 39 / 73 | 0.937 / 1.067 | 55.6 / 83.2 |
| Symfony + FrankenPHP | blocking | 2 | 705.4 / 1097.2 | 77.09 / 48.18 | 59 / 105 | 0.919 / 1.123 | 60.1 / 75.1 |
| Symfony + FrankenPHP | blocking | 4 | 1012.0 / 1354.1 | 51.60 / 40.14 | 82 / 136 | 0.857 / 1.124 | 74.0 / 93.0 |
| Symfony + FrankenPHP | blocking | 8 | 710.0 / 1473.7 | 75.42 / 39.86 | 96 / 164 | 0.879 / 1.136 | 109.0 / 136.0 |

![](site/coroutines/charts/heavy-symfony-orm-projections-workers-250us-rps.svg)

![](site/coroutines/charts/heavy-symfony-orm-projections-workers-250us-ram.svg)

#### Workers: Laravel, Eloquent, 250 µs database round trip

With as many workers as the coroutine runner has (1 per CPU), the difference in throughput is what coroutines do; further down the rows, blocking workers are added until the CPUs are busy, and the difference moves to memory and to the p99.

| Runner | Workers serve | Workers per CPU | RPS | p99 (ms) | CPU used % | CPU/request (ms) | Peak RAM (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | coroutines | 1 | 327.2 / 487.6 | 165.95 / 115.42 | 100 / 200 | 3.059 / 4.104 | 131.6 / 150.2 |
| Laravel + Nitromethane (coroutines) | coroutines | 2 | 303.8 / 480.8 | 175.17 / 140.99 | 100 / 200 | 3.296 / 4.161 | 141.9 / 161.9 |
| Laravel + Octane (Swoole) | blocking | 1 | 145.2 / 246.7 | 290.43 / 256.19 | 60 / 131 | 4.146 / 5.314 | 114.0 / 139.1 |
| Laravel + Octane (Swoole) | blocking | 2 | 195.8 / 295.3 | 338.82 / 285.06 | 85 / 179 | 4.338 / 6.057 | 138.4 / 188.2 |
| Laravel + Octane (Swoole) | blocking | 4 | 196.2 / 297.9 | 447.36 / 552.19 | 95 / 198 | 4.859 / 6.643 | 187.4 / 286.9 |
| Laravel + Octane (Swoole) | blocking | 8 | 185.3 / 279.1 | 539.39 / 369.79 | 99 / 200 | 5.339 / 7.166 | 286.9 / 480.4 |
| Laravel PHP | blocking | 1 | 157.1 / 284.3 | 309.38 / 157.76 | 61 / 129 | 3.840 / 4.537 | 126.6 / 148.4 |
| Laravel PHP | blocking | 2 | 217.3 / 363.3 | 209.60 / 125.15 | 83 / 176 | 3.861 / 4.837 | 136.1 / 160.8 |
| Laravel PHP | blocking | 4 | 239.6 / 385.2 | 209.34 / 130.27 | 95 / 196 | 3.980 / 5.087 | 151.7 / 186.8 |
| Laravel PHP | blocking | 8 | 259.7 / 387.8 | 186.43 / 139.58 | 99 / 199 | 3.831 / 5.134 | 179.5 / 227.1 |

![](site/coroutines/charts/heavy-laravel-eloquent-workers-250us-rps.svg)

![](site/coroutines/charts/heavy-laravel-eloquent-workers-250us-ram.svg)

#### Database latency: Symfony, ORM projections

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | 1459 / 2932 | 1202 / 1382 | 1320 / 1447 | 1160 / 1176 | 1340 / 1385 |
| Symfony + swoole-bundle (no coroutines) | 1 | 1015 / 1798 | 386 / 655 | 181 / 364 | 101 / 203 | 46 / 90 |
| Symfony + swoole-bundle (no coroutines) | 8 | 1375 / 2074 | 1033 / 1310 | 930 / 1356 | 686 / 1009 | 359 / 705 |
| Symfony + Swoole | 1 | 1073 / 1665 | 389 / 663 | 180 / 358 | 101 / 204 | 46 / 90 |
| Symfony + Swoole | 8 | 1429 / 2016 | 1071 / 1302 | 915 / 1308 | 691 / 1019 | 359 / 709 |
| Symfony + FrankenPHP | 1 | 936 / 1517 | 385 / 640 | 186 / 372 | 101 / 205 | 45 / 91 |
| Symfony + FrankenPHP | 8 | 969 / 1794 | 979 / 1270 | 1021 / 1313 | 693 / 1007 | 361 / 701 |

![](site/coroutines/charts/heavy-symfony-orm-projections-latency.svg)

#### Database latency: Laravel, Eloquent

Requests a second, by the round trip to the database: 0 is the same host, 0.25 ms the same availability zone, 1 to 2 ms another zone or a proxy in between, 5 ms a slow query. A blocking worker waits out every round trip; 8 workers a CPU postpone that, at their cost in memory.

| Runner | Workers per CPU | 0 ms | 0.25 ms | 1 ms | 2 ms | 5 ms |
|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 345 / 559 | 266 / 388 | 329 / 479 | 288 / 391 | 324 / 477 |
| Laravel + Octane (Swoole) | 1 | 264 / 389 | 124 / 218 | 77 / 145 | 45 / 88 | 21 / 43 |
| Laravel + Octane (Swoole) | 8 | 228 / 253 | 183 / 252 | 204 / 309 | 169 / 258 | 148 / 252 |
| Laravel PHP | 1 | 290 / 411 | 142 / 242 | 80 / 154 | 46 / 91 | 22 / 44 |
| Laravel PHP | 8 | 321 / 406 | 230 / 317 | 268 / 407 | 218 / 318 | 156 / 301 |

![](site/coroutines/charts/heavy-laravel-eloquent-latency.svg)

#### Same load: Symfony, ORM projections, 1 ms database round trip

Every runner gets the same arrival rate, 70% of what the coroutine runner served: which worker counts sustain it, how long requests take, and what it costs.

| Runner | Workers per CPU | Requests/s asked | Sustained | p50 (ms) | p95 (ms) | p99 (ms) | Peak RAM (MiB) | DB connections |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | 734 / 918 | yes / yes | 7.6 / 9.5 | 10.1 / 13.8 | 13.7 / 19.3 | 81.3 / 95.7 | 40 / 45 |
| Symfony + swoole-bundle (no coroutines) | 1 | 734 / 918 | no / no | 11431.9 / 9465.9 | 21700.6 / 17965.1 | 22618.1 / 18817.0 | 59.8 / 64.1 | 1 / 2 |
| Symfony + swoole-bundle (no coroutines) | 2 | 734 / 918 | no / no | 8177.7 / 4692.0 | 15478.8 / 8982.5 | 16191.5 / 9580.5 | 64.2 / 73.6 | 2 / 4 |
| Symfony + swoole-bundle (no coroutines) | 4 | 734 / 918 | no / yes | 3077.1 / 9.9 | 5863.4 / 17.7 | 6436.9 / 29.1 | 73.7 / 92.2 | 4 / 8 |
| Symfony + swoole-bundle (no coroutines) | 8 | 734 / 918 | yes / yes | 7.9 / 8.0 | 16.0 / 11.0 | 24.1 / 15.7 | 91.7 / 127.5 | 8 / 16 |
| Symfony + swoole-bundle (no coroutines) | 16 | 734 / 918 | yes / yes | 8.6 / 8.8 | 11.6 / 13.1 | 15.7 / 20.4 | 127.5 / 197.8 | 16 / 32 |
| Symfony + Swoole | 1 | 734 / 918 | no / no | 11391.0 / 9424.9 | 21618.7 / 17981.4 | 22519.8 / 18898.9 | 46.4 / 52.8 | 1 / 2 |
| Symfony + Swoole | 2 | 734 / 918 | no / no | 8001.5 / 4728.8 | 15462.4 / 9064.4 | 16601.1 / 9744.4 | 51.4 / 60.6 | 2 / 4 |
| Symfony + Swoole | 4 | 734 / 918 | no / no | 2847.7 / 9.7 | 5920.8 / 19.1 | 6862.8 / 28.6 | 60.3 / 77.2 | 4 / 8 |
| Symfony + Swoole | 8 | 734 / 918 | yes / yes | 7.9 / 8.2 | 13.3 / 11.5 | 21.3 / 17.3 | 77.5 / 111.3 | 8 / 16 |
| Symfony + Swoole | 16 | 734 / 918 | yes / yes | 9.1 / 8.4 | 12.4 / 12.3 | 16.8 / 18.1 | 111.4 / 178.4 | 16 / 32 |
| Symfony + FrankenPHP | 1 | 734 / 918 | no / no | 11399.2 / 9392.1 | 21635.1 / 17850.4 | 22536.2 / 18604.0 | 55.9 / 72.0 | 1 / 2 |
| Symfony + FrankenPHP | 2 | 734 / 918 | no / no | 7874.6 / 4925.4 | 14905.3 / 9285.6 | 15536.1 / 9678.8 | 60.7 / 86.1 | 2 / 4 |
| Symfony + FrankenPHP | 4 | 734 / 918 | no / no | 2548.7 / 17.1 | 4786.2 / 46.7 | 4974.6 / 58.6 | 78.3 / 91.7 | 4 / 8 |
| Symfony + FrankenPHP | 8 | 734 / 918 | no / yes | 11.6 / 9.1 | 22.1 / 13.8 | 29.4 / 21.3 | 94.2 / 122.1 | 8 / 16 |
| Symfony + FrankenPHP | 16 | 734 / 918 | no / no | 11554.8 / 8.7 | 21897.2 / 12.6 | 22814.7 / 18.3 | 110.7 / 171.5 | 16 / 32 |

![](site/coroutines/charts/heavy-symfony-orm-projections-load-p99.svg)

![](site/coroutines/charts/heavy-symfony-orm-projections-load-ram.svg)

#### Same load: Laravel, Eloquent, 1 ms database round trip

Every runner gets the same arrival rate, 70% of what the coroutine runner served: which worker counts sustain it, how long requests take, and what it costs.

| Runner | Workers per CPU | Requests/s asked | Sustained | p50 (ms) | p95 (ms) | p99 (ms) | Peak RAM (MiB) | DB connections |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 180 / 246 | yes / yes | 18.6 / 19.6 | 22.2 / 23.5 | 24.8 / 26.5 | 134.2 / 147.3 | 36 / 40 |
| Laravel + Octane (Swoole) | 1 | 180 / 246 | no / no | 9383.9 / 7125.0 | 17801.2 / 14782.5 | 18554.9 / 15822.8 | 113.4 / 139.2 | 1 / 2 |
| Laravel + Octane (Swoole) | 2 | 180 / 246 | no / no | 4962.3 / 3712.0 | 11128.8 / 7198.7 | 12447.7 / 7821.3 | 139.2 / 188.1 | 2 / 4 |
| Laravel + Octane (Swoole) | 4 | 180 / 246 | no / no | 2163.7 / 1463.8 | 5167.1 / 3646.5 | 6113.3 / 4429.8 | 188.4 / 287.0 | 4 / 8 |
| Laravel + Octane (Swoole) | 8 | 180 / 246 | no / no | 1599.0 / 2188.3 | 4021.2 / 4778.0 | 5167.1 / 5707.8 | 286.9 / 484.5 | 8 / 16 |
| Laravel + Octane (Swoole) | 16 | 180 / 246 | no / no | 2530.3 / 2817.0 | 5630.0 / 6416.4 | 6735.9 / 7395.3 | 484.5 / 873.6 | 16 / 32 |
| Laravel PHP | 1 | 180 / 246 | no / no | 8949.8 / 6678.5 | 17096.7 / 12898.3 | 17817.6 / 13463.6 | 126.9 / 142.8 | 1 / 2 |
| Laravel PHP | 2 | 180 / 246 | no / no | 4479.0 / 1574.4 | 8663.0 / 2690.0 | 9031.7 / 2796.5 | 135.6 / 157.6 | 2 / 4 |
| Laravel PHP | 4 | 180 / 246 | no / yes | 313.5 / 22.4 | 455.8 / 28.6 | 490.1 / 38.9 | 148.3 / 180.3 | 4 / 8 |
| Laravel PHP | 8 | 180 / 246 | yes / yes | 24.0 / 22.4 | 35.0 / 28.5 | 43.2 / 43.8 | 173.7 / 223.1 | 8 / 16 |
| Laravel PHP | 16 | 180 / 246 | yes / yes | 25.4 / 23.3 | 89.8 / 34.0 | 155.1 / 79.1 | 225.6 / 288.7 | 16 / 32 |

![](site/coroutines/charts/heavy-laravel-eloquent-load-p99.svg)

![](site/coroutines/charts/heavy-laravel-eloquent-load-ram.svg)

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
- Median RPS, p95/p99 latency, CPU per request and peak memory.

Symfony + TrueAsync uses Symfony 8.2, Spawn 0.2.3 and TrueAsync 1.1.0 (PHP 8.6 development build), with one native server worker, function JIT and Spawn’s PDO pool. Both ORM scalar projections and DBAL reuse the existing Symfony application.

Symfony + swoole-bundle uses the same application on [swoole-bundle](https://github.com/symfony-swoole/swoole-bundle) 0.38.0 with coroutines enabled, on PHP 8.6 (Debian): one OpenSwoole 26.11.1 worker per application CPU in reactor mode, each serving up to 50 requests at once from up to 50 pooled Doctrine connections that it keeps between requests. Its resetter bundle checks a connection at most once in 20 seconds rather than with a ping before every request.

Symfony + swoole-bundle (no coroutines) is the same image built with coroutines off: four blocking workers, like Symfony + Swoole, each with one Doctrine connection. The master process hands every request to a worker that is idle (process mode, preemptive dispatch), as blocking workers need. The two swoole-bundle runners differ only in coroutines.

Laravel + Octane (Swoole) runs the Laravel application on Octane's Swoole server (Swoole 6.2.6, PHP 8.5): four blocking workers, one request each, tracing JIT.

Laravel + Nitromethane runs the same application on [Nitromethane](https://github.com/symfony-swoole/laravel-nitromethane) (its master branch) with coroutines: one OpenSwoole 26.11.1 worker per application CPU, each serving up to 50 requests at once from up to 50 pooled connections, PHP 8.5 on Debian, tracing JIT.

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
