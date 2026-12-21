<?php

namespace App\Http\Controllers;

use App\Models\Chirp;
use App\Models\Payload;
use Illuminate\Http\JsonResponse;

/**
 * Eloquent models, hydrated and serialized as they are.
 *
 *   GET  /api/v1/chirps             the count, the page, the page's authors                     3 SELECTs
 *   GET  /api/v1/chirps/{id}        the chirp, its author, how many chirps the author has       3 SELECTs
 *   POST /api/v1/chirps/{id}/likes  one more like (an atomic UPDATE), then the chirp as above   1 UPDATE, 3 SELECTs
 *
 * With BENCHMARK_PAYLOAD=heavy every request also reads half a megabyte (the 64 payloads, one more SELECT) and
 * answers with its size and checksum: a request then holds real data in memory while it runs.
 */
class ChirpController extends Controller
{
    public function index(): JsonResponse
    {
        return response()->json(Chirp::with('author')->orderByDesc('id')->paginate(50)->toArray() + $this->payload());
    }

    public function show(int $chirp): JsonResponse
    {
        $model = Chirp::find($chirp);
        if ($model === null) {
            return response()->json(['message' => 'Not found'], 404);
        }
        // Reading the author loads it with a query of its own.
        $model->author->setAttribute('chirps_count', Chirp::where('author_id', $model->author_id)->count());

        return response()->json($model->toArray() + $this->payload());
    }

    public function like(int $chirp): JsonResponse
    {
        // Counted in the database, so two requests at once never lose a like.
        return Chirp::whereKey($chirp)->increment('likes') === 0
            ? response()->json(['message' => 'Not found'], 404)
            : $this->show($chirp);
    }

    /**
     * @return array{}|array{payload: array{bytes: int, crc32: string}}
     */
    private function payload(): array
    {
        if (getenv('BENCHMARK_PAYLOAD') !== 'heavy') {
            return [];
        }
        $bytes = 0;
        $checksum = hash_init('crc32b');
        foreach (Payload::orderBy('id')->get() as $payload) {
            $bytes += strlen($payload->data);
            hash_update($checksum, $payload->data);
        }

        return ['payload' => ['bytes' => $bytes, 'crc32' => hash_final($checksum)]];
    }
}
