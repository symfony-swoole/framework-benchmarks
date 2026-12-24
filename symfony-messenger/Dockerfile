# syntax=docker/dockerfile:1

# Symfony Messenger workers. Three images from the same application and the same PHP 8.6 on Debian:
#   processes   Symfony alone: messenger:consume as many times as there are workers, or with Symfony's --concurrency,
#               which hands the messages to child processes (amphp/parallel)
#   threads     the same --concurrency with the parallel extension, which amphp/parallel then uses: threads of one
#               process. It needs PHP's thread-safe build (ZTS); the others are NTS
#   coroutines  with OpenSwoole and swoole-bundle's develop branch, whose messenger:consume --concurrency handles the
#               messages of one consumer in coroutines
ARG PHP_TAG="8.6-nts-bookworm"
ARG PHP_ZTS_TAG="8.6-zts-bookworm"

FROM php:${PHP_TAG} AS base
RUN apt-get update && apt-get install -y --no-install-recommends git unzip libffi8 libcurl4 libbrotli1 \
        && rm -rf /var/lib/apt/lists/*
COPY --from=composer:2 /usr/bin/composer /usr/bin/composer
# assertions off, as in production
RUN printf 'opcache.enable_cli=1\nopcache.validate_timestamps=0\ndate.timezone=UTC\nzend.assertions=-1\nmemory_limit=3G\n' \
        > /usr/local/etc/php/conf.d/benchmark.ini
WORKDIR /app

FROM php:${PHP_TAG} AS extensions
RUN apt-get update && apt-get install -y --no-install-recommends git libssl-dev libcurl4-openssl-dev libffi-dev \
        zlib1g-dev libbrotli-dev && rm -rf /var/lib/apt/lists/*
RUN docker-php-ext-install -j"$(nproc)" pdo_mysql pcntl && \
    if ! php -m | grep -qi '^zend opcache$'; then docker-php-ext-install opcache; fi
ARG REDIS_VERSION="6.4.0"
RUN set -eux; \
    git clone --depth 1 --branch "${REDIS_VERSION}" https://github.com/phpredis/phpredis.git /tmp/redis; \
    cd /tmp/redis && phpize && ./configure && make -j"$(nproc)" && make install; \
    docker-php-ext-enable redis; rm -rf /tmp/redis

FROM extensions AS coroutine-extensions
RUN docker-php-ext-install -j"$(nproc)" ffi
ARG SWOOLE_VERSION="v26.11.1"
RUN set -eux; \
    git clone --depth 1 --branch "${SWOOLE_VERSION}" https://github.com/openswoole/ext-openswoole.git /tmp/swoole; \
    cd /tmp/swoole && phpize && ./configure --enable-openssl --enable-hook-curl && make -j"$(nproc)" && make install; \
    docker-php-ext-enable openswoole; rm -rf /tmp/swoole

FROM base AS processes
COPY --from=extensions /usr/local/lib/php/extensions/ /usr/local/lib/php/extensions/
COPY --from=extensions /usr/local/etc/php/conf.d/ /usr/local/etc/php/conf.d/
COPY . .
RUN composer install --no-dev --prefer-dist --no-interaction --optimize-autoloader && php bin/console cache:warmup
CMD ["sh", "bin/start.sh"]

FROM php:${PHP_ZTS_TAG} AS thread-extensions
RUN apt-get update && apt-get install -y --no-install-recommends git && rm -rf /var/lib/apt/lists/*
RUN docker-php-ext-install -j"$(nproc)" pdo_mysql pcntl && \
    if ! php -m | grep -qi '^zend opcache$'; then docker-php-ext-install opcache; fi
ARG REDIS_VERSION="6.4.0"
RUN set -eux; \
    git clone --depth 1 --branch "${REDIS_VERSION}" https://github.com/phpredis/phpredis.git /tmp/redis; \
    cd /tmp/redis && phpize && ./configure && make -j"$(nproc)" && make install; \
    docker-php-ext-enable redis; rm -rf /tmp/redis
ARG PARALLEL_VERSION="v1.2.16"
RUN set -eux; \
    git clone --depth 1 --branch "${PARALLEL_VERSION}" https://github.com/krakjoe/parallel.git /tmp/parallel; \
    cd /tmp/parallel && phpize && ./configure --enable-parallel && make -j"$(nproc)" && make install; \
    docker-php-ext-enable parallel; rm -rf /tmp/parallel

FROM php:${PHP_ZTS_TAG} AS threads
RUN apt-get update && apt-get install -y --no-install-recommends git unzip && rm -rf /var/lib/apt/lists/*
COPY --from=composer:2 /usr/bin/composer /usr/bin/composer
RUN printf 'opcache.enable_cli=1\nopcache.validate_timestamps=0\ndate.timezone=UTC\nzend.assertions=-1\nmemory_limit=3G\n' \
        > /usr/local/etc/php/conf.d/benchmark.ini
WORKDIR /app
COPY --from=thread-extensions /usr/local/lib/php/extensions/ /usr/local/lib/php/extensions/
COPY --from=thread-extensions /usr/local/etc/php/conf.d/ /usr/local/etc/php/conf.d/
COPY . .
RUN composer install --no-dev --prefer-dist --no-interaction --optimize-autoloader && php bin/console cache:warmup
CMD ["sh", "bin/start.sh"]

FROM base AS coroutines
COPY --from=coroutine-extensions /usr/local/lib/php/extensions/ /usr/local/lib/php/extensions/
COPY --from=coroutine-extensions /usr/local/etc/php/conf.d/ /usr/local/etc/php/conf.d/
# z-engine, which swoole-bundle's coroutines need, uses FFI. The tracing JIT needs more side exits than its default
# counters hold once coroutines switch (symfony-swoole-bundle/Dockerfile says why).
RUN printf 'ffi.enable=1\nopcache.jit_max_exit_counters=65536\nopcache.jit_max_root_traces=4096\n' > /usr/local/etc/php/conf.d/coroutines.ini
# swoole-bundle refuses to boot without it
ENV APP_RUNTIME_MODE="web=1&worker=1"
COPY . .
# --concurrency in coroutines is not in a release yet, so the bundle is its develop branch at this commit.
ARG SWOOLE_BUNDLE_VERSION="dev-develop#eefc85b8551823980f7c55646edd9ccfb6e69e95"
RUN composer require --no-interaction --no-scripts --update-no-dev --with-all-dependencies \
        "swoole-bundle/swoole-bundle:${SWOOLE_BUNDLE_VERSION}" 'swoole-bundle/resetter-bundle:^2.3' \
        'lisachenko/z-engine:8.6.x-dev' 'openswoole/core:^26.11' \
    && composer install --no-dev --prefer-dist --no-interaction --optimize-autoloader
CMD ["sh", "bin/start.sh"]
