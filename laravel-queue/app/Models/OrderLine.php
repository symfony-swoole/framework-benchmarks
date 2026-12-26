<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;

class OrderLine extends Model
{
    public $timestamps = false;

    public function product(): BelongsTo
    {
        return $this->belongsTo(Product::class);
    }

    public function grossCents(): int
    {
        return $this->product->price_cents * $this->quantity;
    }

    /** The customer's discount, and more for five or ten of the same product. */
    public function discountCents(int $customerPercent): int
    {
        $percent = $customerPercent + match (true) {
            $this->quantity >= 10 => 10,
            $this->quantity >= 5 => 5,
            default => 0,
        };

        return intdiv($this->grossCents() * $percent, 100);
    }

    public function weightGrams(): int
    {
        return $this->product->weight_grams * $this->quantity;
    }
}
