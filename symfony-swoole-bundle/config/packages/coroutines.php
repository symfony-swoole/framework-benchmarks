<?php

use Symfony\Component\DependencyInjection\Loader\Configurator\ContainerConfigurator;

// Coroutines are on unless the image was built with SWOOLE_COROUTINES=off (Dockerfile): the container is compiled
// while the image is built, so the switch is read here and not from the environment at run time.
//
// With coroutines each worker accepts its own connections (reactor mode) and serves all their requests at once.
// Without them a worker serves one request at a time, so the master process hands every request to a worker that
// is idle (process mode, preemptive dispatch): otherwise requests wait behind a busy worker while others are free.
return static function (ContainerConfigurator $container): void {
    $coroutines = getenv('SWOOLE_COROUTINES') !== 'off';
    $concurrency = (int) (getenv('SWOOLE_BUNDLE_CONCURRENCY') ?: 50);
    $container->extension('swoole', [
        'http_server' => $coroutines
            ? ['running_mode' => 'reactor']
            : ['running_mode' => 'process', 'settings' => ['dispatch_mode' => 'preemptive']],
        'platform' => ['coroutines' => [
            'enabled' => $coroutines,
            'max_concurrency' => $concurrency,
            'max_service_instances' => $concurrency,
            // Every instance a worker made stays for the next request: an idle limit below the concurrency makes the
            // worker build entity managers, connections and dispatchers again while under load.
            'max_idle_service_instances' => $concurrency,
            // Database connections a worker may open; a request that needs one while all are in use waits for it.
            'doctrine_processor_config' => ['global_limit' => (int) (getenv('SWOOLE_BUNDLE_CONNECTIONS') ?: 50)],
        ]],
    ]);
};
