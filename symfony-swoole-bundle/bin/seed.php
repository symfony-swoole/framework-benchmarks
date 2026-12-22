<?php

// Plain PDO seed: avoids booting the coroutine-aware kernel outside the Swoole server.
$url = parse_url(getenv('DATABASE_URL'));
// MySQL's health check passes while its first-start server still listens on the socket alone: wait for the port.
for ($attempt = 1; ; $attempt++) {
    try {
        $pdo = new PDO(sprintf('mysql:host=%s;port=%d;dbname=%s', $url['host'], $url['port'] ?? 3306, ltrim($url['path'], '/')), $url['user'], $url['pass'], [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]);
        break;
    } catch (PDOException $exception) {
        if ($attempt === 60) {
            throw $exception;
        }
        sleep(1);
    }
}
$pdo->exec('CREATE TABLE IF NOT EXISTS authors (id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY, username VARCHAR(255) NOT NULL, created_at TIMESTAMP NULL, updated_at TIMESTAMP NULL)');
$pdo->exec('CREATE TABLE IF NOT EXISTS chirps (id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY, text VARCHAR(255) NOT NULL, likes INT UNSIGNED NOT NULL DEFAULT 0, author_id BIGINT UNSIGNED NOT NULL, created_at TIMESTAMP NULL, updated_at TIMESTAMP NULL, FOREIGN KEY (author_id) REFERENCES authors(id))');
$pdo->exec('CREATE TABLE IF NOT EXISTS payloads (id INT UNSIGNED PRIMARY KEY, data MEDIUMTEXT NOT NULL)');
// What a request reads when BENCHMARK_PAYLOAD is heavy: 64 rows of 8 KiB, half a megabyte, the same in every runner.
for ($id = 1; $id <= 64; $id++) {
    $data = '';
    for ($block = 0; $block < 128; $block++) {
        $data .= hash('sha256', "payload {$id} {$block}");
    }
    $pdo->prepare('INSERT IGNORE INTO payloads VALUES (?, ?)')->execute([$id, $data]);
}
$timestamp = '2026-01-01 00:00:00';
$pdo->beginTransaction();
$author = $pdo->prepare('INSERT IGNORE INTO authors VALUES (?, ?, ?, ?)');
for ($id = 1; $id <= 10; $id++) {
    $author->execute([$id, "author{$id}", $timestamp, $timestamp]);
}
$chirp = $pdo->prepare('INSERT IGNORE INTO chirps (id, text, author_id, created_at, updated_at) VALUES (?, ?, ?, ?, ?)');
for ($id = 1; $id <= 200; $id++) {
    $chirp->execute([$id, "Chirp {$id}", (($id - 1) % 10) + 1, $timestamp, $timestamp]);
}
$pdo->commit();
echo "seeded\n";
