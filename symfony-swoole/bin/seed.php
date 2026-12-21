<?php

require dirname(__DIR__) . '/vendor/autoload.php';

$kernel = new App\Kernel('prod', false);
$kernel->boot();
$db = $kernel->getContainer()->get('doctrine')->getConnection();
$db->executeStatement('CREATE TABLE IF NOT EXISTS authors (id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY, username VARCHAR(255) NOT NULL, created_at TIMESTAMP NULL, updated_at TIMESTAMP NULL)');
$db->executeStatement('CREATE TABLE IF NOT EXISTS chirps (id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY, text VARCHAR(255) NOT NULL, likes INT UNSIGNED NOT NULL DEFAULT 0, author_id BIGINT UNSIGNED NOT NULL, created_at TIMESTAMP NULL, updated_at TIMESTAMP NULL, FOREIGN KEY (author_id) REFERENCES authors(id))');
$db->executeStatement('CREATE TABLE IF NOT EXISTS payloads (id INT UNSIGNED PRIMARY KEY, data MEDIUMTEXT NOT NULL)');
// What a request reads when BENCHMARK_PAYLOAD is heavy: 64 rows of 8 KiB, half a megabyte, the same in every runner.
for ($id = 1; $id <= 64; $id++) {
    $data = '';
    for ($block = 0; $block < 128; $block++) {
        $data .= hash('sha256', "payload {$id} {$block}");
    }
    $db->executeStatement('INSERT IGNORE INTO payloads VALUES (?, ?)', [$id, $data]);
}
$db->transactional(static function ($db): void {
    $timestamp = '2026-01-01 00:00:00';
    for ($id = 1; $id <= 10; $id++) {
        $db->executeStatement('INSERT IGNORE INTO authors VALUES (?, ?, ?, ?)', [$id, "author{$id}", $timestamp, $timestamp]);
    }
    for ($id = 1; $id <= 200; $id++) {
        $db->executeStatement('INSERT IGNORE INTO chirps (id, text, author_id, created_at, updated_at) VALUES (?, ?, ?, ?, ?)', [$id, "Chirp {$id}", (($id - 1) % 10) + 1, $timestamp, $timestamp]);
    }
});
