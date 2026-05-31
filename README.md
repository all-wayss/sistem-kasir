# ☕ Sistem Kasir (Point of Sale) - Kedai Kopi Kalcer

Sistem kasir (POS) berbasis desktop ringan yang dirancang untuk operasional kedai kopi berkonsep *vintage kalcer*. Aplikasi ini mengintegrasikan antarmuka grafis (GUI) modern dengan sistem manajemen basis data untuk memfasilitasi transaksi secara *real-time* dan otomatisasi pelaporan bisnis.

## ✨ Fitur Utama
* **Antarmuka Interaktif (GUI):** Desain visual bertema *vintage cream* yang ramah pengguna, memudahkan kasir memilih menu dan melihat daftar pesanan secara langsung.
* **Manajemen Basis Data (CRUD):** Penyimpanan data produk (menu, harga, stok) dan riwayat transaksi menggunakan basis data lokal yang terintegrasi.
* **Kalkulasi & Pembaruan Stok Otomatis:** Sistem secara otomatis menghitung total harga pesanan dan mengurangi stok bahan baku setiap kali transaksi berhasil diproses.
* **Otomatisasi Laporan (Excel):** Fitur ekspor satu klik untuk menghasilkan laporan pendapatan harian dalam format file `.xlsx`.

## 🛠️ Teknologi yang Digunakan
* **Bahasa Pemrograman:** Python 3
* **Antarmuka Pengguna (UI):** `customtkinter`
* **Basis Data:** `sqlite3`
* **Pengolahan & Ekspor Data:** `pandas`, `openpyxl`

## 🚀 Cara Menjalankan Aplikasi

1. **Persiapan Lingkungan (Prerequisites):**
   Pastikan Python sudah terinstal di sistem Anda. Lalu, instal pustaka yang dibutuhkan melalui terminal:
```bash
   pip install customtkinter pandas openpyxl
