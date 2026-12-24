# syntax=docker/dockerfile:1

# Laravel's queue:work on Redis, on the PHP and the Debian of symfony-messenger/. The application is laravel-php/, with
# the job and the command of this directory added.
ARG PHP_TAG="8.6-nts-bookworm"

FROM php:${PHP_TAG}
RUN apt-get update && apt-get install -y --no-install-recommends git unzip && rm -rf /var/lib/apt/lists/*
RUN docker-php-ext-install -j"$(nproc)" pdo_mysql pcntl && \
    if ! php -m | grep -qi '^zend opcache$'; then docker-php-ext-install opcache; fi
ARG REDIS_VERSION="6.4.0"
RUN set -eux; \
    git clone --depth 1 --branch "${REDIS_VERSION}" https://github.com/phpredis/phpredis.git /tmp/redis; \
    cd /tmp/redis && phpize && ./configure && make -j"$(nproc)" && make install; \
    docker-php-ext-enable redis; rm -rf /tmp/redis
COPY --from=composer:2 /usr/bin/composer /usr/bin/composer
RUN printf 'opcache.enable_cli=1\nopcache.validate_timestamps=0\ndate.timezone=UTC\nzend.assertions=-1\nmemory_limit=3G\n' \
        > /usr/local/etc/php/conf.d/benchmark.ini
WORKDIR /app
COPY laravel-php/ ./
COPY laravel-queue/app/ ./app/
COPY laravel-queue/start.sh /app/queue-start.sh
RUN sed -i "s#^return \[#return [\n    'slow_api' => env('SLOW_API_URL', 'http://slow-api:8080'),#" config/services.php \
    && mkdir -p storage/framework/cache storage/framework/sessions storage/framework/views storage/logs bootstrap/cache \
    && composer install --no-dev --prefer-dist --optimize-autoloader --no-interaction
CMD ["sh", "/app/queue-start.sh"]
