# Framework Benchmarks

An open, community-driven benchmark project comparing web frameworks, runtimes, and programming languages under identical workloads and resource constraints.

[Explore the interactive benchmark tables](https://symfony-swoole.github.io/framework-benchmarks/).

[![Benchmarks](https://github.com/symfony-swoole/framework-benchmarks/actions/workflows/multicpu.yml/badge.svg)](https://github.com/symfony-swoole/framework-benchmarks/actions/workflows/multicpu.yml)

## Results

<!-- BENCHMARK_RESULTS_START -->

Latest complete benchmark: [GitHub Actions #50719302124](https://github.com/Rastusik/framework-benchmarks/actions/runs/50719302124).

All paired values are **1 vCPU / 2 vCPU**. Ranked by 1 vCPU throughput.

### Full ORM (entities / models)

| Framework/runtime | RPS | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Laravel Rust | 2496.3 / 3967.2 | 20.90 / 14.19 | 23.40 / 17.59 | 0.401 / 0.480 | 35.0 / 77.3 | 1.63 / 1.69 | 7.3 / 10.0 | 47.1 / 65.5 |
| Laravel Go | 1851.4 / 2962.1 | 34.00 / 22.44 | 41.20 / 28.04 | 0.540 / 0.630 | 37.9 / 65.3 | 1.97 / 2.23 | 5.9 / 8.2 | 56.3 / 71.1 |
| Symfony + Swoole (objects) | 1202.5 / 2260.1 | 65.82 / 43.25 | 122.27 / 52.40 | 0.819 / 0.821 | 57.3 / 58.2 | 1.78 / 1.98 | 4.0 / 7.1 | 27.6 / 38.6 |
| Symfony + swoole-bundle (no coroutines, entities) | 1172.8 / 2064.1 | 62.51 / 38.42 | 79.58 / 65.39 | 0.812 / 0.826 | 72.9 / 72.1 | 2.24 / 1.89 | 4.0 / 6.2 | 26.2 / 38.4 |
| Symfony + swoole-bundle (coroutines, entities) | 1100.7 / 2229.8 | 44.37 / 29.54 | 45.20 / 33.52 | 0.909 / 0.895 | 78.6 / 90.9 | 2.14 / 1.84 | 3.9 / 6.2 | 27.6 / 36.6 |
| Symfony + FrankenPHP (objects) | 1031.1 / 1778.3 | 45.68 / 25.96 | 49.36 / 29.46 | 0.967 / 1.100 | 94.4 / 84.2 | 2.00 / 2.64 | 3.2 / 5.6 | 20.0 / 33.1 |
| Webman + Swoole | 890.4 / 1198.5 | 65.63 / 66.02 | 74.91 / 78.37 | 1.124 / 1.667 | 89.2 / 94.8 | 3.07 / 3.82 | 2.5 / 4.1 | 21.3 / 29.3 |
| Webman + Fiber | 820.7 / 1344.0 | 89.25 / 53.33 | 98.40 / 72.48 | 1.218 / 1.474 | 79.4 / 86.7 | 2.43 / 3.92 | 2.7 / 4.4 | 20.6 / 28.4 |
| Webman + Swow | 812.0 / 1165.4 | 76.13 / 57.87 | 90.02 / 71.71 | 1.232 / 1.716 | 84.6 / 91.5 | 3.60 / 4.11 | 2.4 / 3.9 | 20.0 / 27.1 |
| [FastLara](https://github.com/FastLara/laravel) | 654.3 / 1113.0 | 68.13 / 41.90 | 74.85 / 45.62 | 1.512 / 1.731 | 109.0 / 103.4 | 2.40 / 3.35 | 2.2 / 4.0 | 24.3 / 30.3 |
| Symfony PHP (objects) | 525.5 / 957.0 | 84.38 / 46.51 | 89.18 / 52.24 | 1.897 / 2.029 | 89.9 / 105.4 | 3.46 / 3.79 | 1.8 / 3.0 | 14.3 / 19.6 |
| Hypervel + Swoole | 513.0 / 1023.9 | 150.46 / 54.26 | 158.02 / 59.95 | 1.949 / 1.951 | 93.3 / 93.9 | 2.89 / 3.21 | 1.9 / 3.1 | 17.4 / 25.5 |
| Yii3 + FrankenPHP | 437.4 / 765.2 | 101.22 / 58.26 | 106.66 / 62.64 | 2.275 / 2.573 | 63.4 / 64.7 | 3.23 / 4.60 | 1.8 / 3.0 | 12.1 / 18.1 |
| FastLara (classic) | 263.4 / 425.8 | 163.01 / 109.98 | 170.05 / 124.58 | 3.757 / 4.585 | 77.4 / 81.4 | 4.65 / 6.22 | 1.0 / 1.8 | 10.8 / 16.2 |
| Tempest + FrankenPHP | 258.3 / 442.5 | 163.39 / 96.86 | 168.77 / 103.33 | 3.853 / 4.339 | 80.9 / 93.9 | 4.81 / 5.34 | 1.1 / 1.7 | 8.7 / 12.1 |
| Laravel PHP | 208.9 / 347.1 | 205.25 / 128.42 | 213.44 / 137.15 | 4.783 / 5.713 | 147.1 / 157.1 | 7.17 / 6.73 | 0.9 / 1.4 | 10.6 / 10.9 |
| Laravel PHP (classic) | 157.4 / 233.9 | 270.46 / 193.34 | 278.91 / 207.17 | 6.338 / 8.457 | 72.3 / 79.6 | 7.75 / 8.71 | 0.7 / 1.1 | 7.9 / 10.5 |

### ORM (projections)

| Framework/runtime | RPS | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Symfony + Swoole | 1976.6 / 3421.8 | 38.90 / 21.56 | 56.08 / 38.10 | 0.489 / 0.500 | 57.1 / 58.0 | 1.67 / 1.60 | 7.1 / 10.0 | 45.3 / 68.0 |
| Symfony + swoole-bundle (no coroutines) | 1860.1 / 3300.6 | 32.88 / 25.82 | 60.05 / 44.98 | 0.520 / 0.522 | 70.4 / 70.7 | 1.33 / 1.52 | 6.4 / 9.7 | 40.3 / 66.4 |
| Symfony + swoole-bundle (coroutines) | 1740.1 / 3521.5 | 28.07 / 14.52 | 28.68 / 16.04 | 0.575 / 0.566 | 74.9 / 85.3 | 1.58 / 1.54 | 5.9 / 10.3 | 43.9 / 73.7 |
| Symfony + TrueAsync (Spawn) | 1678.1 / 1810.7 | 30.46 / 29.05 | 31.85 / 31.37 | 0.596 / 0.552 | 58.1 / 58.0 | 1.71 / 2.03 | 6.1 / 5.2 | 42.3 / 37.8 |
| Symfony + FrankenPHP | 1553.3 / 2694.9 | 31.83 / 17.06 | 40.24 / 21.06 | 0.640 / 0.693 | 96.9 / 86.9 | 2.26 / 2.14 | 5.1 / 7.9 | 37.4 / 52.9 |
| Symfony PHP | 575.2 / 1047.8 | 77.79 / 41.65 | 82.53 / 46.70 | 1.733 / 1.842 | 95.4 / 90.7 | 3.98 / 4.09 | 1.8 / 3.3 | 19.0 / 22.7 |

### Raw SQL / Query Builder

| Framework/runtime | RPS | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Webman + Fiber ⚠ | 3104.8 / 4744.0 | 23.90 / 15.03 | 31.96 / 18.28 | 0.320 / 0.366 | 64.7 / 68.6 | 1.60 / 1.55 | 9.0 / 12.5 | 56.1 / 82.7 |
| Webman + Swoole ⚠ | 3088.1 / 5034.8 | 22.60 / 15.72 | 27.40 / 28.38 | 0.324 / 0.358 | 99.2 / 114.9 | 1.49 / 1.38 | 7.7 / 11.9 | 55.4 / 91.4 |
| Webman + Swow ⚠ | 3051.8 / 4969.9 | 22.74 / 15.86 | 27.64 / 26.57 | 0.328 / 0.370 | 92.1 / 107.7 | 1.72 / 1.44 | 7.2 / 11.4 | 51.7 / 88.1 |
| Symfony + Swoole (DBAL) | 2483.2 / 4013.7 | 27.18 / 16.57 | 50.38 / 27.29 | 0.374 / 0.383 | 51.3 / 51.4 | 1.08 / 1.37 | 8.5 / 11.9 | 51.5 / 77.3 |
| Symfony + swoole-bundle (no coroutines, DBAL) | 2311.2 / 3777.0 | 37.87 / 22.57 | 69.47 / 39.89 | 0.404 / 0.415 | 63.9 / 63.7 | 1.17 / 1.37 | 7.8 / 11.4 | 48.1 / 74.8 |
| Symfony + swoole-bundle (coroutines, DBAL) ⚠ | 2285.1 / 4506.8 | 21.42 / 13.79 | 22.01 / 17.13 | 0.438 / 0.439 | 67.2 / 77.1 | 1.21 / 1.45 | 7.9 / 12.6 | 56.5 / 94.9 |
| Symfony + TrueAsync (Spawn, DBAL) | 2234.8 / 2433.7 | 22.97 / 22.04 | 24.18 / 23.96 | 0.447 / 0.411 | 51.6 / 52.3 | 1.59 / 2.08 | 7.8 / 7.1 | 52.6 / 48.5 |
| Laravel Go (Query Builder) | 1938.2 / 3144.9 | 32.38 / 21.11 | 39.22 / 26.30 | 0.516 / 0.569 | 38.1 / 57.5 | 1.60 / 1.84 | 6.4 / 8.2 | 57.0 / 73.1 |
| Symfony + FrankenPHP (DBAL) | 1761.5 / 3249.2 | 32.63 / 14.46 | 36.78 / 18.23 | 0.467 / 0.551 | 90.4 / 78.3 | 1.25 / 1.58 | 4.6 / 9.5 | 41.6 / 66.0 |
| Symfony PHP (DBAL) | 998.9 / 1749.2 | 46.10 / 25.27 | 49.97 / 29.91 | 0.986 / 1.050 | 92.2 / 83.4 | 1.66 / 2.48 | 3.3 / 5.6 | 24.2 / 37.8 |
| FastLara (projection) | 849.8 / 1493.9 | 53.04 / 29.26 | 57.07 / 34.90 | 1.162 / 1.227 | 102.0 / 100.3 | 1.98 / 2.67 | 3.0 / 4.8 | 26.4 / 39.7 |
| Laravel PHP (projection) | 726.4 / 1292.5 | 61.42 / 33.81 | 65.89 / 39.34 | 1.362 / 1.439 | 160.5 / 149.9 | 2.89 / 2.30 | 2.8 / 3.9 | 27.6 / 35.0 |
| Tempest + FrankenPHP | 453.8 / 760.6 | 98.72 / 55.54 | 132.16 / 66.08 | 2.191 / 2.420 | 78.2 / 90.9 | 3.98 / 3.48 | 2.3 / 2.5 | 15.0 / 15.8 |

Every database reply held 250 µs, as a network round trip between servers in one data center or availability zone.

### Full ORM (entities / models), 250 µs database round trip

| Framework/runtime | RPS | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Laravel Rust | 1655.3 / 1959.1 | 31.64 / 28.97 | 36.08 / 42.45 | 0.604 / 0.948 | 34.7 / 65.0 | 2.75 / 2.79 | 9.7 / 10.8 | 54.8 / 67.7 |
| Laravel Go | 1231.0 / 1367.2 | 52.91 / 48.53 | 65.33 / 60.75 | 0.805 / 1.312 | 36.9 / 46.3 | 4.23 / 4.51 | 7.4 / 7.5 | 57.3 / 63.4 |
| Symfony + swoole-bundle (coroutines, entities) | 886.5 / 1263.7 | 55.06 / 39.41 | 56.82 / 43.60 | 1.128 / 1.137 | 78.1 / 86.4 | 3.07 / 3.10 | 4.3 / 6.5 | 30.2 / 43.8 |
| Symfony + Swoole (objects) | 854.6 / 988.0 | 96.10 / 80.54 | 118.82 / 153.79 | 1.041 / 1.264 | 58.3 / 58.5 | 3.02 / 3.15 | 4.0 / 4.4 | 24.7 / 26.2 |
| Symfony + swoole-bundle (no coroutines, entities) | 851.0 / 986.2 | 79.71 / 59.38 | 147.78 / 102.37 | 1.045 / 1.033 | 72.8 / 72.5 | 3.27 / 3.14 | 3.4 / 5.0 | 24.2 / 25.3 |
| Symfony + FrankenPHP (objects) | 799.7 / 962.6 | 56.37 / 44.88 | 60.82 / 48.66 | 1.238 / 1.932 | 77.5 / 72.8 | 3.40 / 3.56 | 4.1 / 4.9 | 27.2 / 33.8 |
| Webman + Swoole | 626.6 / 813.4 | 103.07 / 81.57 | 111.97 / 93.54 | 1.597 / 2.456 | 90.8 / 94.4 | 4.92 / 4.97 | 3.0 / 4.3 | 25.0 / 34.1 |
| Webman + Fiber | 623.9 / 789.6 | 116.00 / 91.42 | 128.67 / 99.74 | 1.589 / 2.386 | 79.3 / 83.3 | 4.77 / 4.77 | 3.1 / 4.2 | 23.4 / 31.5 |
| Webman + Swow | 594.3 / 728.7 | 140.74 / 92.32 | 192.70 / 116.13 | 1.683 / 2.739 | 86.5 / 92.2 | 5.05 / 5.07 | 2.9 / 4.0 | 24.3 / 31.7 |
| [FastLara](https://github.com/FastLara/laravel) | 512.0 / 622.0 | 85.28 / 69.15 | 93.15 / 75.17 | 1.834 / 2.653 | 93.8 / 107.6 | 5.65 / 5.67 | 2.9 / 3.3 | 25.9 / 31.9 |
| Symfony PHP (objects) | 437.2 / 529.0 | 99.10 / 81.63 | 106.14 / 85.98 | 2.271 / 3.586 | 88.1 / 88.8 | 5.51 / 6.39 | 2.3 / 3.1 | 17.1 / 21.6 |
| Hypervel + Swoole | 350.3 / 402.6 | 130.72 / 159.04 | 135.36 / 168.51 | 2.835 / 4.928 | 93.8 / 94.1 | 6.63 / 6.63 | 2.2 / 2.5 | 19.4 / 23.6 |
| Yii3 + FrankenPHP | 307.9 / 391.5 | 142.78 / 109.47 | 150.59 / 114.02 | 3.186 / 4.903 | 60.3 / 66.9 | 6.40 / 6.89 | 2.2 / 2.9 | 13.3 / 16.1 |
| FastLara (classic) | 188.6 / 247.6 | 230.72 / 169.66 | 241.98 / 176.06 | 4.907 / 7.485 | 71.7 / 79.4 | 10.42 / 10.14 | 1.3 / 1.6 | 13.3 / 17.2 |
| Tempest + FrankenPHP | 168.0 / 178.4 | 250.69 / 232.00 | 264.58 / 238.91 | 5.690 / 9.730 | 81.8 / 84.8 | 9.00 / 9.26 | 1.3 / 1.4 | 9.0 / 8.8 |
| Laravel PHP | 134.0 / 154.3 | 317.82 / 273.28 | 332.42 / 280.70 | 7.435 / 12.836 | 146.8 / 151.7 | 11.52 / 11.67 | 1.0 / 1.1 | 8.9 / 9.8 |
| Laravel PHP (classic) | 100.3 / 118.3 | 423.55 / 352.90 | 448.13 / 362.62 | 9.827 / 16.627 | 72.9 / 74.7 | 16.12 / 16.70 | 0.8 / 0.9 | 8.4 / 9.7 |

### ORM (projections), 250 µs database round trip

| Framework/runtime | RPS | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1483.0 / 1826.6 | 32.94 / 53.42 | 34.10 / 97.12 | 0.674 / 0.834 | 73.2 / 84.4 | 2.66 / 2.94 | 7.4 / 10.0 | 49.2 / 70.1 |
| Symfony + TrueAsync (Spawn) | 1386.6 / 1405.1 | 36.72 / 36.18 | 38.93 / 38.35 | 0.719 / 0.710 | 58.2 / 59.8 | 3.19 / 3.15 | 7.4 / 7.0 | 46.4 / 46.1 |
| Symfony + Swoole | 1253.8 / 1630.9 | 62.77 / 45.58 | 116.00 / 78.56 | 0.606 / 0.668 | 56.7 / 57.9 | 2.61 / 2.85 | 6.3 / 7.1 | 39.8 / 45.4 |
| Symfony + FrankenPHP | 1253.0 / 1488.3 | 36.88 / 30.47 | 40.82 / 36.14 | 0.777 / 1.082 | 78.4 / 72.4 | 3.17 / 3.13 | 6.6 / 7.8 | 41.3 / 51.5 |
| Symfony + swoole-bundle (no coroutines) | 1227.6 / 1344.5 | 61.01 / 67.94 | 101.66 / 129.70 | 0.629 / 0.701 | 71.9 / 71.9 | 2.89 / 2.61 | 5.8 / 7.2 | 38.7 / 44.5 |
| Symfony PHP | 483.9 / 668.9 | 90.34 / 66.08 | 96.67 / 70.18 | 2.055 / 2.799 | 86.6 / 81.8 | 5.23 / 5.42 | 2.7 / 3.4 | 18.9 / 25.0 |

### Raw SQL / Query Builder, 250 µs database round trip

| Framework/runtime | RPS | p95 (ms) | p99 (ms) | CPU/request (ms) | Peak RAM (MiB) | p95 at 50 RPS (ms) | zrk CPU % | DB CPU % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines, DBAL) | 1880.5 / 1825.2 | 28.50 / 67.23 | 46.13 / 106.59 | 0.528 / 0.618 | 68.4 / 75.0 | 2.45 / 2.54 | 10.7 / 10.0 | 67.3 / 69.9 |
| Webman + Swoole | 1857.3 / 1786.4 | 41.04 / 69.60 | 69.28 / 108.51 | 0.523 / 0.806 | 81.6 / 95.8 | 2.59 / 2.73 | 10.4 / 9.7 | 67.0 / 69.1 |
| Webman + Swow | 1818.1 / 1841.5 | 37.87 / 63.06 | 55.82 / 104.74 | 0.546 / 0.838 | 82.6 / 89.9 | 2.52 / 2.66 | 10.1 / 9.7 | 64.1 / 68.8 |
| Symfony + TrueAsync (Spawn, DBAL) | 1734.3 / 1758.8 | 29.42 / 28.97 | 32.82 / 31.85 | 0.562 / 0.556 | 54.0 / 52.4 | 2.77 / 2.89 | 9.5 / 9.2 | 59.9 / 59.1 |
| Webman + Fiber | 1570.0 / 1771.3 | 40.46 / 40.11 | 54.29 / 44.14 | 0.527 / 0.715 | 55.2 / 59.2 | 2.66 / 2.56 | 8.4 / 9.3 | 51.5 / 61.3 |
| Symfony + FrankenPHP (DBAL) | 1459.0 / 1607.7 | 32.38 / 28.81 | 35.95 / 33.68 | 0.643 / 0.882 | 68.9 / 66.2 | 2.77 / 2.96 | 8.1 / 8.3 | 49.6 / 55.5 |
| Symfony + Swoole (DBAL) | 1340.8 / 1456.4 | 64.88 / 50.54 | 119.71 / 96.93 | 0.481 / 0.517 | 51.6 / 51.7 | 2.37 / 2.44 | 5.3 / 7.6 | 34.8 / 48.5 |
| Symfony + swoole-bundle (no coroutines, DBAL) | 1332.0 / 1435.5 | 48.11 / 49.23 | 84.06 / 94.37 | 0.494 / 0.546 | 64.2 / 64.6 | 2.44 / 2.53 | 6.2 / 7.6 | 41.7 / 47.3 |
| Laravel Go (Query Builder) | 1287.5 / 1389.4 | 50.67 / 47.70 | 62.13 / 59.79 | 0.769 / 1.286 | 36.5 / 62.6 | 4.23 / 4.48 | 7.7 / 7.7 | 58.0 / 63.2 |
| Symfony PHP (DBAL) | 762.4 / 950.1 | 57.65 / 45.87 | 62.54 / 51.25 | 1.235 / 1.746 | 79.0 / 75.1 | 4.30 / 4.03 | 4.2 / 4.9 | 28.2 / 35.5 |
| FastLara (projection) | 634.5 / 739.2 | 69.86 / 60.05 | 76.38 / 66.66 | 1.427 / 2.028 | 89.5 / 99.4 | 5.08 / 5.19 | 3.7 / 4.1 | 33.1 / 39.3 |
| Laravel PHP (projection) | 550.7 / 660.0 | 80.03 / 65.57 | 88.03 / 72.42 | 1.681 / 2.440 | 142.2 / 150.2 | 5.52 / 5.25 | 3.1 / 3.5 | 28.9 / 34.9 |
| Tempest + FrankenPHP | 298.2 / 314.4 | 143.68 / 134.98 | 149.70 / 140.86 | 3.018 / 4.888 | 75.8 / 90.1 | 6.17 / 6.11 | 1.7 / 1.9 | 13.0 / 13.7 |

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
