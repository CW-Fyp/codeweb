<?php
// Salin sebagai config.php. Jangan muat naik config.php ke GitHub.
return [
    'dsn'  => 'mysql:host=localhost;dbname=NAMA_DB;charset=utf8mb4',
    'user' => 'PENGGUNA_DB',
    'pass' => 'KATA_LALUAN_DB',
    // Pulangkan id staf daripada sesi OS anda. null = belum log masuk, semua permintaan ditolak.
    'staf' => fn(): ?string => isset($_SESSION['user_id']) ? (string) $_SESSION['user_id'] : null,
];
