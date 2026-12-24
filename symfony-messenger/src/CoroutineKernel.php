<?php

namespace App;

use SwooleBundle\SwooleBundle\Bridge\Symfony\Kernel\CoroutinesSupportingKernel;
use Symfony\Bundle\FrameworkBundle\Kernel\MicroKernelTrait;
use Symfony\Component\HttpKernel\CacheWarmer\WarmableInterface;
use Symfony\Component\HttpKernel\Kernel as BaseKernel;

/** The same application, with what swoole-bundle's coroutines need of a kernel. */
final class CoroutineKernel extends BaseKernel implements WarmableInterface
{
    use CoroutinesSupportingKernel;
    use MicroKernelTrait {
        CoroutinesSupportingKernel::initializeContainer insteadof MicroKernelTrait;
        CoroutinesSupportingKernel::getContainerBaseClass insteadof MicroKernelTrait;
    }
}
