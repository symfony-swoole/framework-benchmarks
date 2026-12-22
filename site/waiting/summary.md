Latest complete run: [GitHub Actions #51094370438](https://github.com/symfony-swoole/framework-benchmarks/actions/runs/51094370438).

Most requests of a real application wait: for a payment provider, a search service, an AI model, a slow query. A blocking worker waits with them and serves nobody else; with coroutines the worker serves other requests meanwhile. These four experiments measure that, on one vCPU, with the database a millisecond away. Blocking runners have 8, 32 and 128 workers, coroutine runners one.

All of it measured on one CPU type: Intel(R) Xeon(R) 6975P-C.

The experiments are chosen for what coroutines are for. Where a request hardly waits they gain little: see the workers against coroutines benchmarks, on the same applications.

### Symfony

- **Another service takes a second:** one coroutine worker serves 400 requests a second in 166 MiB. The best blocking setup, Symfony + FrankenPHP with 128 workers, serves 128 in 322 MiB.
- **A partner slows down to 3 seconds:** visitors who do not need it wait 5 ms at the 99th percentile with coroutines. With blocking workers: 25.1 s (Symfony + swoole-bundle (no coroutines), 8 workers), 25.6 s (Symfony + swoole-bundle (no coroutines), 32 workers), 5 ms (Symfony + swoole-bundle (no coroutines), 128 workers), 22.0 s (Symfony + FrankenPHP, 8 workers), 25.9 s (Symfony + FrankenPHP, 32 workers), 6 ms (Symfony + FrankenPHP, 128 workers).
- **A page of five slow queries:** 103 ms with coroutines, 510 ms without.

#### Symfony: waiting for another service

400 users, each sending the next request when the last one is answered, and giving up after 10 seconds. Every request first calls a service that takes this long, then reads the database. The most anyone could serve is 400 divided by the wait: 400 requests a second at one second, 200 at two. A runner that reaches that has nobody waiting for the application itself; its CPU shows how many more users it could take.

| Runner | Workers | Service takes | Served/s | Gave up | p50 | p99 | CPU used | Peak RAM (MiB) | DB connections |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | 100 ms | 1,752.7 | 0% | 227 ms | 244 ms | 100% | 175 | 21 |
| Symfony + swoole-bundle (coroutines) | 1 | 500 ms | 791.0 | 0% | 506 ms | 672 ms | 52% | 172 | 21 |
| Symfony + swoole-bundle (coroutines) | 1 | 1.0 s | 399.9 | 0% | 1.0 s | 1.2 s | 27% | 166 | 21 |
| Symfony + swoole-bundle (coroutines) | 1 | 2.0 s | 200.0 | 0% | 2.0 s | 2.3 s | 13% | 164 | 21 |
| Symfony + swoole-bundle (no coroutines) | 8 | 100 ms | 75.4 | 0% | 5.2 s | 5.9 s | 6% | 94 | 8 |
| Symfony + swoole-bundle (no coroutines) | 8 | 500 ms | 6.7 | 79% | 10.0 s | 10.0 s | 2% | 94 | 8 |
| Symfony + swoole-bundle (no coroutines) | 8 | 1.0 s | 2.9 | 91% | 10.0 s | 10.0 s | 1% | 94 | 8 |
| Symfony + swoole-bundle (no coroutines) | 8 | 2.0 s | 1.1 | 96% | 10.0 s | 10.0 s | 0% | 93 | 8 |
| Symfony + swoole-bundle (no coroutines) | 32 | 100 ms | 301.8 | 0% | 1.3 s | 3.2 s | 26% | 184 | 32 |
| Symfony + swoole-bundle (no coroutines) | 32 | 500 ms | 64.0 | 0% | 6.1 s | 8.6 s | 6% | 182 | 32 |
| Symfony + swoole-bundle (no coroutines) | 32 | 1.0 s | 13.5 | 65% | 10.0 s | 10.0 s | 3% | 187 | 32 |
| Symfony + swoole-bundle (no coroutines) | 32 | 2.0 s | 5.2 | 84% | 10.0 s | 10.0 s | 1% | 184 | 32 |
| Symfony + swoole-bundle (no coroutines) | 128 | 100 ms | 1,149.4 | 0% | 315 ms | 1.0 s | 99% | 459 | 128 |
| Symfony + swoole-bundle (no coroutines) | 128 | 500 ms | 255.5 | 0% | 1.5 s | 5.1 s | 22% | 456 | 128 |
| Symfony + swoole-bundle (no coroutines) | 128 | 1.0 s | 127.9 | 0% | 3.0 s | 7.0 s | 11% | 448 | 128 |
| Symfony + swoole-bundle (no coroutines) | 128 | 2.0 s | 59.9 | 12% | 4.1 s | 10.0 s | 6% | 444 | 128 |
| Symfony + FrankenPHP | 8 | 100 ms | 75.7 | 0% | 5.3 s | 5.3 s | 8% | 111 | 8 |
| Symfony + FrankenPHP | 8 | 500 ms | 5.2 | 84% | 10.0 s | 10.0 s | 2% | 109 | 8 |
| Symfony + FrankenPHP | 8 | 1.0 s | 2.5 | 92% | 10.0 s | 10.0 s | 1% | 105 | 8 |
| Symfony + FrankenPHP | 8 | 2.0 s | 1.1 | 96% | 10.0 s | 10.0 s | 1% | 105 | 8 |
| Symfony + FrankenPHP | 32 | 100 ms | 303.6 | 0% | 1.3 s | 1.4 s | 30% | 191 | 32 |
| Symfony + FrankenPHP | 32 | 500 ms | 64.0 | 0% | 6.1 s | 6.6 s | 7% | 174 | 32 |
| Symfony + FrankenPHP | 32 | 1.0 s | 9.9 | 74% | 10.0 s | 10.0 s | 4% | 176 | 32 |
| Symfony + FrankenPHP | 32 | 2.0 s | 4.6 | 86% | 10.0 s | 10.0 s | 2% | 170 | 32 |
| Symfony + FrankenPHP | 128 | 100 ms | 1,045.0 | 0% | 381 ms | 442 ms | 100% | 370 | 128 |
| Symfony + FrankenPHP | 128 | 500 ms | 252.7 | 0% | 1.5 s | 1.8 s | 28% | 344 | 128 |
| Symfony + FrankenPHP | 128 | 1.0 s | 128.0 | 0% | 3.0 s | 3.7 s | 14% | 322 | 128 |
| Symfony + FrankenPHP | 128 | 2.0 s | 64.0 | 0% | 6.0 s | 7.8 s | 8% | 327 | 128 |

![](charts/symfony-external.svg)

#### Symfony: one slow service, everyone else

300 visitors a second open a page that needs the database alone. Beside them, 20 requests a second call another service, which answers in 20 ms, and then slows down to 3 seconds. The numbers are the visitors': nothing they asked for became slower.

| Runner | Workers | Service | Visitors served/s | Gave up | p50 | p99 | Peak RAM (MiB) |
|---|---:|---|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | answers in 20 ms | 300 of 300 | 0% | 4 ms | 5 ms | 97 |
| Symfony + swoole-bundle (coroutines) | 1 | takes 3 s | 300 of 300 | 0% | 4 ms | 5 ms | 105 |
| Symfony + swoole-bundle (no coroutines) | 8 | answers in 20 ms | 300 of 300 | 0% | 4 ms | 5 ms | 93 |
| Symfony + swoole-bundle (no coroutines) | 8 | takes 3 s | 7 of 300 | 50% | 10.0 s | 25.1 s | 93 |
| Symfony + swoole-bundle (no coroutines) | 32 | answers in 20 ms | 300 of 300 | 0% | 4 ms | 5 ms | 184 |
| Symfony + swoole-bundle (no coroutines) | 32 | takes 3 s | 29 of 300 | 7% | 773 ms | 25.6 s | 187 |
| Symfony + swoole-bundle (no coroutines) | 128 | answers in 20 ms | 300 of 300 | 0% | 4 ms | 5 ms | 447 |
| Symfony + swoole-bundle (no coroutines) | 128 | takes 3 s | 300 of 300 | 0% | 4 ms | 5 ms | 440 |
| Symfony + FrankenPHP | 8 | answers in 20 ms | 300 of 300 | 0% | 4 ms | 5 ms | 98 |
| Symfony + FrankenPHP | 8 | takes 3 s | 7 of 300 | 49% | 2.7 s | 22.0 s | 96 |
| Symfony + FrankenPHP | 32 | answers in 20 ms | 300 of 300 | 0% | 4 ms | 5 ms | 162 |
| Symfony + FrankenPHP | 32 | takes 3 s | 29 of 300 | 10% | 1.5 s | 25.9 s | 158 |
| Symfony + FrankenPHP | 128 | answers in 20 ms | 300 of 300 | 0% | 4 ms | 5 ms | 256 |
| Symfony + FrankenPHP | 128 | takes 3 s | 300 of 300 | 0% | 4 ms | 6 ms | 255 |

![](charts/symfony-isolation.svg)

#### Symfony: a page of five slow queries

A report made from five database queries of 100 ms each. A connection runs one query at a time, so without coroutines they run one after the other. With coroutines each has a connection of its own and they run at once. (HTTP calls are different: curl can make several at once without coroutines.)

| Runner | Workers | Users | p50 | p99 | Pages/s | DB connections |
|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 1 | 1 | 103 ms | 104 ms | 9.7 | 40 |
| Symfony + swoole-bundle (coroutines) | 1 | 20 | 103 ms | 105 ms | 194.2 | 100 |
| Symfony + swoole-bundle (no coroutines) | 32 | 1 | 510 ms | 511 ms | 1.9 | 32 |
| Symfony + swoole-bundle (no coroutines) | 32 | 20 | 512 ms | 514 ms | 38.7 | 32 |
| Symfony + FrankenPHP | 32 | 1 | 510 ms | 511 ms | 1.9 | 32 |
| Symfony + FrankenPHP | 32 | 20 | 511 ms | 517 ms | 38.7 | 32 |

![](charts/symfony-report.svg)

#### Symfony: how many database connections coroutines need

The standard feed, 40 users, one coroutine worker that may open this many connections. A request that needs one while all are in use waits for it. So a coroutine worker does not need a connection for each request.

| Runner | Connections allowed | RPS | p50 | p99 | CPU used | Connections open |
|---|---:|---:|---:|---:|---:|---:|
| Symfony + swoole-bundle (coroutines) | 4 | 1,316 | 30 ms | 34 ms | 67% | 5 |
| Symfony + swoole-bundle (coroutines) | 8 | 2,047 | 19 ms | 23 ms | 99% | 9 |
| Symfony + swoole-bundle (coroutines) | 16 | 2,265 | 18 ms | 20 ms | 100% | 17 |
| Symfony + swoole-bundle (coroutines) | 50 | 2,128 | 19 ms | 20 ms | 100% | 40 |

![](charts/symfony-pool.svg)

### Laravel

- **Another service takes a second:** one coroutine worker serves 390 requests a second in 218 MiB. The best blocking setup, Laravel + Octane (FrankenPHP) with 128 workers, serves 127 in 561 MiB.
- **A partner slows down to 3 seconds:** visitors who do not need it wait 11 ms at the 99th percentile with coroutines. With blocking workers: 24.1 s (Laravel + Octane (Swoole), 8 workers), 20.4 s (Laravel + Octane (Swoole), 32 workers), 14 ms (Laravel + Octane (Swoole), 128 workers), 24.6 s (Laravel + Octane (FrankenPHP), 8 workers), 20.8 s (Laravel + Octane (FrankenPHP), 32 workers), 14 ms (Laravel + Octane (FrankenPHP), 128 workers).
- **A page of five slow queries:** 104 ms with coroutines, 516 ms without.

#### Laravel: waiting for another service

400 users, each sending the next request when the last one is answered, and giving up after 10 seconds. Every request first calls a service that takes this long, then reads the database. The most anyone could serve is 400 divided by the wait: 400 requests a second at one second, 200 at two. A runner that reaches that has nobody waiting for the application itself; its CPU shows how many more users it could take.

| Runner | Workers | Service takes | Served/s | Gave up | p50 | p99 | CPU used | Peak RAM (MiB) | DB connections |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 100 ms | 498.8 | 0% | 752 ms | 1.0 s | 100% | 163 | 20 |
| Laravel + Nitromethane (coroutines) | 1 | 500 ms | 487.0 | 0% | 854 ms | 1.1 s | 99% | 229 | 20 |
| Laravel + Nitromethane (coroutines) | 1 | 1.0 s | 390.4 | 0% | 1.0 s | 1.4 s | 73% | 218 | 20 |
| Laravel + Nitromethane (coroutines) | 1 | 2.0 s | 200.0 | 0% | 2.0 s | 2.5 s | 38% | 215 | 20 |
| Laravel + Octane (Swoole) | 8 | 100 ms | 69.5 | 0% | 5.6 s | 6.3 s | 22% | 301 | 8 |
| Laravel + Octane (Swoole) | 8 | 500 ms | 5.2 | 84% | 10.0 s | 10.0 s | 6% | 304 | 8 |
| Laravel + Octane (Swoole) | 8 | 1.0 s | 2.5 | 92% | 10.0 s | 10.0 s | 3% | 304 | 8 |
| Laravel + Octane (Swoole) | 8 | 2.0 s | 1.1 | 96% | 10.0 s | 10.0 s | 2% | 304 | 8 |
| Laravel + Octane (Swoole) | 32 | 100 ms | 248.0 | 0% | 1.2 s | 3.6 s | 73% | 931 | 32 |
| Laravel + Octane (Swoole) | 32 | 500 ms | 52.1 | 18% | 4.7 s | 10.0 s | 21% | 929 | 32 |
| Laravel + Octane (Swoole) | 32 | 1.0 s | 16.9 | 57% | 10.0 s | 10.0 s | 11% | 929 | 32 |
| Laravel + Octane (Swoole) | 32 | 2.0 s | 5.2 | 84% | 10.0 s | 10.0 s | 6% | 929 | 32 |
| Laravel + Octane (Swoole) | 128 | 100 ms | 259.4 | 0% | 1.0 s | 7.3 s | 99% | 3,447 | 128 |
| Laravel + Octane (Swoole) | 128 | 500 ms | 159.1 | 2% | 1.7 s | 10.0 s | 60% | 3,445 | 128 |
| Laravel + Octane (Swoole) | 128 | 1.0 s | 104.2 | 5% | 2.7 s | 10.0 s | 40% | 3,444 | 128 |
| Laravel + Octane (Swoole) | 128 | 2.0 s | 58.6 | 17% | 4.6 s | 10.0 s | 23% | 3,443 | 128 |
| Laravel + Octane (FrankenPHP) | 8 | 100 ms | 69.3 | 0% | 5.7 s | 5.9 s | 19% | 203 | 8 |
| Laravel + Octane (FrankenPHP) | 8 | 500 ms | 5.2 | 84% | 10.0 s | 10.0 s | 6% | 197 | 8 |
| Laravel + Octane (FrankenPHP) | 8 | 1.0 s | 2.5 | 92% | 10.0 s | 10.0 s | 3% | 194 | 8 |
| Laravel + Octane (FrankenPHP) | 8 | 2.0 s | 1.1 | 96% | 10.0 s | 10.0 s | 2% | 196 | 8 |
| Laravel + Octane (FrankenPHP) | 32 | 100 ms | 274.7 | 0% | 1.5 s | 1.5 s | 69% | 293 | 32 |
| Laravel + Octane (FrankenPHP) | 32 | 500 ms | 62.1 | 0% | 6.3 s | 6.7 s | 18% | 282 | 32 |
| Laravel + Octane (FrankenPHP) | 32 | 1.0 s | 9.9 | 74% | 10.0 s | 10.0 s | 9% | 278 | 32 |
| Laravel + Octane (FrankenPHP) | 32 | 2.0 s | 4.6 | 86% | 10.0 s | 10.0 s | 5% | 278 | 32 |
| Laravel + Octane (FrankenPHP) | 128 | 100 ms | 382.1 | 0% | 1.0 s | 1.4 s | 100% | 652 | 128 |
| Laravel + Octane (FrankenPHP) | 128 | 500 ms | 245.9 | 0% | 1.6 s | 2.0 s | 63% | 576 | 128 |
| Laravel + Octane (FrankenPHP) | 128 | 1.0 s | 126.7 | 0% | 3.1 s | 3.6 s | 34% | 561 | 128 |
| Laravel + Octane (FrankenPHP) | 128 | 2.0 s | 64.0 | 0% | 6.1 s | 7.6 s | 18% | 555 | 128 |

![](charts/laravel-external.svg)

#### Laravel: one slow service, everyone else

60 visitors a second open a page that needs the database alone. Beside them, 20 requests a second call another service, which answers in 20 ms, and then slows down to 3 seconds. The numbers are the visitors': nothing they asked for became slower.

| Runner | Workers | Service | Visitors served/s | Gave up | p50 | p99 | Peak RAM (MiB) |
|---|---:|---|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | answers in 20 ms | 60 of 60 | 0% | 10 ms | 11 ms | 138 |
| Laravel + Nitromethane (coroutines) | 1 | takes 3 s | 60 of 60 | 0% | 10 ms | 11 ms | 146 |
| Laravel + Octane (Swoole) | 8 | answers in 20 ms | 60 of 60 | 0% | 11 ms | 13 ms | 304 |
| Laravel + Octane (Swoole) | 8 | takes 3 s | 5 of 60 | 55% | 10.2 s | 24.1 s | 304 |
| Laravel + Octane (Swoole) | 32 | answers in 20 ms | 60 of 60 | 0% | 11 ms | 14 ms | 934 |
| Laravel + Octane (Swoole) | 32 | takes 3 s | 16 of 60 | 11% | 1.9 s | 20.4 s | 934 |
| Laravel + Octane (Swoole) | 128 | answers in 20 ms | 60 of 60 | 0% | 11 ms | 14 ms | 3,470 |
| Laravel + Octane (Swoole) | 128 | takes 3 s | 60 of 60 | 0% | 11 ms | 14 ms | 3,471 |
| Laravel + Octane (FrankenPHP) | 8 | answers in 20 ms | 60 of 60 | 0% | 10 ms | 13 ms | 189 |
| Laravel + Octane (FrankenPHP) | 8 | takes 3 s | 3 of 60 | 68% | 13.6 s | 24.6 s | 186 |
| Laravel + Octane (FrankenPHP) | 32 | answers in 20 ms | 60 of 60 | 0% | 10 ms | 13 ms | 273 |
| Laravel + Octane (FrankenPHP) | 32 | takes 3 s | 15 of 60 | 13% | 2.9 s | 20.8 s | 270 |
| Laravel + Octane (FrankenPHP) | 128 | answers in 20 ms | 60 of 60 | 0% | 11 ms | 13 ms | 485 |
| Laravel + Octane (FrankenPHP) | 128 | takes 3 s | 60 of 60 | 0% | 11 ms | 14 ms | 500 |

![](charts/laravel-isolation.svg)

#### Laravel: a page of five slow queries

A report made from five database queries of 100 ms each. A connection runs one query at a time, so without coroutines they run one after the other. With coroutines each has a connection of its own and they run at once. (HTTP calls are different: curl can make several at once without coroutines.)

| Runner | Workers | Users | p50 | p99 | Pages/s | DB connections |
|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 1 | 1 | 104 ms | 105 ms | 9.5 | 22 |
| Laravel + Nitromethane (coroutines) | 1 | 20 | 105 ms | 108 ms | 189.3 | 100 |
| Laravel + Octane (Swoole) | 32 | 1 | 516 ms | 517 ms | 1.9 | 32 |
| Laravel + Octane (Swoole) | 32 | 20 | 525 ms | 543 ms | 37.3 | 32 |
| Laravel + Octane (FrankenPHP) | 32 | 1 | 517 ms | 518 ms | 1.9 | 32 |
| Laravel + Octane (FrankenPHP) | 32 | 20 | 519 ms | 532 ms | 37.3 | 32 |

![](charts/laravel-report.svg)

#### Laravel: how many database connections coroutines need

The standard feed, 40 users, one coroutine worker that may open this many connections. A request that needs one while all are in use waits for it. So a coroutine worker does not need a connection for each request.

| Runner | Connections allowed | RPS | p50 | p99 | CPU used | Connections open |
|---|---:|---:|---:|---:|---:|---:|
| Laravel + Nitromethane (coroutines) | 4 | 300 | 132 ms | 142 ms | 79% | 4 |
| Laravel + Nitromethane (coroutines) | 8 | 368 | 109 ms | 114 ms | 96% | 8 |
| Laravel + Nitromethane (coroutines) | 16 | 379 | 105 ms | 110 ms | 100% | 16 |
| Laravel + Nitromethane (coroutines) | 50 | 376 | 106 ms | 111 ms | 100% | 22 |

![](charts/laravel-pool.svg)

Medians of three trials. A request that was given up counts with the time its user waited.
