<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;
use Illuminate\Database\Eloquent\Relations\HasMany;

class Order extends Model
{
    public $timestamps = false;

    protected $casts = ['priced_at' => 'datetime'];

    public function customer(): BelongsTo
    {
        return $this->belongsTo(Customer::class);
    }

    public function lines(): HasMany
    {
        return $this->hasMany(OrderLine::class);
    }

    public function price(): void
    {
        $percent = $this->customer->discountPercent();
        $net = $discounts = $vat = $weight = 0;
        foreach ($this->lines as $line) {
            $discount = $line->discountCents($percent);
            $lineNet = $line->grossCents() - $discount;
            $discounts += $discount;
            $net += $lineNet;
            $vat += intdiv($lineNet * $line->product->vat_percent, 100);
            $weight += $line->weightGrams();
        }
        $this->net_cents = $net;
        $this->discount_cents = $discounts;
        $this->vat_cents = $vat;
        // Free from 100.00 on, else 4.90 and 1.00 for each full kilogram.
        $this->shipping_cents = $net >= 10000 ? 0 : 490 + 100 * intdiv($weight, 1000);
        $this->total_cents = $net + $vat + $this->shipping_cents;
        $this->status = 'priced';
        $this->priced_at = now();
    }
}
