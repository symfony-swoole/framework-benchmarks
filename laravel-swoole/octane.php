<?php

$config = require dirname(__DIR__) . '/octane-base.php';
$config['listeners'][\Laravel\Octane\Events\RequestHandled::class][] = \App\Listeners\AddCompressionVary::class;
$config['swoole'] = [
    // The master's reactor threads hand requests to the workers: in base mode, where each worker accepts for itself,
    // one worker often took every connection of the load generator and the others stayed idle.
    'mode' => SWOOLE_PROCESS,
    'options' => [
        // every request goes to a worker that is idle, not to the one its connection was given to
        'dispatch_mode' => 3,
        'http_compression' => true,
        'http_compression_level' => 6,
        'compression_min_length' => 1,
    ],
];

return $config;
