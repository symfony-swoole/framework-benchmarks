<?php

namespace App;

use App\Entity\Order;
use Doctrine\ORM\EntityManagerInterface;
use Doctrine\Persistence\ManagerRegistry;
use Symfony\Component\Messenger\Attribute\AsMessageHandler;

/**
 * Ordinary work, the same as laravel-queue/app/Jobs/ProcessOrder.php: two queries read an order with its customer, and
 * its lines with their products; the model prices the order; a transaction saves it. Then the row in `handled` that
 * every message of these benchmarks ends with, from which k6/run-orders.py counts and times them.
 */
#[AsMessageHandler]
final class ProcessOrderHandler
{
    /**
     * The registry and not the entity manager: the child processes and threads of Symfony's --concurrency clear the
     * entity manager between messages by resetting the registry, and only when something has loaded it. With the entity
     * manager injected alone, each kept the orders it had seen, and saved a later change to one of them wrongly.
     */
    public function __construct(private readonly ManagerRegistry $doctrine)
    {
    }

    public function __invoke(ProcessOrder $message): void
    {
        $startedAt = microtime(true);
        $entities = $this->doctrine->getManager();
        \assert($entities instanceof EntityManagerInterface);
        $order = $entities->createQuery('SELECT o, c FROM App\Entity\Order o JOIN o.customer c WHERE o.id = :id')
            ->setParameter('id', $message->number)
            ->getSingleResult();
        \assert($order instanceof Order);
        $lines = $entities->createQuery('SELECT l, p FROM App\Entity\OrderLine l JOIN l.product p WHERE l.order = :order ORDER BY l.id')
            ->setParameter('order', $order)
            ->getResult();
        $order->price($lines);
        $entities->flush();

        $entities->getConnection()->executeStatement(
            'INSERT INTO handled (message, kind, amount, sent_at, started_at, finished_at, pid) VALUES (?, ?, ?, ?, ?, ?, ?)',
            [$message->number, 'order', \count($lines), $message->sentAt, $startedAt, microtime(true), self::worker()],
        );
    }

    /** A number of this process, or this thread: threads share a process id. */
    private static function worker(): int
    {
        static $worker;

        return $worker ??= random_int(1, 2147483647);
    }
}
