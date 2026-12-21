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
    $container->extension('swoole', [
        'http_server' => $coroutines
            ? ['running_mode' => 'reactor']
            : ['running_mode' => 'process', 'settings' => ['dispatch_mode' => 'preemptive']],
        'platform' => ['coroutines' => ['enabled' => $coroutines]],
    ]);
};
