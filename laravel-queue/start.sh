#!/bin/sh
# WORKERS jobs at once, in one of two ways:
#   processes   WORKERS times queue:work, as a supervisor would run them (Horizon starts the same processes, and two of
#               its own)
#   coroutines  one nitro:work --concurrency=WORKERS (Nitromethane; Dockerfile.coroutines)
set -eu
# Ordinary workers without OPcache, the one with coroutines with it, as symfony-messenger/bin/start.sh explains.
if [ "${MODE:-processes}" = coroutines ]; then opcache=1 jit=tracing; else opcache=0 jit=disable; fi
printf 'opcache.enable_cli=%s\nopcache.jit=%s\nopcache.jit_buffer_size=64M\n' "${QUEUE_OPCACHE:-$opcache}" "${QUEUE_JIT:-$jit}" \
    > /usr/local/etc/php/conf.d/zz-benchmark.ini
php artisan config:cache
case "${MODE:-processes}" in
    producer)
        exec sleep infinity ;;
    coroutines)
        exec php artisan nitro:work redis --concurrency="${WORKERS:-10}" --memory=2048 --sleep=0.1 --quiet ;;
    processes)
        for number in $(seq "${WORKERS:-10}"); do
            php artisan queue:work redis --sleep=0.1 --quiet &
        done
        wait ;;
esac
