-- Job Operasi + Inventori QR. Import melalui phpMyAdmin (MySQL 5.7+ / MariaDB 10.3+).
CREATE TABLE ops_job (
  id VARCHAR(24) PRIMARY KEY,
  status VARCHAR(12) NOT NULL,
  tarikh DATE NULL,
  dok VARCHAR(24) NOT NULL UNIQUE,      -- satu invois atau sebut harga = satu job
  data MEDIUMTEXT NOT NULL,             -- JSON penuh job (pelanggan, barang, krew, log, bukti)
  staf VARCHAR(64) NOT NULL,
  diubah DATETIME NOT NULL
);
CREATE INDEX ops_job_status ON ops_job (status, tarikh);
CREATE TABLE ops_dok (id VARCHAR(24) PRIMARY KEY, data MEDIUMTEXT NOT NULL, dicipta DATETIME NOT NULL);
CREATE TABLE ops_kira (nama VARCHAR(12) PRIMARY KEY, nilai INT NOT NULL);
INSERT INTO ops_kira (nama, nilai) VALUES ('no', 0);
CREATE TABLE ops_barang (
  id VARCHAR(24) PRIMARY KEY, n VARCHAR(80) NOT NULL, lok VARCHAR(12) NOT NULL,
  q INT NOT NULL DEFAULT 0, min INT NOT NULL DEFAULT 0, maks INT NOT NULL DEFAULT 1
);
CREATE TABLE ops_rekod (
  no INTEGER PRIMARY KEY AUTO_INCREMENT, masa VARCHAR(32) NOT NULL, jenis VARCHAR(8) NOT NULL,
  barang VARCHAR(24) NOT NULL, q INT NOT NULL, job VARCHAR(24) NOT NULL DEFAULT '', baki INT NOT NULL, staf VARCHAR(64) NOT NULL
);
CREATE INDEX ops_rekod_barang ON ops_rekod (barang, no);
