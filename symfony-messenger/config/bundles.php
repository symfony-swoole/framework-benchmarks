<?php

$bundles = [
    Symfony\Bundle\FrameworkBundle\FrameworkBundle::class => ['all' => true],
    Doctrine\Bundle\DoctrineBundle\DoctrineBundle::class => ['all' => true],
];
// Only in the coroutine image: the ordinary workers do not pay for a bundle they do not use.
foreach ([
    'SwooleBundle\SwooleBundle\Bridge\Symfony\Bundle\SwooleBundle',
    'SwooleBundle\ResetterBundle\SwooleBundleResetterBundle',
] as $bundle) {
    if (class_exists($bundle)) {
        $bundles[$bundle] = ['all' => true];
    }
}

return $bundles;
