Latest complete run: [GitHub Actions #51764544979](https://github.com/symfony-swoole/framework-benchmarks/actions/runs/51764544979).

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

- **100 messages at once, each waiting 200 ms:** one coroutine consumer handles 491 messages a second in 100 MiB. 100 Symfony workers handle 489 in 2,025 MiB, and 100 Laravel workers 366 in 3,622 MiB. What coroutines save is processes and memory: at the same number of messages at once, the speed is about the same.
- **The same in Laravel:** one coroutine worker handles 487 jobs a second in 88 MiB.
- **Symfony's own `--concurrency=100`:** 469 a second in 194 MiB with threads, 439 in 1,636 MiB with child processes. Threads save most of the memory as well, but need thread-safe PHP and the parallel extension.
- **How far one CPU goes:** one coroutine consumer with 1,000 messages at once handles 1,428 a second in 167 MiB. 200 Symfony workers handle 965 in 4,050 MiB; more were not tried. In Laravel, one coroutine worker gets to 1,054 with 500 at once.
- **A backlog of 3,000 messages:** gone in 6 seconds with one coroutine consumer (101 MiB), in 61 with 10 ordinary workers (204 MiB).
- **One message in ten takes 3 seconds:** half of the others are done within 21 ms with coroutines, 4.2 s with 10 ordinary workers and 21 ms with 50, which take 1,013 MiB where the coroutine consumer takes 87.
- **Messages that only compute:** 260 a second with coroutines, 253 with one ordinary worker. Coroutines do not help there.

### The measurements

#### Waiting for another service

Every message calls a service that takes 200 ms, then writes a row. The most anyone could handle is five messages a second for each one handled at once: 500 a second at 100. The queue is full before the workers may start, so what is measured is how fast they empty it.

| Workers | At once | Messages/s | CPU per message | Peak RAM (MiB) | Processes | DB connections | Redis connections |
|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 10 | 49.2 (49.2–49.3) | 0.78 ms | 80 | 4 | 10 | 1 |
| Symfony, coroutines (swoole-bundle) | 50 | 246 | 0.59 ms | 89 | 4 | 19 | 1 |
| Symfony, coroutines (swoole-bundle) | 100 | 491 (490–492) | 0.57 ms | 100 | 4 | 51 | 1 |
| Symfony, coroutines (swoole-bundle) | 200 | 970 (969–974) | 0.61 ms | 125 | 4 | 39 | 1 |
| Symfony, coroutines (swoole-bundle) | 500 | 1,409 (1,402–1,537) | 0.61 ms | 164 | 4 | 40 | 1 |
| Symfony, coroutines (swoole-bundle) | 1,000 | 1,428 (1,421–1,582) | 0.60 ms | 167 | 4 | 34 | 1 |
| Symfony, messenger:consume processes | 1 | 4.9 (4.9–5.0) | 1.06 ms | 22 | 1 | 1 | 1 |
| Symfony, messenger:consume processes | 10 | 49.3 (49.2–49.3) | 0.85 ms | 204 | 10 | 10 | 10 |
| Symfony, messenger:consume processes | 50 | 246 (245–246) | 0.83 ms | 1,013 | 50 | 50 | 50 |
| Symfony, messenger:consume processes | 100 | 489 | 0.88 ms | 2,025 | 100 | 100 | 100 |
| Symfony, messenger:consume processes | 200 | 965 (965–966) | 0.87 ms | 4,050 | 200 | 200 | 200 |
| Symfony, --concurrency with child processes | 10 | 49.0 | 1.38 ms | 198 | 11 | 10 | 1 |
| Symfony, --concurrency with child processes | 50 | 233 (229–235) | 1.28 ms | 837 | 51 | 50 | 1 |
| Symfony, --concurrency with child processes | 100 | 439 (413–448) | 1.27 ms | 1,636 | 101 | 100 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 10 | 49.0 (48.9–49.1) | 1.06 ms | 76 | 1 | 10 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 50 | 240 (238–242) | 0.93 ms | 132 | 1 | 50 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 100 | 469 (461–474) | 0.85 ms | 194 | 1 | 100 | 1 |
| Laravel, coroutines (Nitromethane) | 10 | 49.1 (49.0–49.3) | 1.24 ms | 71 | 1 | 4 | 5 |
| Laravel, coroutines (Nitromethane) | 50 | 244 (244–246) | 0.93 ms | 78 | 1 | 6 | 6 |
| Laravel, coroutines (Nitromethane) | 100 | 487 (487–489) | 0.91 ms | 88 | 1 | 25 | 12 |
| Laravel, coroutines (Nitromethane) | 200 | 946 (940–955) | 0.88 ms | 104 | 1 | 11 | 9 |
| Laravel, coroutines (Nitromethane) | 500 | 1,054 (1,030–1,072) | 0.87 ms | 113 | 1 | 16 | 11 |
| Laravel, coroutines (Nitromethane) | 1,000 | 1,046 (1,025–1,080) | 0.88 ms | 113 | 1 | 13 | 11 |
| Laravel, queue:work processes | 1 | 4.9 | 2.07 ms | 39 | 1 | 1 | 1 |
| Laravel, queue:work processes | 10 | 47.8 (47.5–48.3) | 1.95 ms | 364 | 10 | 10 | 10 |
| Laravel, queue:work processes | 50 | 229 (227–229) | 1.90 ms | 1,812 | 50 | 50 | 50 |
| Laravel, queue:work processes | 100 | 366 (356–367) | 2.07 ms | 3,622 | 100 | 100 | 100 |

![](charts/concurrency.svg)

#### Waiting for the database, and waiting several times

The same 200 ms in another shape: as one slow query, and as a call of 100 ms, a query of 50 ms and a call of 50 ms, one after the other. A message in a slow query needs a database connection of its own, with coroutines as with processes.

| Workers | At once | Each message waits for | Messages/s | CPU per message | Peak RAM (MiB) | Processes | DB connections | Redis connections |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 100 | one query of 200 ms | 493 (493–494) | 0.31 ms | 90 | 4 | 100 | 1 |
| Symfony, messenger:consume processes | 10 | one query of 200 ms | 49.4 (49.4–49.6) | 0.57 ms | 197 | 10 | 10 | 10 |
| Symfony, messenger:consume processes | 100 | one query of 200 ms | 492 (492–493) | 0.55 ms | 1,959 | 100 | 100 | 100 |
| Symfony, --concurrency with child processes | 100 | one query of 200 ms | 444 (441–454) | 0.94 ms | 1,605 | 101 | 100 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 100 | one query of 200 ms | 457 (446–460) | 0.60 ms | 181 | 1 | 100 | 1 |
| Laravel, coroutines (Nitromethane) | 100 | one query of 200 ms | 492 (491–492) | 0.48 ms | 74 | 1 | 100 | 8 |
| Laravel, queue:work processes | 10 | one query of 200 ms | 48.8 (48.6–48.9) | 0.93 ms | 329 | 10 | 10 | 10 |
| Laravel, queue:work processes | 100 | one query of 200 ms | 475 (474–475) | 0.91 ms | 3,271 | 100 | 100 | 100 |
| Symfony, coroutines (swoole-bundle) | 100 | a call, a query and a call | 487 | 0.72 ms | 102 | 4 | 100 | 1 |
| Symfony, messenger:consume processes | 10 | a call, a query and a call | 48.9 (48.7–48.9) | 1.22 ms | 204 | 10 | 10 | 10 |
| Symfony, messenger:consume processes | 100 | a call, a query and a call | 484 (483–486) | 1.27 ms | 2,028 | 100 | 100 | 100 |
| Symfony, --concurrency with child processes | 100 | a call, a query and a call | 431 (363–436) | 1.54 ms | 1,638 | 101 | 100 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 100 | a call, a query and a call | 460 (450–463) | 0.98 ms | 195 | 1 | 100 | 1 |
| Laravel, coroutines (Nitromethane) | 100 | a call, a query and a call | 484 (483–484) | 1.30 ms | 91 | 1 | 100 | 7 |
| Laravel, queue:work processes | 10 | a call, a query and a call | 47.6 (47.0–48.0) | 2.34 ms | 365 | 10 | 10 | 10 |
| Laravel, queue:work processes | 100 | a call, a query and a call | 293 (280–309) | 3.27 ms | 3,625 | 100 | 100 | 100 |

![](charts/waits.svg)

#### A backlog of 3,000 messages

How long until the last of 3,000 messages is done. Each waits 200 ms for a service.

| Workers | At once | Queue empty after | Peak RAM (MiB) | Processes |
|---|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 100 | 6.2 (6.1–6.2) s | 101 | 4 |
| Symfony, messenger:consume processes | 10 | 60.9 (60.7–60.9) s | 204 | 10 |
| Symfony, messenger:consume processes | 100 | 6.2 s | 2,025 | 100 |
| Symfony, --concurrency with child processes | 100 | 7.1 (6.9–7.5) s | 1,636 | 101 |
| Symfony, --concurrency with threads (ext-parallel) | 100 | 6.7 (6.6–6.8) s | 194 | 1 |
| Laravel, coroutines (Nitromethane) | 100 | 6.2 s | 86 | 1 |
| Laravel, queue:work processes | 10 | 62.1 (61.6–62.4) s | 365 | 10 |
| Laravel, queue:work processes | 100 | 8.5 (8.2–8.7) s | 3,621 | 100 |

![](charts/drain.svg)

#### How long a message takes

40 messages a second for 30 seconds, and the time from sending one to its being done. First every message waits 200 ms, which keeps eight workers busy. Then most wait 20 ms and one in ten waits 3 seconds, which keeps thirteen busy: ten workers fall behind, and the quick messages queue behind the slow ones. The numbers of the second case are the quick messages'. Fifty ordinary workers keep up as well, with a lower p99 than coroutines, for the memory of fifty. Nitromethane's worker looks at an empty queue every 100 ms (`--sleep=0.1`), as each ordinary worker does, but there is only one of it, and that wait is in its numbers.

| Workers | At once | Messages | p50 | p99 | Peak RAM (MiB) |
|---|---:|---|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 50 | all 200 ms | 201 ms | 204 ms | 88 |
| Symfony, messenger:consume processes | 10 | all 200 ms | 212 ms | 263 ms | 204 |
| Symfony, messenger:consume processes | 50 | all 200 ms | 202 ms | 225 ms | 1,013 |
| Symfony, --concurrency with child processes | 50 | all 200 ms | 202 ms | 209 ms | 839 |
| Symfony, --concurrency with threads (ext-parallel) | 50 | all 200 ms | 202 ms | 207 ms | 132 |
| Laravel, coroutines (Nitromethane) | 50 | all 200 ms | 252 ms | 302 ms | 77 |
| Laravel, queue:work processes | 10 | all 200 ms | 228 ms | 286 ms | 365 |
| Laravel, queue:work processes | 50 | all 200 ms | 209 ms | 250 ms | 1,811 |
| Symfony, coroutines (swoole-bundle) | 50 | 20 ms, beside one in ten of 3 s | 21 ms | 73 ms | 87 |
| Symfony, messenger:consume processes | 10 | 20 ms, beside one in ten of 3 s | 4.2 s | 7.7 s | 204 |
| Symfony, messenger:consume processes | 50 | 20 ms, beside one in ten of 3 s | 21 ms | 48 ms | 1,013 |
| Symfony, --concurrency with child processes | 50 | 20 ms, beside one in ten of 3 s | 21 ms | 82 ms | 826 |
| Symfony, --concurrency with threads (ext-parallel) | 50 | 20 ms, beside one in ten of 3 s | 21 ms | 74 ms | 125 |
| Laravel, coroutines (Nitromethane) | 50 | 20 ms, beside one in ten of 3 s | 72 ms | 122 ms | 77 |
| Laravel, queue:work processes | 10 | 20 ms, beside one in ten of 3 s | 4.2 s | 7.9 s | 365 |
| Laravel, queue:work processes | 50 | 20 ms, beside one in ten of 3 s | 24 ms | 55 ms | 1,811 |

![](charts/arrivals.svg)

#### How many database connections 200 coroutines need

200 messages at once, which wait 200 ms for a service and then write a row. The consumer may open this many database connections, and a message that needs one while all are in use waits for it. So messages that wait for something other than the database do not need a connection each; those in a slow query do. Symfony's consumer opened one more than allowed.

| Workers | Connections allowed | Open | Messages/s | Peak RAM (MiB) |
|---|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 5 | 6 | 971 (970–972) | 125 |
| Symfony, coroutines (swoole-bundle) | 20 | 21 | 968 (968–970) | 125 |
| Symfony, coroutines (swoole-bundle) | 200 | 30 | 970 (968–972) | 125 |
| Laravel, coroutines (Nitromethane) | 5 | 5 | 937 (933–945) | 102 |
| Laravel, coroutines (Nitromethane) | 20 | 20 | 938 (938–945) | 105 |
| Laravel, coroutines (Nitromethane) | 200 | 21 | 940 (937–952) | 104 |

#### The control: messages that compute

Every message computes 20,000 hashes and waits for nothing but the row it writes. One CPU has the same work to do in every setup, and more messages at once do not make it faster.

| Workers | At once | Messages/s | CPU per message | Peak RAM (MiB) | Processes | DB connections | Redis connections |
|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 50 | 260 (260–262) | 3.72 ms | 76 | 4 | 4 | 1 |
| Symfony, messenger:consume processes | 1 | 253 (252–253) | 3.70 ms | 21 | 1 | 1 | 1 |
| Symfony, messenger:consume processes | 10 | 262 (261–262) | 3.82 ms | 197 | 10 | 10 | 10 |
| Symfony, --concurrency with child processes | 10 | 241 (237–242) | 4.14 ms | 191 | 11 | 10 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 10 | 240 (237–241) | 4.19 ms | 70 | 1 | 10 | 1 |
| Laravel, coroutines (Nitromethane) | 50 | 254 | 3.87 ms | 63 | 1 | 4 | 5 |
| Laravel, queue:work processes | 1 | 236 | 3.90 ms | 35 | 1 | 1 | 1 |
| Laravel, queue:work processes | 10 | 243 (239–243) | 4.13 ms | 329 | 10 | 10 | 10 |

![](charts/cpu.svg)

Medians of 3 trials, with the lowest and highest in brackets where they differ. Every message writes a row when it is done, and a measurement counts only if each message sent has exactly one row and the queue is empty. The workers are booted, connected and warmed up first. Memory is the container's peak, processes are its PHP processes, and CPU is all the container used, divided by its messages. Ordinary workers run without OPcache, PHP's default on the command line: with it and its JIT they took more memory and more CPU per message here. The coroutine workers and the threads, one process each, run with both.
