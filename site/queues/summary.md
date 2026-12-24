Latest complete run: measured locally on 24 and 25 December 2026, three trials, not on GitHub's machines like the other sets; the trials of Symfony's coroutine consumer, and then those of the threads and of Nitromethane, ran after the others.

A queue worker handles one message at a time. When the message waits, for a payment provider, a mail server or a slow query, so does the worker, and the answer is to run more of them. With coroutines one worker process handles many messages at once. These benchmarks measure what that changes: the same messages from the same Redis, in one CPU.

Measured on one core of an Apple M3 Max (ARM), in OrbStack's Linux virtual machine on macOS.

Six ways to handle N messages at once:

- **Symfony, coroutines (swoole-bundle):** one `messenger:consume --concurrency=N` in a task worker of swoole-bundle, on OpenSwoole. Its container has four processes: the consumer, and the master, manager and HTTP worker of the server it runs in.
- **Symfony, messenger:consume processes:** N ordinary workers, as a supervisor runs them.
- **Symfony, --concurrency with child processes:** the same option as Symfony ships it: one consumer that hands its messages to N child processes (amphp/parallel).
- **Symfony, --concurrency with threads (ext-parallel):** the same again, on thread-safe PHP with the parallel extension: amphp/parallel then starts N threads in one process.
- **Laravel, coroutines (Nitromethane):** one `nitro:work --concurrency=N` of laravel-nitromethane, on OpenSwoole: one process.
- **Laravel, queue:work processes:** N ordinary workers. Horizon starts the same ones, and two processes of its own.

The experiments are chosen for what coroutines are for: messages that wait. A message that computes gains nothing, and the last experiment shows that.

### In short

- **100 messages at once, each waiting 200 ms:** one coroutine consumer handles 478 messages a second in 94 MiB. 100 Symfony workers handle 475 in 2,012 MiB, and 100 Laravel workers 405 in 3,619 MiB. What coroutines save is processes and memory: at the same number of messages at once, the speed is about the same.
- **The same in Laravel:** one coroutine worker handles 461 jobs a second in 99 MiB.
- **Symfony's own `--concurrency=100`:** 434 a second in 226 MiB with threads, 415 in 1,607 MiB with child processes. Threads save most of the memory as well, but need thread-safe PHP and the parallel extension.
- **How far one CPU goes:** one coroutine consumer with 500 messages at once handles 1,816 a second in 191 MiB. 200 Symfony workers handle 949 in 4,024 MiB; more were not tried. In Laravel, one coroutine worker gets to 1,166 with 500 at once.
- **A backlog of 3,000 messages:** gone in 6 seconds with one coroutine consumer (114 MiB), in 63 with 10 ordinary workers (202 MiB).
- **One message in ten takes 3 seconds:** half of the others are done within 22 ms with coroutines, 4.5 s with 10 ordinary workers and 23 ms with 50, which take 1,027 MiB where the coroutine consumer takes 99.
- **Messages that only compute:** 51 a second with coroutines, 55 with one ordinary worker. Coroutines do not help there.

### The measurements

#### Waiting for another service

Every message calls a service that takes 200 ms, then writes a row. The most anyone could handle is five messages a second for each one handled at once: 500 a second at 100. The queue is full before the workers may start, so what is measured is how fast they empty it.

| Workers | At once | Messages/s | CPU per message | Peak RAM (MiB) | Processes | DB connections | Redis connections |
|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 10 | 48.4 (48.4–48.6) | 0.63 ms | 68 | 4 | 10 | 1 |
| Symfony, coroutines (swoole-bundle) | 50 | 240 (239–241) | 0.42 ms | 118 | 4 | 50 | 1 |
| Symfony, coroutines (swoole-bundle) | 100 | 478 (477–480) | 0.39 ms | 94 | 4 | 100 | 1 |
| Symfony, coroutines (swoole-bundle) | 200 | 936 (935–949) | 0.39 ms | 125 | 4 | 89 | 1 |
| Symfony, coroutines (swoole-bundle) | 500 | 1,816 (1,788–1,859) | 0.44 ms | 191 | 4 | 88 | 1 |
| Symfony, coroutines (swoole-bundle) | 1,000 | 1,790 (1,754–1,808) | 0.45 ms | 232 | 4 | 98 | 1 |
| Symfony, messenger:consume processes | 1 | 4.9 (4.7–4.9) | 0.88 ms | 20 | 1 | 1 | 1 |
| Symfony, messenger:consume processes | 10 | 47.7 (47.3–48.0) | 0.71 ms | 201 | 10 | 10 | 10 |
| Symfony, messenger:consume processes | 50 | 238 (233–239) | 0.61 ms | 1,006 | 50 | 50 | 50 |
| Symfony, messenger:consume processes | 100 | 475 (461–478) | 0.55 ms | 2,012 | 100 | 100 | 100 |
| Symfony, messenger:consume processes | 200 | 949 (892–953) | 0.54 ms | 4,024 | 200 | 200 | 200 |
| Symfony, --concurrency with child processes | 10 | 48.2 (46.6–48.7) | 1.01 ms | 199 | 11 | 10 | 1 |
| Symfony, --concurrency with child processes | 50 | 232 (231–236) | 0.86 ms | 841 | 51 | 50 | 1 |
| Symfony, --concurrency with child processes | 100 | 415 (401–420) | 0.86 ms | 1,607 | 101 | 100 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 10 | 46.1 (45.9–46.7) | 0.92 ms | 110 | 1 | 10 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 50 | 229 (223–232) | 0.55 ms | 130 | 1 | 50 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 100 | 434 (430–445) | 0.48 ms | 226 | 1 | 100 | 1 |
| Laravel, coroutines (Nitromethane) | 10 | 45.9 (45.7–46.7) | 1.16 ms | 81 | 1 | 10 | 11 |
| Laravel, coroutines (Nitromethane) | 50 | 229 (220–230) | 0.72 ms | 81 | 1 | 50 | 50 |
| Laravel, coroutines (Nitromethane) | 100 | 461 (442–468) | 0.62 ms | 99 | 1 | 100 | 46 |
| Laravel, coroutines (Nitromethane) | 200 | 916 (906–938) | 0.59 ms | 113 | 1 | 167 | 71 |
| Laravel, coroutines (Nitromethane) | 500 | 1,166 (1,161–1,223) | 0.83 ms | 184 | 1 | 51 | 39 |
| Laravel, coroutines (Nitromethane) | 1,000 | 1,130 (1,045–1,164) | 0.85 ms | 151 | 1 | 50 | 33 |
| Laravel, queue:work processes | 1 | 4.8 (4.7–4.8) | 1.66 ms | 51 | 1 | 1 | 1 |
| Laravel, queue:work processes | 10 | 45.9 (45.2–47.0) | 1.42 ms | 362 | 10 | 10 | 10 |
| Laravel, queue:work processes | 50 | 224 (213–227) | 1.16 ms | 1,809 | 50 | 50 | 50 |
| Laravel, queue:work processes | 100 | 405 (404–425) | 1.14 ms | 3,619 | 100 | 100 | 100 |

![](charts/concurrency.svg)

#### Waiting for the database, and waiting several times

The same 200 ms in another shape: as one slow query, and as a call of 100 ms, a query of 50 ms and a call of 50 ms, one after the other. A message in a slow query needs a database connection of its own, with coroutines as with processes.

| Workers | At once | Each message waits for | Messages/s | CPU per message | Peak RAM (MiB) | Processes | DB connections | Redis connections |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 100 | one query of 200 ms | 482 (479–483) | 0.29 ms | 100 | 4 | 100 | 1 |
| Symfony, messenger:consume processes | 10 | one query of 200 ms | 48.6 (46.9–48.7) | 0.45 ms | 196 | 10 | 10 | 10 |
| Symfony, messenger:consume processes | 100 | one query of 200 ms | 481 (472–485) | 0.39 ms | 1,943 | 100 | 100 | 100 |
| Symfony, --concurrency with child processes | 100 | one query of 200 ms | 427 (421–437) | 0.65 ms | 1,575 | 101 | 100 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 100 | one query of 200 ms | 452 (433–463) | 0.42 ms | 186 | 1 | 100 | 1 |
| Laravel, coroutines (Nitromethane) | 100 | one query of 200 ms | 475 (471–480) | 0.38 ms | 95 | 1 | 100 | 32 |
| Laravel, queue:work processes | 10 | one query of 200 ms | 47.9 (47.0–48.1) | 0.76 ms | 340 | 10 | 10 | 10 |
| Laravel, queue:work processes | 100 | one query of 200 ms | 464 (444–470) | 0.64 ms | 3,273 | 100 | 100 | 100 |
| Symfony, coroutines (swoole-bundle) | 100 | a call, a query and a call | 470 (469–471) | 0.52 ms | 96 | 4 | 100 | 1 |
| Symfony, messenger:consume processes | 10 | a call, a query and a call | 46.0 (43.8–47.4) | 1.09 ms | 204 | 10 | 10 | 10 |
| Symfony, messenger:consume processes | 100 | a call, a query and a call | 462 (445–462) | 0.84 ms | 2,015 | 100 | 100 | 100 |
| Symfony, --concurrency with child processes | 100 | a call, a query and a call | 425 (419–434) | 1.16 ms | 1,608 | 101 | 100 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 100 | a call, a query and a call | 432 (425–432) | 0.61 ms | 219 | 1 | 100 | 1 |
| Laravel, coroutines (Nitromethane) | 100 | a call, a query and a call | 440 (432–441) | 0.90 ms | 127 | 1 | 100 | 59 |
| Laravel, queue:work processes | 10 | a call, a query and a call | 45.7 (42.9–46.2) | 2.10 ms | 376 | 10 | 10 | 10 |
| Laravel, queue:work processes | 100 | a call, a query and a call | 390 (389–416) | 1.75 ms | 3,624 | 100 | 100 | 100 |

![](charts/waits.svg)

#### A backlog of 3,000 messages

How long until the last of 3,000 messages is done. Each waits 200 ms for a service.

| Workers | At once | Queue empty after | Peak RAM (MiB) | Processes |
|---|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 100 | 6.3 (6.3–6.5) s | 114 | 4 |
| Symfony, messenger:consume processes | 10 | 63.4 (62.6–64.4) s | 202 | 10 |
| Symfony, messenger:consume processes | 100 | 6.6 (6.4–6.7) s | 2,033 | 100 |
| Symfony, --concurrency with child processes | 100 | 7.0 (6.9–7.5) s | 1,608 | 101 |
| Symfony, --concurrency with threads (ext-parallel) | 100 | 7.2 (7.0–7.2) s | 197 | 1 |
| Laravel, coroutines (Nitromethane) | 100 | 6.6 s | 111 | 1 |
| Laravel, queue:work processes | 10 | 65.6 (63.2–65.8) s | 376 | 10 |
| Laravel, queue:work processes | 100 | 7.5 (7.4–11.2) s | 3,645 | 100 |

![](charts/drain.svg)

#### How long a message takes

40 messages a second for 30 seconds, and the time from sending one to its being done. First every message waits 200 ms, which keeps eight workers busy. Then most wait 20 ms and one in ten waits 3 seconds, which keeps thirteen busy: ten workers fall behind, and the quick messages queue behind the slow ones. The numbers of the second case are the quick messages'. Fifty ordinary workers keep up as well, with a lower p99 than coroutines, for the memory of fifty. Nitromethane's worker looks at an empty queue every 100 ms (`--sleep=0.1`), as each ordinary worker does, but there is only one of it, and that wait is in its numbers.

| Workers | At once | Messages | p50 | p99 | Peak RAM (MiB) |
|---|---:|---|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 50 | all 200 ms | 202 ms | 248 ms | 79 |
| Symfony, messenger:consume processes | 10 | all 200 ms | 207 ms | 277 ms | 203 |
| Symfony, messenger:consume processes | 50 | all 200 ms | 204 ms | 236 ms | 1,022 |
| Symfony, --concurrency with child processes | 50 | all 200 ms | 204 ms | 262 ms | 830 |
| Symfony, --concurrency with threads (ext-parallel) | 50 | all 200 ms | 204 ms | 245 ms | 123 |
| Laravel, coroutines (Nitromethane) | 50 | all 200 ms | 252 ms | 319 ms | 101 |
| Laravel, queue:work processes | 10 | all 200 ms | 234 ms | 312 ms | 389 |
| Laravel, queue:work processes | 50 | all 200 ms | 212 ms | 260 ms | 1,835 |
| Symfony, coroutines (swoole-bundle) | 50 | 20 ms, beside one in ten of 3 s | 22 ms | 94 ms | 99 |
| Symfony, messenger:consume processes | 10 | 20 ms, beside one in ten of 3 s | 4.5 s | 8.4 s | 221 |
| Symfony, messenger:consume processes | 50 | 20 ms, beside one in ten of 3 s | 23 ms | 46 ms | 1,027 |
| Symfony, --concurrency with child processes | 50 | 20 ms, beside one in ten of 3 s | 24 ms | 100 ms | 833 |
| Symfony, --concurrency with threads (ext-parallel) | 50 | 20 ms, beside one in ten of 3 s | 24 ms | 95 ms | 171 |
| Laravel, coroutines (Nitromethane) | 50 | 20 ms, beside one in ten of 3 s | 73 ms | 142 ms | 115 |
| Laravel, queue:work processes | 10 | 20 ms, beside one in ten of 3 s | 4.4 s | 8.4 s | 389 |
| Laravel, queue:work processes | 50 | 20 ms, beside one in ten of 3 s | 29 ms | 69 ms | 1,830 |

![](charts/arrivals.svg)

#### How many database connections 200 coroutines need

200 messages at once, which wait 200 ms for a service and then write a row. The consumer may open this many database connections, and a message that needs one while all are in use waits for it. So messages that wait for something other than the database do not need a connection each; those in a slow query do. Symfony's consumer opened one more than allowed.

| Workers | Connections allowed | Open | Messages/s | Peak RAM (MiB) |
|---|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 5 | 6 | 946 (907–951) | 155 |
| Symfony, coroutines (swoole-bundle) | 20 | 21 | 939 (936–948) | 120 |
| Symfony, coroutines (swoole-bundle) | 200 | 80 | 944 (940–949) | 123 |
| Laravel, coroutines (Nitromethane) | 5 | 5 | 930 (920–937) | 132 |
| Laravel, coroutines (Nitromethane) | 20 | 20 | 932 (920–938) | 110 |
| Laravel, coroutines (Nitromethane) | 200 | 94 | 935 (890–936) | 145 |

#### The control: messages that compute

Every message computes 20,000 hashes and waits for nothing but the row it writes. One CPU has the same work to do in every setup, and more messages at once do not make it faster.

| Workers | At once | Messages/s | CPU per message | Peak RAM (MiB) | Processes | DB connections | Redis connections |
|---|---:|---:|---:|---:|---:|---:|---:|
| Symfony, coroutines (swoole-bundle) | 50 | 51.2 (47.9–51.3) | 19.36 ms | 66 | 4 | 4 | 1 |
| Symfony, messenger:consume processes | 1 | 54.6 (50.6–54.9) | 17.93 ms | 21 | 1 | 1 | 1 |
| Symfony, messenger:consume processes | 10 | 55.6 (51.6–55.9) | 17.96 ms | 195 | 10 | 10 | 10 |
| Symfony, --concurrency with child processes | 10 | 54.6 (51.4–55.2) | 18.27 ms | 193 | 11 | 10 | 1 |
| Symfony, --concurrency with threads (ext-parallel) | 10 | 53.4 (53.2–53.6) | 18.67 ms | 109 | 1 | 10 | 1 |
| Laravel, coroutines (Nitromethane) | 50 | 52.7 (49.9–54.3) | 18.86 ms | 61 | 1 | 4 | 4 |
| Laravel, queue:work processes | 1 | 53.5 (50.5–54.2) | 18.12 ms | 41 | 1 | 1 | 1 |
| Laravel, queue:work processes | 10 | 53.7 (51.0–54.9) | 18.22 ms | 327 | 10 | 10 | 10 |

![](charts/cpu.svg)

Medians of 3 trials, with the lowest and highest in brackets where they differ. Every message writes a row when it is done, and a measurement counts only if each message sent has exactly one row and the queue is empty. The workers are booted, connected and warmed up first. Memory is the container's peak, processes are its PHP processes, and CPU is all the container used, divided by its messages. Ordinary workers run without OPcache, PHP's default on the command line: with it and its JIT they took more memory and more CPU per message here. The coroutine workers and the threads, one process each, run with both.
