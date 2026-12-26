<?php

namespace App\Jobs;

use App\Models\Order;
use Illuminate\Contracts\Queue\ShouldQueue;
use Illuminate\Foundation\Queue\Queueable;
use Illuminate\Support\Facades\DB;

/**
 * Ordinary work, the same as symfony-messenger/src/ProcessOrderHandler.php: read an order with its customer, its lines
 * and their products, price it in the model, save it in a transaction. Eloquent loads each relation with a query of its
 * own, so it reads with four queries where Doctrine joins and needs two.
 */
class ProcessOrder implements ShouldQueue
{
    use Queueable;

    public $tries = 1;

    public function __construct(
        public int $number,
        public float $sentAt,
    ) {
    }

    public function handle(): void
    {
        $startedAt = microtime(true);
        $order = Order::with(['customer', 'lines.product'])->findOrFail($this->number);
        $order->price();
        DB::transaction(fn () => $order->save());

        DB::insert(
            'INSERT INTO handled (message, kind, amount, sent_at, started_at, finished_at, pid) VALUES (?, ?, ?, ?, ?, ?, ?)',
            [$this->number, 'order', $order->lines->count(), $this->sentAt, $startedAt, microtime(true), getmypid()],
        );
    }
}
