<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Customer extends Model
{
    public $timestamps = false;

    public function discountPercent(): int
    {
        return match ($this->tier) {
            'gold' => 7,
            'silver' => 3,
            default => 0,
        };
    }
}
