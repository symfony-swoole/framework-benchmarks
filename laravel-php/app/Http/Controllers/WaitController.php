<?php

namespace App\Http\Controllers;

use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Http;
use Nitromethane\Coroutine\Co;

/**
 * Requests that wait (k6/run-wait.py):
 *
 *   GET /api/v1/chirps/{id}/external?wait=1000  a call to another service that takes that long, then the chirp
 *   GET /api/v1/report?wait=100                 five database queries that take that long each
 */
class WaitController extends Controller
{
    private const AUTHORS = [1, 2, 3, 4, 5];

    public function external(Request $request, ChirpController $chirps, int $chirp): JsonResponse
    {
        // The call comes first, so the request holds no database connection while it waits for it.
        $answer = Http::timeout(30)->get((getenv('SLOW_API_URL') ?: 'http://slow-api:8080').'/wait/'.$request->integer('wait'))->throw()->json();

        return $chirps->show($chirp)->header('X-External-Status', $answer['status']);
    }

    public function report(Request $request): JsonResponse
    {
        $seconds = $request->integer('wait') / 1000;
        $queries = [];
        foreach (self::AUTHORS as $author) {
            $queries[$author] = static fn (): int => (int) DB::selectOne(
                'SELECT (SELECT COUNT(*) FROM chirps WHERE author_id = ?) AS chirps, SLEEP(?) AS waited',
                [$author, $seconds],
            )->chirps;
        }
        // On Nitromethane each query has a coroutine and a database connection of its own; elsewhere there is one
        // connection, which runs one query at a time.
        $counts = class_exists(Co::class) ? Co::concurrent($queries) : array_map(static fn (\Closure $query): int => $query(), $queries);

        return response()->json(['chirps' => $counts]);
    }
}
