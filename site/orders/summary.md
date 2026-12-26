Latest complete run: [GitHub Actions #51935291196](https://github.com/symfony-swoole/framework-benchmarks/actions/runs/51935291196).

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

![](charts/throughput.svg)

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

![](charts/cost.svg)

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

![](charts/arrivals.svg)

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
