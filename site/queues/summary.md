Latest complete run: [GitHub Actions #51689155121](https://github.com/symfony-swoole/framework-benchmarks/actions/runs/51689155121).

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

- **100 messages at once, each waiting 200 ms:** one coroutine consumer handles 490 messages a second in 101 MiB. 100 Symfony workers handle 489 in 2,025 MiB, and 100 Laravel workers 372 in 3,622 MiB. What coroutines save is processes and memory: at the same number of messages at once, the speed is about the same.
- **The same in Laravel:** one coroutine worker handles 482 jobs a second in 90 MiB.
- **Symfony's own `--concurrency=100`:** 463 a second in 194 MiB with threads, 437 in 1,638 MiB with child processes. Threads save most of the memory as well, but need thread-safe PHP and the parallel extension.
- **How far one CPU goes:** one coroutine consumer with 500 messages at once handles 1,438 a second in 164 MiB. 200 Symfony workers handle 962 in 4,050 MiB; more were not tried. In Laravel, one coroutine worker gets to 826 with 200 at once.
- **A backlog of 3,000 messages:** gone in 6 seconds with one coroutine consumer (100 MiB), in 61 with 10 ordinary workers (204 MiB).
- **One message in ten takes 3 seconds:** half of the others are done within 21 ms with coroutines, 4.2 s with 10 ordinary workers and 21 ms with 50, which take 1,014 MiB where the coroutine consumer takes 87.
- **Messages that only compute:** 259 a second with coroutines, 252 with one ordinary worker. Coroutines do not help there.

### The measurements

#### Waiting for another service

Every message calls a service that takes 200 ms, then writes a row. The most anyone could handle is five messages a second for each one handled at once: 500 a second at 100. The queue is full before the workers may start, so what is measured is how fast they empty it.

| Workers | At once | Messages/s | CPU per message | Peak RAM (MiB) | Processes | DB connections | Redis connections |
|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 10 | 49.3 (49.3–49.4) | 0.77 ms | 80 | 4 | 10 | 1 |
| Symfony, coroutines (swoole-bundle) | 50 | 246 | 0.59 ms | 90 | 4 | 23 | 1 |
| Symfony, coroutines (swoole-bundle) | 100 | 490 (489–491) | 0.58 ms | 101 | 4 | 37 | 1 |
| Symfony, coroutines (swoole-bundle) | 200 | 971 (968–973) | 0.60 ms | 125 | 4 | 33 | 1 |
| Symfony, coroutines (swoole-bundle) | 500 | 1,438 (1,399–1,445) | 0.60 ms | 164 | 4 | 34 | 1 |
| Symfony, coroutines (swoole-bundle) | 1,000 | 1,426 (1,357–1,437) | 0.61 ms | 170 | 4 | 42 | 1 |
| Symfony, messenger:consume processes | 1 | 4.9 | 1.13 ms | 22 | 1 | 1 | 1 |
| Symfony, messenger:consume processes | 10 | 49.3 | 0.91 ms | 204 | 10 | 10 | 10 |
| Symfony, messenger:consume processes | 50 | 245 (245–246) | 0.89 ms | 1,014 | 50 | 50 | 50 |
| Symfony, messenger:consume processes | 100 | 489 (488–489) | 0.89 ms | 2,025 | 100 | 100 | 100 |
| Symfony, messenger:consume processes | 200 | 962 (958–963) | 0.90 ms | 4,050 | 200 | 200 | 200 |
| Symfony, --concurrency with child processes | 10 | 48.9 (48.9–49.0) | 1.39 ms | 198 | 11 | 10 | 1 |
| Symfony, --concurrency with child processes | 50 | 230 (227–232) | 1.33 ms | 835 | 51 | 50 | 1 |
| Symfony, --concurrency with child processes | 100 | 437 (432–437) | 1.32 ms | 1,638 | 101 | 100 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 10 | 49.0 (49.0–49.2) | 1.11 ms | 76 | 1 | 10 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 50 | 240 (238–242) | 0.94 ms | 131 | 1 | 50 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 100 | 463 (443–475) | 0.86 ms | 194 | 1 | 100 | 1 |
| Laravel, coroutines (Nitromethane) | 10 | 48.5 (48.5–48.6) | 1.50 ms | 72 | 1 | 5 | 6 |
| Laravel, coroutines (Nitromethane) | 50 | 242 | 1.23 ms | 80 | 1 | 8 | 7 |
| Laravel, coroutines (Nitromethane) | 100 | 482 (482–483) | 1.21 ms | 90 | 1 | 15 | 10 |
| Laravel, coroutines (Nitromethane) | 200 | 826 (811–840) | 1.17 ms | 113 | 1 | 14 | 9 |
| Laravel, coroutines (Nitromethane) | 500 | 666 (662–689) | 1.47 ms | 117 | 1 | 17 | 9 |
| Laravel, coroutines (Nitromethane) | 1,000 | 644 (640–662) | 1.52 ms | 116 | 1 | 10 | 8 |
| Laravel, queue:work processes | 1 | 4.9 | 2.05 ms | 39 | 1 | 1 | 1 |
| Laravel, queue:work processes | 10 | 48.1 (48.1–48.4) | 1.85 ms | 364 | 10 | 10 | 10 |
| Laravel, queue:work processes | 50 | 227 | 1.90 ms | 1,812 | 50 | 50 | 50 |
| Laravel, queue:work processes | 100 | 372 (370–376) | 2.06 ms | 3,622 | 100 | 100 | 100 |

![](charts/concurrency.svg)

#### Waiting for the database, and waiting several times

The same 200 ms in another shape: as one slow query, and as a call of 100 ms, a query of 50 ms and a call of 50 ms, one after the other. A message in a slow query needs a database connection of its own, with coroutines as with processes.

| Workers | At once | Each message waits for | Messages/s | CPU per message | Peak RAM (MiB) | Processes | DB connections | Redis connections |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 100 | one query of 200 ms | 493 (493–494) | 0.31 ms | 91 | 4 | 100 | 1 |
| Symfony, messenger:consume processes | 10 | one query of 200 ms | 49.5 (49.4–49.6) | 0.57 ms | 197 | 10 | 10 | 10 |
| Symfony, messenger:consume processes | 100 | one query of 200 ms | 493 (492–494) | 0.53 ms | 1,959 | 100 | 100 | 100 |
| Symfony, --concurrency with child processes | 100 | one query of 200 ms | 451 (443–454) | 0.95 ms | 1,604 | 101 | 100 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 100 | one query of 200 ms | 460 (447–465) | 0.61 ms | 181 | 1 | 100 | 1 |
| Laravel, coroutines (Nitromethane) | 100 | one query of 200 ms | 491 (491–492) | 0.48 ms | 74 | 1 | 100 | 8 |
| Laravel, queue:work processes | 10 | one query of 200 ms | 48.8 (48.7–49.2) | 0.96 ms | 329 | 10 | 10 | 10 |
| Laravel, queue:work processes | 100 | one query of 200 ms | 475 (474–476) | 0.94 ms | 3,271 | 100 | 100 | 100 |
| Symfony, coroutines (swoole-bundle) | 100 | a call, a query and a call | 488 (486–488) | 0.75 ms | 102 | 4 | 100 | 1 |
| Symfony, messenger:consume processes | 10 | a call, a query and a call | 48.9 (48.7–49.2) | 1.21 ms | 204 | 10 | 10 | 10 |
| Symfony, messenger:consume processes | 100 | a call, a query and a call | 483 (482–487) | 1.30 ms | 2,028 | 100 | 100 | 100 |
| Symfony, --concurrency with child processes | 100 | a call, a query and a call | 414 (362–449) | 1.72 ms | 1,638 | 101 | 100 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 100 | a call, a query and a call | 456 (447–456) | 1.04 ms | 194 | 1 | 100 | 1 |
| Laravel, coroutines (Nitromethane) | 100 | a call, a query and a call | 463 (463–467) | 1.80 ms | 95 | 1 | 100 | 12 |
| Laravel, queue:work processes | 10 | a call, a query and a call | 47.5 (46.8–47.7) | 2.69 ms | 365 | 10 | 10 | 10 |
| Laravel, queue:work processes | 100 | a call, a query and a call | 294 (272–331) | 3.27 ms | 3,625 | 100 | 100 | 100 |

![](charts/waits.svg)

#### A backlog of 3,000 messages

How long until the last of 3,000 messages is done. Each waits 200 ms for a service.

| Workers | At once | Queue empty after | Peak RAM (MiB) | Processes |
|---|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 100 | 6.2 s | 100 | 4 |
| Symfony, messenger:consume processes | 10 | 60.9 (60.7–60.9) s | 204 | 10 |
| Symfony, messenger:consume processes | 100 | 6.2 s | 2,025 | 100 |
| Symfony, --concurrency with child processes | 100 | 7.1 (6.9–7.2) s | 1,636 | 101 |
| Symfony, --concurrency with threads (ext-parallel) | 100 | 6.6 (6.6–7.0) s | 194 | 1 |
| Laravel, coroutines (Nitromethane) | 100 | 6.3 s | 88 | 1 |
| Laravel, queue:work processes | 10 | 62.3 (61.8–62.4) s | 365 | 10 |
| Laravel, queue:work processes | 100 | 8.6 (8.3–8.7) s | 3,621 | 100 |

![](charts/drain.svg)

#### How long a message takes

40 messages a second for 30 seconds, and the time from sending one to its being done. First every message waits 200 ms, which keeps eight workers busy. Then most wait 20 ms and one in ten waits 3 seconds, which keeps thirteen busy: ten workers fall behind, and the quick messages queue behind the slow ones. The numbers of the second case are the quick messages'. Fifty ordinary workers keep up as well, with a lower p99 than coroutines, for the memory of fifty. Nitromethane's worker looks at an empty queue every 100 ms (`--sleep=0.1`), as each ordinary worker does, but there is only one of it, and that wait is in its numbers.

| Workers | At once | Messages | p50 | p99 | Peak RAM (MiB) |
|---|---:|---|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 50 | all 200 ms | 201 ms | 204 ms | 87 |
| Symfony, messenger:consume processes | 10 | all 200 ms | 213 ms | 256 ms | 204 |
| Symfony, messenger:consume processes | 50 | all 200 ms | 202 ms | 224 ms | 1,014 |
| Symfony, --concurrency with child processes | 50 | all 200 ms | 202 ms | 208 ms | 843 |
| Symfony, --concurrency with threads (ext-parallel) | 50 | all 200 ms | 202 ms | 206 ms | 136 |
| Laravel, coroutines (Nitromethane) | 50 | all 200 ms | 254 ms | 304 ms | 77 |
| Laravel, queue:work processes | 10 | all 200 ms | 230 ms | 286 ms | 365 |
| Laravel, queue:work processes | 50 | all 200 ms | 211 ms | 248 ms | 1,811 |
| Symfony, coroutines (swoole-bundle) | 50 | 20 ms, beside one in ten of 3 s | 21 ms | 74 ms | 87 |
| Symfony, messenger:consume processes | 10 | 20 ms, beside one in ten of 3 s | 4.2 s | 7.7 s | 204 |
| Symfony, messenger:consume processes | 50 | 20 ms, beside one in ten of 3 s | 21 ms | 49 ms | 1,014 |
| Symfony, --concurrency with child processes | 50 | 20 ms, beside one in ten of 3 s | 21 ms | 76 ms | 826 |
| Symfony, --concurrency with threads (ext-parallel) | 50 | 20 ms, beside one in ten of 3 s | 21 ms | 74 ms | 125 |
| Laravel, coroutines (Nitromethane) | 50 | 20 ms, beside one in ten of 3 s | 73 ms | 123 ms | 77 |
| Laravel, queue:work processes | 10 | 20 ms, beside one in ten of 3 s | 4.2 s | 7.8 s | 365 |
| Laravel, queue:work processes | 50 | 20 ms, beside one in ten of 3 s | 24 ms | 63 ms | 1,811 |

![](charts/arrivals.svg)

#### How many database connections 200 coroutines need

200 messages at once, which wait 200 ms for a service and then write a row. The consumer may open this many database connections, and a message that needs one while all are in use waits for it. So messages that wait for something other than the database do not need a connection each; those in a slow query do. Symfony's consumer opened one more than allowed.

| Workers | Connections allowed | Open | Messages/s | Peak RAM (MiB) |
|---|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 5 | 6 | 971 (965–973) | 125 |
| Symfony, coroutines (swoole-bundle) | 20 | 21 | 970 (968–973) | 125 |
| Symfony, coroutines (swoole-bundle) | 200 | 16 | 972 (970–974) | 125 |
| Laravel, coroutines (Nitromethane) | 5 | 5 | 831 (828–846) | 112 |
| Laravel, coroutines (Nitromethane) | 20 | 19 | 832 (826–855) | 113 |
| Laravel, coroutines (Nitromethane) | 200 | 13 | 831 (827–853) | 113 |

#### The control: messages that compute

Every message computes 20,000 hashes and waits for nothing but the row it writes. One CPU has the same work to do in every setup, and more messages at once do not make it faster.

| Workers | At once | Messages/s | CPU per message | Peak RAM (MiB) | Processes | DB connections | Redis connections |
|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 50 | 259 (257–263) | 3.73 ms | 76 | 4 | 4 | 1 |
| Symfony, messenger:consume processes | 1 | 252 (251–253) | 3.71 ms | 21 | 1 | 1 | 1 |
| Symfony, messenger:consume processes | 10 | 255 (250–264) | 3.92 ms | 197 | 10 | 10 | 10 |
| Symfony, --concurrency with child processes | 10 | 235 (227–242) | 4.28 ms | 191 | 11 | 10 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 10 | 236 (234–241) | 4.25 ms | 70 | 1 | 10 | 1 |
| Laravel, coroutines (Nitromethane) | 50 | 254 (251–257) | 3.88 ms | 63 | 1 | 5 | 4 |
| Laravel, queue:work processes | 1 | 236 (233–237) | 3.89 ms | 35 | 1 | 1 | 1 |
| Laravel, queue:work processes | 10 | 245 (237–251) | 4.10 ms | 329 | 10 | 10 | 10 |

![](charts/cpu.svg)

Medians of 3 trials, with the lowest and highest in brackets where they differ. Every message writes a row when it is done, and a measurement counts only if each message sent has exactly one row and the queue is empty. The workers are booted, connected and warmed up first. Memory is the container's peak, processes are its PHP processes, and CPU is all the container used, divided by its messages. Ordinary workers run without OPcache, PHP's default on the command line: with it and its JIT they took more memory and more CPU per message here. The coroutine workers and the threads, one process each, run with both.
