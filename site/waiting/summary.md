Latest complete run: [GitHub Actions #51122484084](https://github.com/symfony-swoole/framework-benchmarks/actions/runs/51122484084).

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

![](charts/symfony-external.svg)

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

![](charts/symfony-users.svg)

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

![](charts/symfony-isolation.svg)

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

![](charts/symfony-report.svg)

#### Symfony: how many database connections coroutines need

The standard feed, 40 users, one coroutine worker that may open this many connections. A request that needs one while all are in use waits for it. So a coroutine worker does not need a connection for each request.

| Runner | Connections allowed | RPS | p50 | p99 | CPU used | Connections open |
|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 4 | 1,307 | 31 ms | 35 ms | 69% | 5 |
| Symfony + swoole-bundle (coroutines) | 8 | 1,978 | 20 ms | 23 ms | 99% | 9 |
| Symfony + swoole-bundle (coroutines) | 16 | 2,216 | 18 ms | 20 ms | 100% | 17 |
| Symfony + swoole-bundle (coroutines) | 50 | 2,134 | 19 ms | 20 ms | 100% | 40 |

![](charts/symfony-pool.svg)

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

![](charts/laravel-external.svg)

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

![](charts/laravel-users.svg)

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

![](charts/laravel-isolation.svg)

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

![](charts/laravel-report.svg)

#### Laravel: how many database connections coroutines need

The standard feed, 40 users, one coroutine worker that may open this many connections. A request that needs one while all are in use waits for it. So a coroutine worker does not need a connection for each request.

| Runner | Connections allowed | RPS | p50 | p99 | CPU used | Connections open |
|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 4 | 302 | 132 ms | 141 ms | 80% | 4 |
| Laravel + Nitromethane (coroutines) | 8 | 367 | 109 ms | 115 ms | 96% | 8 |
| Laravel + Nitromethane (coroutines) | 16 | 380 | 105 ms | 110 ms | 100% | 16 |
| Laravel + Nitromethane (coroutines) | 50 | 376 | 106 ms | 111 ms | 100% | 23 |

![](charts/laravel-pool.svg)

Medians of three trials. Failed: the user gave up after 10 seconds, or the server answered with an error or refused the request. Failed requests count in p50 and p99 with the time until they failed, so a server that refuses most requests at once shows a short p50.
