-- =====================================================
-- DATABASE: absensi_mahasiswa
-- =====================================================

CREATE DATABASE IF NOT EXISTS absensi_mahasiswa
CHARACTER SET utf8mb4
COLLATE utf8mb4_general_ci;

USE absensi_mahasiswa;

-- =====================================================
-- TABLE: users
-- =====================================================
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    role ENUM('admin','dosen') NOT NULL
) ENGINE=InnoDB;

INSERT INTO users (username, password, role) VALUES
('admin', 'admin123', 'admin'),
('dosen1', 'dosen123', 'dosen');

-- =====================================================
-- TABLE: dosen
-- =====================================================
CREATE TABLE dosen (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nidn VARCHAR(20) NOT NULL UNIQUE,
    nama VARCHAR(100) NOT NULL
) ENGINE=InnoDB;

INSERT INTO dosen (nidn, nama) VALUES
('D001', 'Dosen Satu');

-- =====================================================
-- TABLE: kelas
-- =====================================================
CREATE TABLE kelas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama_kelas VARCHAR(50) NOT NULL
) ENGINE=InnoDB;

INSERT INTO kelas (nama_kelas) VALUES
('TI-1A'),
('TI-1B'),
('TI-2A');

-- =====================================================
-- TABLE: mahasiswa
-- =====================================================
CREATE TABLE mahasiswa (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nim VARCHAR(20) NOT NULL UNIQUE,
    nama VARCHAR(100) NOT NULL,
    kelas_id INT NOT NULL,
    FOREIGN KEY (kelas_id)
        REFERENCES kelas(id)
        ON DELETE CASCADE
) ENGINE=InnoDB;

INSERT INTO mahasiswa (nim, nama, kelas_id) VALUES
('2023001', 'Ahmad', 1),
('2023002', 'Budi', 2);

-- =====================================================
-- TABLE: absensi
-- =====================================================
CREATE TABLE absensi (
    id INT AUTO_INCREMENT PRIMARY KEY,
    mahasiswa_id INT NOT NULL,
    tanggal DATE NOT NULL,
    waktu TIME NOT NULL,
    status ENUM('Hadir','Izin','Sakit','Alpha') DEFAULT 'Hadir',
    metode ENUM('QR','Manual') DEFAULT 'QR',
    FOREIGN KEY (mahasiswa_id)
        REFERENCES mahasiswa(id)
        ON DELETE CASCADE
) ENGINE=InnoDB;

-- =====================================================
-- SAMPLE DATA ABSENSI
-- =====================================================
INSERT INTO absensi (mahasiswa_id, tanggal, waktu, status, metode) VALUES
(1, CURDATE(), CURTIME(), 'Hadir', 'QR');
