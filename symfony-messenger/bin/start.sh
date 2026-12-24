#!/bin/sh
# WORKERS messages at once, in one of four ways:
#   coroutines  one consumer in a task worker of swoole-bundle, --concurrency=WORKERS
#   processes   WORKERS times messenger:consume, as a supervisor would run them
#   parallel    one messenger:consume --concurrency=WORKERS, which hands the messages to child processes (Symfony's own)
#   threads     the same command with the parallel extension: threads instead of child processes
set -eu
WORKERS="${WORKERS:-10}"
# The ordinary workers run with PHP's defaults for the command line, without OPcache and its JIT: with them, each process
# compiles and keeps its own copy, which took more memory and more CPU here. The coroutine consumer is one process, and so are the threads, which share one copy: they
# took less of both with it.
case "${MODE:-processes}" in
    coroutines|threads) opcache=1 jit=tracing ;;
    *) opcache=0 jit=disable ;;
esac
printf 'opcache.enable_cli=%s\nopcache.jit=%s\nopcache.jit_buffer_size=64M\n' "${QUEUE_OPCACHE:-$opcache}" "${QUEUE_JIT:-$jit}" \
    > /usr/local/etc/php/conf.d/zz-benchmark.ini
case "${MODE:-processes}" in
    coroutines)
        export CONCURRENCY="$WORKERS"
        rm -rf var/cache && mkdir -p var/log
        php bin/console cache:warmup
        exec php bin/console swoole:server:run ;;
    processes)
        for number in $(seq "$WORKERS"); do
            MESSENGER_CONSUMER="worker-$number" php bin/console messenger:consume queue --sleep=0.1 --quiet &
        done
        wait ;;
    parallel|threads)
        exec php bin/console messenger:consume queue --concurrency="$WORKERS" --sleep=0.1 --quiet ;;
    producer)
        exec sleep infinity ;;
esac
