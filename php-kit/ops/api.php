<?php
// API kecil untuk templat "Job Operasi" dan "Inventori QR" (CodeWeb). PHP 8.2+, MySQL/MariaDB (atau SQLite untuk ujian).
// Dalam kedua-dua templat, tetapkan:  const API = '/api/ops.php'
declare(strict_types=1);
ini_set('display_errors', '0');
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');

$c = require __DIR__ . '/config.php';
session_start(['cookie_httponly' => true, 'cookie_samesite' => 'Lax', 'cookie_secure' => !empty($_SERVER['HTTPS'])]);

function jawab(array $isi, int $kod = 200): never
{
    http_response_code($kod);
    echo json_encode($isi, JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR);
    exit;
}

// 1. LOG MASUK. Guna sesi OS anda: config.php memulangkan id staf, atau null jika belum log masuk.
$staf = ($c['staf'])();
if ($staf === null) jawab(['ralat' => 'Sila log masuk'], 401);
$_SESSION['csrf'] ??= bin2hex(random_bytes(32));

$db = new PDO($c['dsn'], $c['user'] ?? null, $c['pass'] ?? null, [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION, PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC, PDO::ATTR_EMULATE_PREPARES => false]);
$lite = $db->getAttribute(PDO::ATTR_DRIVER_NAME) === 'sqlite';

function q(PDO $db, string $sql, array $p = []): PDOStatement { $s = $db->prepare($sql); $s->execute($p); return $s; }
function teks(mixed $v, int $had, string $nama = 'Medan', bool $wajib = false): string
{
    $v = is_string($v) ? trim($v) : '';
    if (mb_strlen($v) > $had || ($wajib && $v === '')) jawab(['ralat' => "$nama tidak sah"], 422);
    return $v;
}
function hari(mixed $v): ?string { return is_string($v) && preg_match('/^\d{4}-\d{2}-\d{2}$/', $v) ? $v : null; }

function semuaJob(PDO $db): array
{
    $j = array_map(fn($r) => json_decode($r['data'], true), q($db, "SELECT data FROM ops_job WHERE status <> 'siap' OR diubah > ? ORDER BY id", [date('Y-m-d H:i:s', strtotime('-60 days'))])->fetchAll());
    $d = array_map(fn($r) => json_decode($r['data'], true), q($db, 'SELECT data FROM ops_dok ORDER BY dicipta DESC LIMIT 100')->fetchAll());
    $n = (int) q($db, 'SELECT nilai FROM ops_kira WHERE nama = ?', ['no'])->fetchColumn();
    return ['job' => $j, 'dok' => $d, 'n' => $n, 'tarikh' => date('Y-m-d')];
}
function semuaStok(PDO $db): array
{
    return ['barang' => q($db, 'SELECT id, n, lok, q, min, maks FROM ops_barang ORDER BY id')->fetchAll(),
        'rekod' => q($db, 'SELECT r.masa AS t, r.jenis, r.barang AS id, b.n, r.q, r.job, r.baki FROM ops_rekod r JOIN ops_barang b ON b.id = r.barang ORDER BY r.no DESC LIMIT 500')->fetchAll()];
}

if ($_SERVER['REQUEST_METHOD'] === 'GET') jawab((isset($_GET['stok']) ? semuaStok($db) : semuaJob($db)) + ['csrf' => $_SESSION['csrf']]);
if ($_SERVER['REQUEST_METHOD'] !== 'POST') jawab(['ralat' => 'Kaedah tidak dibenarkan'], 405);
if (!hash_equals($_SESSION['csrf'], (string) ($_SERVER['HTTP_X_CSRF'] ?? ''))) jawab(['ralat' => 'Sesi tamat. Muat semula halaman.'], 403);

$isi = json_decode((string) file_get_contents('php://input', false, null, 0, 3_000_000), true);
$jenis = is_array($isi) ? ($isi['jenis'] ?? '') : '';
$d = is_array($isi['data'] ?? null) ? $isi['data'] : jawab(['ralat' => 'JSON tidak sah'], 400);

$db->beginTransaction();
try {
    if ($jenis === 'job' || $jenis === 'dok') {
        $id = teks($d['id'] ?? '', 24, 'ID', true);
        if (!preg_match('/^[A-Z]{2,4}-\d{1,9}$/', $id)) jawab(['ralat' => 'ID tidak sah'], 422);
        $no = (int) substr(strrchr($id, '-'), 1);
        $data = json_encode($d, JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR);
        $kini = date('Y-m-d H:i:s');
        if ($jenis === 'job') {
            $status = in_array($d['status'] ?? '', ['tentatif', 'baru', 'jadual', 'jalan', 'sampai', 'siap'], true) ? $d['status'] : jawab(['ralat' => 'Status tidak sah'], 422);
            $p = [$status, hari($d['tarikh'] ?? null), teks($d['dok'] ?? '', 24), $data, $staf, $kini, $id];
            // Nombor sama tetapi invois lain = dua staf mencipta serentak. Jangan tindih. (Sebut harga menjadi invois dibenarkan.)
            $lama = q($db, 'SELECT dok FROM ops_job WHERE id=?', [$id])->fetchColumn();
            if ($lama !== false && $lama !== $p[2] && !(str_starts_with($lama, 'SH-') && str_starts_with($p[2], 'INV-'))) throw new DomainException('Nombor ini baru digunakan oleh staf lain. Simpan sekali lagi.');
            if ($lama !== false) q($db, 'UPDATE ops_job SET status=?, tarikh=?, dok=?, data=?, staf=?, diubah=? WHERE id=?', $p);
            else q($db, 'INSERT INTO ops_job (status, tarikh, dok, data, staf, diubah, id) VALUES (?,?,?,?,?,?,?)', $p); // dok UNIQUE: satu invois = satu job
        } else {
            if ($asal = teks($d['asal'] ?? '', 24)) q($db, 'DELETE FROM ops_dok WHERE id=?', [$asal]);
            q($db, 'INSERT INTO ops_dok (id, data, dicipta) VALUES (?,?,?)', [$id, $data, $kini]);
        }
        q($db, 'UPDATE ops_kira SET nilai = CASE WHEN nilai < ? THEN ? ELSE nilai END WHERE nama = ?', [$no >= 2000 ? $no - 2000 : $no, $no >= 2000 ? $no - 2000 : $no, 'no']);
        $db->commit();
        jawab(['ok' => true]);
    }
    if ($jenis === 'barang') {
        $id = teks($d['id'] ?? '', 24, 'Kod', true); $ada = q($db, 'SELECT q FROM ops_barang WHERE id=?', [$id])->fetchColumn();
        $v = [teks($d['n'] ?? '', 80, 'Nama', true), teks($d['lok'] ?? '', 12), max(0, (int) ($d['min'] ?? 0)), max(1, (int) ($d['maks'] ?? 1))];
        if ($ada === false) { // baki awal sahaja; selepas itu baki hanya berubah melalui 'gerak'
            $q0 = max(0, (int) ($d['q'] ?? 0));
            q($db, 'INSERT INTO ops_barang (n, lok, min, maks, q, id) VALUES (?,?,?,?,?,?)', [...$v, $q0, $id]);
            if ($q0) q($db, 'INSERT INTO ops_rekod (masa, jenis, barang, q, job, baki, staf) VALUES (?,?,?,?,?,?,?)', [date('c'), 'masuk', $id, $q0, '', $q0, $staf]);
        } else q($db, 'UPDATE ops_barang SET n=?, lok=?, min=?, maks=? WHERE id=?', [...$v, $id]);
        $db->commit();
        jawab(semuaStok($db));
    }
    if ($jenis === 'gerak') {
        $m = in_array($d['jenis'] ?? '', ['masuk', 'keluar', 'kira'], true) ? $d['jenis'] : jawab(['ralat' => 'Jenis tidak sah'], 422);
        $baris = array_slice(is_array($d['baris'] ?? null) ? $d['baris'] : [], 0, 200); $job = teks($d['job'] ?? '', 24);
        usort($baris, fn($a, $b) => strcmp((string) ($a['id'] ?? ''), (string) ($b['id'] ?? ''))); // susunan tetap: elak deadlock
        foreach ($baris as $x) {
            $id = (string) ($x['id'] ?? ''); $n = $x['q'] ?? null;
            if (!is_int($n) || $n < ($m === 'kira' ? 0 : 1) || $n > 99999) throw new DomainException('Kuantiti tidak sah');
            $b = q($db, 'SELECT n, q FROM ops_barang WHERE id=?' . ($lite ? '' : ' FOR UPDATE'), [$id])->fetch() ?: throw new DomainException("$id tiada dalam stok");
            $baki = match ($m) { 'masuk' => $b['q'] + $n, 'keluar' => $b['q'] - $n, 'kira' => $n };
            if ($baki < 0) throw new DomainException("{$b['n']} tinggal {$b['q']} sahaja");
            q($db, 'UPDATE ops_barang SET q=? WHERE id=?', [$baki, $id]);
            q($db, 'INSERT INTO ops_rekod (masa, jenis, barang, q, job, baki, staf) VALUES (?,?,?,?,?,?,?)', [date('c'), $m, $id, $m === 'kira' ? $n - $b['q'] : $n, $job, $baki, $staf]);
        }
        $db->commit();
        jawab(semuaStok($db));
    }
    $db->rollBack();
    jawab(['ralat' => 'Jenis tidak dikenali'], 400);
} catch (DomainException $e) {
    $db->rollBack();
    jawab(['ralat' => $e->getMessage()], 409);
} catch (Throwable $e) {
    if ($db->inTransaction()) $db->rollBack();
    error_log('ops api: ' . $e->getMessage());
    jawab(['ralat' => 'Tidak dapat menyimpan'], $e instanceof PDOException && $e->getCode() === '23000' ? 409 : 500);
}
