#!/bin/sh
set -eu
php -d opcache.preload= bin/seed.php
printf 'opcache.jit=%s\nopcache.jit_buffer_size=%s\n' "${SWOOLE_JIT:-tracing}" "${SWOOLE_JIT_BUFFER_SIZE:-64M}" > /usr/local/etc/php/conf.d/benchmark-jit.ini
nginx
exec php-fpm --nodaemonize --allow-to-run-as-root
