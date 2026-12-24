<?php

use Symfony\Component\DependencyInjection\Loader\Configurator\ContainerConfigurator;

// One consumer in one task worker, which handles CONCURRENCY messages at once, each in a coroutine. The numbers are
// part of the compiled container, so bin/start.sh compiles it when it starts.
return static function (ContainerConfigurator $container): void {
    if (!class_exists('SwooleBundle\SwooleBundle\Bridge\Symfony\Bundle\SwooleBundle')) {
        return;
    }
    $concurrency = (int) (getenv('CONCURRENCY') ?: 50);
    // How many messages the consumer takes from Redis in one go: 1 is swoole-bundle's default.
    $fetchSize = (int) (getenv('FETCH_SIZE') ?: 1);
    $connections = (int) getenv('CONNECTIONS');
    $container->extension('swoole', [
        'http_server' => [
            'host' => '127.0.0.1',
            'port' => 8080,
            'static' => 'off',
            // The server has to have an HTTP worker. Nothing is sent to it here.
            'settings' => ['worker_count' => 1, 'reactor_count' => 1, 'log_level' => 'warning'],
        ],
        'task_worker' => [
            'commands' => [sprintf('messenger:consume queue --concurrency=%d --fetch-size=%d --sleep=0.1', $concurrency, $fetchSize)],
        ],
        'platform' => ['coroutines' => [
            'enabled' => true,
            'max_coroutines' => 10000,
            // No max_service_instances: the documentation asks for the concurrency plus one, and with that one message
            // fewer than the concurrency was handled at once.
            // Fewer database connections than messages, when a run asks for it: a message that needs one waits for it.
            ...($connections > 0 ? ['doctrine_processor_config' => ['limits' => ['default' => $connections]]] : []),
        ]],
    ]);
    $container->extension('swoole_bundle_resetter', ['ping_interval' => 20]);
};
