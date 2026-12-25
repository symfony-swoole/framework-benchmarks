Latest complete run: [GitHub Actions #51782170340](https://github.com/symfony-swoole/framework-benchmarks/actions/runs/51782170340).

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

![](charts/concurrency.svg)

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

![](charts/waits.svg)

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

![](charts/drain.svg)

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

![](charts/arrivals.svg)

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

![](charts/cpu.svg)

Medians of 3 trials, with the lowest and highest in brackets where they differ. Every message writes a row when it is done, and a measurement counts only if each message sent has exactly one row and the queue is empty. The workers are booted, connected and warmed up first. Memory is the container's peak, processes are its PHP processes, and CPU is all the container used, divided by its messages. Ordinary workers run without OPcache, PHP's default on the command line: with it and its JIT they took more memory and more CPU per message here. The coroutine workers and the threads, one process each, run with both.
