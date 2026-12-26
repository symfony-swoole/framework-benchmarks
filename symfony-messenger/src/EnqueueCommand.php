<?php

namespace App;

use Symfony\Component\Console\Attribute\Argument;
use Symfony\Component\Console\Attribute\AsCommand;
use Symfony\Component\Console\Attribute\Option;
use Symfony\Component\Messenger\MessageBusInterface;

/** Sends numbered messages: as fast as it can, or at a steady rate with some of them slower than the rest. */
#[AsCommand('benchmark:enqueue')]
final class EnqueueCommand
{
    public function __construct(private readonly MessageBusInterface $bus)
    {
    }

    public function __invoke(
        #[Argument] int $count,
        #[Argument] string $kind,
        #[Argument] int $amount,
        #[Option('Messages a second, 0 for as fast as possible')] int $rate = 0,
        #[Option('Every so many messages take --slow-amount, 0 for none')] int $slowEvery = 0,
        #[Option] int $slowAmount = 0,
    ): int {
        $start = microtime(true);
        for ($number = 1; $number <= $count; ++$number) {
            if ($rate > 0) {
                $early = $start + ($number - 1) / $rate - microtime(true);
                if ($early > 0) {
                    usleep((int) ($early * 1e6));
                }
            }
            $slow = $slowEvery > 0 && $number % $slowEvery === 0;
            $this->bus->dispatch('order' === $kind
                ? new ProcessOrder($number, microtime(true))
                : new Work($number, $kind, $slow ? $slowAmount : $amount, microtime(true)));
        }

        return 0;
    }
}
