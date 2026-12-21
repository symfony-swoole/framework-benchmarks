<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Schema;

// What a request reads when BENCHMARK_PAYLOAD is heavy: 64 rows of 8 KiB, half a megabyte, the same in every runner.
return new class extends Migration
{
    public function up(): void
    {
        Schema::create('payloads', function (Blueprint $table): void {
            $table->unsignedInteger('id')->primary();
            $table->mediumText('data');
        });
        for ($id = 1; $id <= 64; $id++) {
            $data = '';
            for ($block = 0; $block < 128; $block++) {
                $data .= hash('sha256', "payload {$id} {$block}");
            }
            DB::table('payloads')->insert(['id' => $id, 'data' => $data]);
        }
    }

    public function down(): void
    {
        Schema::dropIfExists('payloads');
    }
};
