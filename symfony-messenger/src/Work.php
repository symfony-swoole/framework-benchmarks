<?php

namespace App;

/** One message: what its handler has to do, and when it was sent. */
final readonly class Work
{
    public function __construct(
        public int $number,
        public string $kind,
        /** Milliseconds to wait, or for `cpu` the number of hashes to compute. */
        public int $amount,
        public float $sentAt,
    ) {
    }
}
