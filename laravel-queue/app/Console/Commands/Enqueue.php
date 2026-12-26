<?php

namespace App\Console\Commands;

use App\Jobs\ProcessOrder;
use App\Jobs\Work;
use Illuminate\Console\Command;

/** Sends numbered jobs, as symfony-messenger/src/EnqueueCommand.php does. */
class Enqueue extends Command
{
    protected $signature = 'benchmark:enqueue {count} {kind} {amount} {--rate=0} {--slow-every=0} {--slow-amount=0}';

    public function handle(): int
    {
        [$count, $rate, $slowEvery] = [(int) $this->argument('count'), (int) $this->option('rate'), (int) $this->option('slow-every')];
        $start = microtime(true);
        for ($number = 1; $number <= $count; ++$number) {
            if ($rate > 0) {
                $early = $start + ($number - 1) / $rate - microtime(true);
                if ($early > 0) {
                    usleep((int) ($early * 1e6));
                }
            }
            $slow = $slowEvery > 0 && $number % $slowEvery === 0;
            $amount = (int) ($slow ? $this->option('slow-amount') : $this->argument('amount'));
            dispatch($this->argument('kind') === 'order'
                ? new ProcessOrder($number, microtime(true))
                : new Work($number, $this->argument('kind'), $amount, microtime(true)));
        }

        return 0;
    }
}
