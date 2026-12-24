<?php

namespace App\Jobs;

use Illuminate\Contracts\Queue\ShouldQueue;
use Illuminate\Foundation\Queue\Queueable;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Http;

/** One message and its work, the same as symfony-messenger/src/WorkHandler.php, which describes the kinds. */
class Work implements ShouldQueue
{
    use Queueable;

    public $tries = 1;

    public function __construct(
        public int $number,
        public string $kind,
        public int $amount,
        public float $sentAt,
    ) {
    }

    public function handle(): void
    {
        $startedAt = microtime(true);
        match ($this->kind) {
            'http' => $this->call($this->amount),
            'db' => $this->query($this->amount),
            'mixed' => $this->mixed($this->amount),
            'cpu' => self::compute($this->amount),
        };
        DB::insert(
            'INSERT INTO handled (message, kind, amount, sent_at, started_at, finished_at, pid) VALUES (?, ?, ?, ?, ?, ?, ?)',
            [$this->number, $this->kind, $this->amount, $this->sentAt, $startedAt, microtime(true), getmypid()],
        );
    }

    private function call(int $milliseconds): void
    {
        $answer = Http::timeout(30)->get(config('services.slow_api') . '/wait/' . $milliseconds)->throw()->json();
        if ($answer['status'] !== 'ok') {
            throw new \RuntimeException('Unexpected answer');
        }
    }

    private function query(int $milliseconds): void
    {
        DB::scalar('SELECT SLEEP(?)', [$milliseconds / 1000]);
    }

    private function mixed(int $milliseconds): void
    {
        $this->call(intdiv($milliseconds, 2));
        $this->query(intdiv($milliseconds, 4));
        $this->call(intdiv($milliseconds, 4));
    }

    private static function compute(int $hashes): void
    {
        $hash = '';
        for ($i = 0; $i < $hashes; ++$i) {
            $hash = hash('sha256', $hash . $i);
        }
    }
}
