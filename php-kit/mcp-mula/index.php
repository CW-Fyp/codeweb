<?php
// Pelayan MCP paling ringkas: dua alat, baca sahaja, tanpa pangkalan data. PHP 8.2+.
declare(strict_types=1);
ini_set('display_errors', '0');

// 1. Data anda. Tukar kepada data sendiri, contohnya daripada pangkalan data.
const MENU = ['laksa' => 9.50, 'nasi lemak' => 7.00, 'mi kolok' => 8.00, 'teh ais' => 3.00];

// 2. Senarai alat yang Claude boleh nampak
const ALAT = [
    ['name' => 'cari_menu', 'description' => 'Cari makanan dan harga dalam menu kedai.',
     'inputSchema' => ['type' => 'object', 'properties' => ['kata' => ['type' => 'string']], 'required' => ['kata']],
     'annotations' => ['readOnlyHint' => true]],
    ['name' => 'kira_jumlah', 'description' => 'Kira jumlah harga satu makanan ikut kuantiti.',
     'inputSchema' => ['type' => 'object', 'properties' => ['makanan' => ['type' => 'string'], 'kuantiti' => ['type' => 'integer', 'minimum' => 1, 'maximum' => 100]], 'required' => ['makanan', 'kuantiti']],
     'annotations' => ['readOnlyHint' => true]],
];

// 3. Kerja sebenar setiap alat. Semak input, jangan percaya terus.
function jalankan(string $nama, array $a): string
{
    if ($nama === 'cari_menu' && is_string($a['kata'] ?? null)) {
        $jumpa = array_filter(MENU, fn($m) => str_contains($m, mb_strtolower(trim($a['kata']))), ARRAY_FILTER_USE_KEY);
        return $jumpa ? implode("\n", array_map(fn($m, $h) => sprintf('%s: RM%.2f', $m, $h), array_keys($jumpa), $jumpa)) : 'Tiada dalam menu.';
    }
    if ($nama === 'kira_jumlah' && is_string($a['makanan'] ?? null) && is_int($a['kuantiti'] ?? null)) {
        $harga = MENU[mb_strtolower($a['makanan'])] ?? null;
        if ($harga === null || $a['kuantiti'] < 1 || $a['kuantiti'] > 100) throw new InvalidArgumentException('Makanan atau kuantiti tidak sah.');
        return sprintf('Jumlah: RM%.2f', $harga * $a['kuantiti']);
    }
    throw new InvalidArgumentException('Alat atau input tidak sah.');
}

// 4. Bahasa MCP: terima JSON, pulangkan JSON
function hantar(int $kod, ?array $isi = null): never
{
    http_response_code($kod);
    header('Content-Type: application/json');
    if ($isi !== null) echo json_encode($isi, JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR);
    exit;
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') hantar(405);
$m = json_decode((string) file_get_contents('php://input', false, null, 0, 65536), true);
if (!is_array($m) || !is_string($m['method'] ?? null)) hantar(400, ['error' => 'JSON tidak sah']);
if (!isset($m['id'])) hantar(202); // pemberitahuan, tiada jawapan

$p = is_array($m['params'] ?? null) ? $m['params'] : [];
try {
    $hasil = match ($m['method']) {
        'initialize' => ['protocolVersion' => '2025-06-18', 'capabilities' => ['tools' => new stdClass], 'serverInfo' => ['name' => 'kedai-contoh', 'version' => '1.0.0']],
        'ping' => new stdClass,
        'tools/list' => ['tools' => ALAT],
        'tools/call' => ['content' => [['type' => 'text', 'text' => jalankan((string) ($p['name'] ?? ''), (array) ($p['arguments'] ?? []))]]],
        default => null,
    };
} catch (InvalidArgumentException $e) {
    $hasil = ['content' => [['type' => 'text', 'text' => $e->getMessage()]], 'isError' => true];
}
hantar(200, ['jsonrpc' => '2.0', 'id' => $m['id']] + ($hasil === null ? ['error' => ['code' => -32601, 'message' => 'Tidak disokong']] : ['result' => $hasil]));
