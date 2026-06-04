-- phpMyAdmin SQL Dump
-- version 5.2.0
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jun 04, 2026 at 12:35 PM
-- Server version: 10.4.27-MariaDB
-- PHP Version: 7.4.33

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `dbakademik`
--

-- --------------------------------------------------------

--
-- Table structure for table `tbdosen`
--

CREATE TABLE `tbdosen` (
  `nuptk` char(15) NOT NULL,
  `nama_dosen` varchar(100) DEFAULT NULL,
  `pendidikan_terakhir` enum('S2','S3') DEFAULT NULL,
  `jabatan_fungsional` enum('Asisten Ahli','Lektor','Lektor Kepala','Guru Besar') DEFAULT NULL,
  `jenis_kelamin` enum('L','P') DEFAULT NULL,
  `alamat` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbdosen`
--

INSERT INTO `tbdosen` (`nuptk`, `nama_dosen`, `pendidikan_terakhir`, `jabatan_fungsional`, `jenis_kelamin`, `alamat`) VALUES
('123456789012345', 'Dr. Eko Prasetyo', 'S3', 'Guru Besar', 'L', 'Jl. Dosen 1'),
('123456789012346', 'Ir. Rinaawati, M.T.', 'S2', 'Lektor', 'P', 'Jl. Dosen 2'),
('123456789012347', 'Agus Setiawan, M.Kom.', 'S2', 'Asisten Ahli', 'L', 'Jl. Dosen 3');

-- --------------------------------------------------------

--
-- Table structure for table `tbkrs`
--

CREATE TABLE `tbkrs` (
  `id_krs` int(11) NOT NULL,
  `nim` char(10) DEFAULT NULL,
  `kode_mk` char(12) DEFAULT NULL,
  `kelas` varchar(5) DEFAULT NULL,
  `ruang` varchar(5) DEFAULT NULL,
  `hari` enum('Senin','Selasa','Rabu','Kamis','Jumat','Sabtu') DEFAULT NULL,
  `jam` time DEFAULT NULL,
  `nuptk` char(15) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `tbmahasiswa`
--

CREATE TABLE `tbmahasiswa` (
  `nim` char(10) NOT NULL,
  `nama_mahasiswa` varchar(100) DEFAULT NULL,
  `prodi` varchar(50) DEFAULT NULL,
  `jenis_kelamin` enum('L','P') DEFAULT NULL,
  `tempat_lahir` varchar(50) DEFAULT NULL,
  `tanggal_lahir` date DEFAULT NULL,
  `alamat` varchar(50) DEFAULT NULL,
  `desa_kelurahan` varchar(50) DEFAULT NULL,
  `kecamatan` varchar(50) DEFAULT NULL,
  `kabupaten_kota` varchar(50) DEFAULT NULL,
  `provinsi` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbmahasiswa`
--

INSERT INTO `tbmahasiswa` (`nim`, `nama_mahasiswa`, `prodi`, `jenis_kelamin`, `tempat_lahir`, `tanggal_lahir`, `alamat`, `desa_kelurahan`, `kecamatan`, `kabupaten_kota`, `provinsi`) VALUES
('123', 'Andini', 'informatika', 'P', NULL, NULL, NULL, NULL, NULL, NULL, NULL),
('2026000001', 'Budi Santoso', 'Teknik Informatika', 'L', 'Jakarta', '2005-05-12', 'Jl. Merdeka 1', 'Gambir', 'Gambir', 'Jakarta Pusat', 'DKI Jakarta'),
('2026000002', 'Siti Aminah', 'Sistem Informasi', 'P', 'Bandung', '2006-02-20', 'Jl. Dago 45', 'Coblong', 'Coblong', 'Bandung', 'Jawa Barat'),
('2026000003', 'Andi Wijaya', 'Teknik Informatika', 'L', 'Surabaya', '2005-11-02', 'Jl. Pemuda 10', 'Gubeng', 'Gubeng', 'Surabaya', 'Jawa Timur');

-- --------------------------------------------------------

--
-- Table structure for table `tbmatakuliah`
--

CREATE TABLE `tbmatakuliah` (
  `kode_mk` char(12) NOT NULL,
  `nama_matakuliah` varchar(150) DEFAULT NULL,
  `sks` int(11) DEFAULT NULL,
  `semester` enum('I','II','III','IV','V','VI','VII','VIII') DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbmatakuliah`
--

INSERT INTO `tbmatakuliah` (`kode_mk`, `nama_matakuliah`, `sks`, `semester`) VALUES
('MK-INF-001', 'Dasar Pemrograman', 3, 'I'),
('MK-INF-002', 'Basis Data', 4, 'III'),
('MK-INF-003', 'Pemrograman Web', 3, 'III'),
('MK-INF-004', 'Kecerdasan Buatan', 3, 'VII'),
('MK-SIS-001', 'Analisis Sistem', 3, 'V');

-- --------------------------------------------------------

--
-- Table structure for table `tbnilai`
--

CREATE TABLE `tbnilai` (
  `id_nilai` int(11) NOT NULL,
  `id_krs` int(11) DEFAULT NULL,
  `nilai_angka` decimal(5,2) DEFAULT NULL,
  `nilai_huruf` varchar(2) DEFAULT NULL,
  `bobot` decimal(3,2) DEFAULT NULL,
  `mutu` decimal(5,2) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `tbdosen`
--
ALTER TABLE `tbdosen`
  ADD PRIMARY KEY (`nuptk`);

--
-- Indexes for table `tbkrs`
--
ALTER TABLE `tbkrs`
  ADD PRIMARY KEY (`id_krs`),
  ADD KEY `nim` (`nim`),
  ADD KEY `kode_mk` (`kode_mk`),
  ADD KEY `nuptk` (`nuptk`);

--
-- Indexes for table `tbmahasiswa`
--
ALTER TABLE `tbmahasiswa`
  ADD PRIMARY KEY (`nim`);

--
-- Indexes for table `tbmatakuliah`
--
ALTER TABLE `tbmatakuliah`
  ADD PRIMARY KEY (`kode_mk`);

--
-- Indexes for table `tbnilai`
--
ALTER TABLE `tbnilai`
  ADD PRIMARY KEY (`id_nilai`),
  ADD KEY `id_krs` (`id_krs`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `tbkrs`
--
ALTER TABLE `tbkrs`
  MODIFY `id_krs` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `tbnilai`
--
ALTER TABLE `tbnilai`
  MODIFY `id_nilai` int(11) NOT NULL AUTO_INCREMENT;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `tbkrs`
--
ALTER TABLE `tbkrs`
  ADD CONSTRAINT `tbkrs_ibfk_1` FOREIGN KEY (`nim`) REFERENCES `tbmahasiswa` (`nim`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `tbkrs_ibfk_2` FOREIGN KEY (`kode_mk`) REFERENCES `tbmatakuliah` (`kode_mk`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `tbkrs_ibfk_3` FOREIGN KEY (`nuptk`) REFERENCES `tbdosen` (`nuptk`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `tbnilai`
--
ALTER TABLE `tbnilai`
  ADD CONSTRAINT `tbnilai_ibfk_1` FOREIGN KEY (`id_krs`) REFERENCES `tbkrs` (`id_krs`) ON DELETE CASCADE ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
