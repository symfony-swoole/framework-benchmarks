<?php

namespace App;

use Doctrine\DBAL\Connection;
use Doctrine\ORM\EntityManagerInterface;
use OpenSwoole\Coroutine\Channel;
use SwooleBundle\SwooleBundle\Bridge\Symfony\Container\CoWrapper;
use Symfony\Component\DependencyInjection\Attribute\Autowire;
use Symfony\Component\HttpFoundation\JsonResponse;
use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\Routing\Attribute\Route;
use Symfony\Contracts\HttpClient\HttpClientInterface;

/**
 * Requests that wait (k6/run-wait.py):
 *
 *   GET /api/v1/chirps/{id}/external?wait=1000  a call to another service that takes that long, then the chirp
 *   GET /api/v1/report?wait=100                 five database queries that take that long each
 */
final class WaitController
{
    private const AUTHORS = [1, 2, 3, 4, 5];

    public function __construct(
        private readonly ChirpController $chirps,
        private readonly HttpClientInterface $http,
        #[Autowire('%env(default:slow_api_url:SLOW_API_URL)%')] private readonly string $slowApi,
    ) {
    }

    #[Route('/api/v1/chirps/{id}/external', requirements: ['id' => '\d+'], methods: ['GET'])]
    public function external(int $id, Request $request, EntityManagerInterface $em): JsonResponse
    {
        // The call comes first, so the request holds no database connection while it waits for it.
        $answer = $this->http->request('GET', $this->slowApi . '/wait/' . $request->query->getInt('wait'), ['timeout' => 30])->toArray();
        $response = $this->chirps->show($id, $em);
        $response->headers->set('X-External-Status', $answer['status']);

        return $response;
    }

    #[Route('/api/v1/report', methods: ['GET'])]
    public function report(Request $request, Connection $db): JsonResponse
    {
        $seconds = $request->query->getInt('wait') / 1000;
        $count = static fn (int $author): int => (int) $db->fetchAssociative(
            'SELECT (SELECT COUNT(*) FROM chirps WHERE author_id = ?) AS chirps, SLEEP(?) AS waited',
            [$author, $seconds],
        )['chirps'];
        $counts = [];
        if (getenv('SWOOLE_COROUTINES') !== 'off') {
            // Each query in a coroutine of its own, which has a database connection of its own.
            $done = new Channel(count(self::AUTHORS));
            foreach (self::AUTHORS as $author) {
                CoWrapper::go(static function () use ($author, $count, $done): void {
                    try {
                        $done->push([$author, $count($author)]);
                    } catch (\Throwable $error) {
                        $done->push([$author, $error]);
                    }
                });
            }
            foreach (self::AUTHORS as $_) {
                [$author, $result] = $done->pop();
                if ($result instanceof \Throwable) {
                    throw $result;
                }
                $counts[$author] = $result;
            }
            ksort($counts);
        } else {
            foreach (self::AUTHORS as $author) {
                $counts[$author] = $count($author);
            }
        }

        return new JsonResponse(['chirps' => $counts]);
    }
}
