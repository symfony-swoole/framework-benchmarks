#!/bin/sh
# queue:work WORKERS times, as a supervisor would run them (Horizon starts the same processes, and two of its own).
set -eu
# Without OPcache, as symfony-messenger/bin/start.sh explains.
printf 'opcache.enable_cli=%s\nopcache.jit=%s\nopcache.jit_buffer_size=64M\n' "${QUEUE_OPCACHE:-0}" "${QUEUE_JIT:-disable}" \
    > /usr/local/etc/php/conf.d/zz-benchmark.ini
php artisan config:cache
if [ "${MODE:-processes}" = producer ]; then
    exec sleep infinity
fi
for number in $(seq "${WORKERS:-10}"); do
    php artisan queue:work redis --sleep=0.1 --quiet &
done
wait
