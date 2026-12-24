<?php

namespace App;

use Doctrine\DBAL\Connection;
use Symfony\Component\DependencyInjection\Attribute\Autowire;
use Symfony\Component\Messenger\Attribute\AsMessageHandler;
use Symfony\Contracts\HttpClient\HttpClientInterface;

/**
 * The work of a message, the same as laravel-queue/app/Jobs/Work.php:
 *
 *   http   a call to a service that takes that long
 *   db     a database query that takes that long
 *   mixed  a call, a query and a call, one after the other, which take that long together
 *   cpu    that many hashes, and no waiting
 *
 * Every message ends with a row of its own in `handled`, from which k6/run-queues.py counts and times them.
 */
#[AsMessageHandler]
final class WorkHandler
{
    public function __construct(
        private readonly HttpClientInterface $http,
        private readonly Connection $db,
        #[Autowire('%env(SLOW_API_URL)%')] private readonly string $slowApi,
    ) {
    }

    public function __invoke(Work $work): void
    {
        $startedAt = microtime(true);
        match ($work->kind) {
            'http' => $this->call($work->amount),
            'db' => $this->query($work->amount),
            'mixed' => $this->mixed($work->amount),
            'cpu' => self::compute($work->amount),
        };
        $this->db->executeStatement(
            'INSERT INTO handled (message, kind, amount, sent_at, started_at, finished_at, pid) VALUES (?, ?, ?, ?, ?, ?, ?)',
            [$work->number, $work->kind, $work->amount, $work->sentAt, $startedAt, microtime(true), self::worker()],
        );
    }

    /** A number of this process, or this thread: threads share a process id. */
    private static function worker(): int
    {
        static $worker;

        return $worker ??= random_int(1, 2147483647);
    }

    private function call(int $milliseconds): void
    {
        $answer = $this->http->request('GET', $this->slowApi . '/wait/' . $milliseconds, ['timeout' => 30])->toArray();
        if ($answer['status'] !== 'ok') {
            throw new \RuntimeException('Unexpected answer');
        }
    }

    private function query(int $milliseconds): void
    {
        $this->db->fetchOne('SELECT SLEEP(?)', [$milliseconds / 1000]);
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
