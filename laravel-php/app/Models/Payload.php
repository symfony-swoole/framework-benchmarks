<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

/** One of the 64 rows of 8 KiB a request reads when BENCHMARK_PAYLOAD is heavy: half a megabyte in all. */
class Payload extends Model
{
    public $timestamps = false;
}
