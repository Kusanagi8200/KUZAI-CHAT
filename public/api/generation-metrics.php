<?php
declare(strict_types=1);

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store, max-age=0');

if (($_SERVER['REQUEST_METHOD'] ?? 'GET') !== 'GET') {
    http_response_code(405);
    echo json_encode(['ok' => false]);
    exit;
}

$curl = curl_init('http://127.0.0.1:8087/metrics');

if ($curl === false) {
    http_response_code(503);
    echo json_encode(['ok' => false]);
    exit;
}

curl_setopt_array($curl, [
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_CONNECTTIMEOUT_MS => 400,
    CURLOPT_TIMEOUT_MS => 1200,
    CURLOPT_FOLLOWLOCATION => false,
    CURLOPT_PROXY => '',
]);

$body = curl_exec($curl);
$code = curl_getinfo($curl, CURLINFO_RESPONSE_CODE);
curl_close($curl);

$data = is_string($body) && strlen($body) <= 1048576
    ? json_decode($body, true)
    : null;

$tokens = $data['tokens_processed'] ?? null;

if ($code !== 200 || !is_int($tokens) || $tokens < 0
    || ($data['cuda_healthy'] ?? false) !== true) {
    http_response_code(503);
    echo json_encode(['ok' => false]);
    exit;
}

echo json_encode([
    'ok' => true,
    'scope' => 'global_engine',
    'tokens_processed' => $tokens,
    'timestamp' => microtime(true),
]);
