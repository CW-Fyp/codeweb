# Kit PHP untuk Job Operasi dan Inventori QR

1. Import `skema.sql` dalam phpMyAdmin.
2. Salin `config.contoh.php` sebagai `config.php`, isi butiran pangkalan data, dan sambungkan `staf` kepada sesi log masuk OS anda.
3. Letak `api.php` dan `config.php` bersama, contohnya sebagai `/api/ops/`.
4. Dalam `ops-job-operasi.html` dan `ops-inventori-qr.html`, tetapkan `const API = '/api/ops/api.php'`.
5. Selepas invois disimpan dalam sistem jualan anda, panggil `jobDaripadaDokumen(dok)`, atau masukkan baris ke `ops_job` dengan nombor invois sebagai `dok`. Lajur itu UNIQUE, jadi invois yang sama tidak menjadi dua job.

Pelayan mengira baki stok sendiri di dalam transaksi. Dua orang boleh mengimbas serentak tanpa stok menjadi negatif.
