<?php

namespace App;

/** An ordinary message: the order with this number is to be priced (ProcessOrderHandler). */
final readonly class ProcessOrder
{
    public function __construct(
        public int $number,
        public float $sentAt,
    ) {
    }
}
