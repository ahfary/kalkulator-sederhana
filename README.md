# Kalkulator Sederhana (CLI) — Portofolio Biro Riset dan Teknologi 2026/2027

Aplikasi kalkulator interaktif berbasis Command-Line Interface (CLI) yang dibuat menggunakan **Python 3** untuk memenuhi Tugas Portofolio Bidang **Coding** Pendaftaran Staff Ormawa Eksekutif Biro Riset dan Teknologi 2026/2027.

---

## Fitur Utama

- **Operasi Aritmetika Lengkap**:
  - Penjumlahan (`+`)
  - Pengurangan (`-`)
  - Perkalian (`*`)
  - Pembagian (`/`) dengan validasi pembagian oleh nol
  - Modulus / Sisa Bagi (`%`) dengan validasi pembagian oleh nol
  - Perpangkatan (`^`)
  - Akar Kuadrat (`sqrt`) dengan validasi bilangan negatif
- **Menu Interaktif**: Pengguna memilih operasi melalui menu angka (`0–9`) yang berjalan berulang hingga memilih keluar.
- **Riwayat Perhitungan (History)**: Menyimpan seluruh perhitungan dalam satu sesi, lengkap dengan opsi melihat dan menghapus riwayat.
- **Dukungan `ans`**: Memungkinkan pengguna memakai hasil perhitungan terakhir secara langsung untuk operasi berikutnya.
- **Validasi Input & Format Angka Rapi**: Menangani input non-angka secara aman tanpa crash, mendukung koma/titik desimal, serta menampilkan bilangan bulat tanpa `.0`.

---

## Teknologi yang Digunakan

- **Bahasa Pemrograman**: Python 3.10+ (diuji pada Python 3.12)
- **Standard Library**: `math`, `dataclasses`, `typing`, `unittest` (tanpa dependensi eksternal)

---

## Proses Pengerjaan

1. **Perancangan Alur & Fitur**  
   Menentukan kebutuhan minimum tugas (menu operasi, penjumlahan, pengurangan) lalu menambahkan operasi dasar lainnya (perkalian, pembagian, modulus, pangkat, akar kuadrat) serta fitur pendukung seperti riwayat perhitungan dan `ans`.
2. **Implementasi Modular**  
   Memisahkan logika setiap operasi aritmetika ke dalam fungsi tersendiri (`add`, `subtract`, `multiply`, `divide`, `modulo`, `power`, `square_root`) dan memetakannya pada struktur dictionary `BINARY_OPERATIONS` agar kode bersih dan mudah dikembangkan.
3. **Penanganan Error & Validasi Input**  
   Menambahkan validasi untuk pembagian/modulus dengan nol (`ZeroDivisionError`), akar kuadrat bilangan negatif (`ValueError`), dan input bukan angka agar program tetap stabil.
4. **Pengujian (Unit Testing)**  
   Membuat 11 skenario pengujian otomatis pada `test_calculator.py` menggunakan modul `unittest` untuk memastikan seluruh operasi dan kasus ekstrem berjalan sesuai harapan.
5. **Dokumentasi**  
   Menyusun `README.md` serta laporan singkat 2 halaman dalam format PDF di `docs/Dokumentasi_Kalkulator_Sederhana.pdf` yang mencakup bahasa yang digunakan, flowchart alur program, cuplikan kode utama, dan contoh input-output.

---

## Struktur Direktori

```text
kalkulator-sederhana/
├── calculator.py                              # Kode utama aplikasi kalkulator CLI
├── test_calculator.py                         # Unit test (11 skenario pengujian)
├── docs/
│   └── Dokumentasi_Kalkulator_Sederhana.pdf   # Laporan dokumentasi singkat (2 halaman)
├── .gitignore
└── README.md
```

---

## Cara Menjalankan Program

Pastikan Python 3 sudah terpasang di perangkat Anda.

### 1. Menjalankan Aplikasi Kalkulator
```bash
python calculator.py
```

### 2. Menjalankan Unit Test
```bash
python -m unittest -v test_calculator.py
```

---

## Contoh Input & Output

```text
============================================
       KALKULATOR SEDERHANA - RISTEK
============================================
  [1] Penjumlahan (+)
  [2] Pengurangan (-)
  [3] Perkalian (*)
  [4] Pembagian (/)
  [5] Modulus / Sisa Bagi (%)
  [6] Perpangkatan (^)
  [7] Akar Kuadrat (sqrt)
  [8] Lihat Riwayat Perhitungan
  [9] Hapus Riwayat Perhitungan
  [0] Keluar
============================================
Pilih menu (0-9): 1

--- Penjumlahan ---
Masukkan angka pertama : 25
Masukkan angka kedua   : 15

Hasil: 25 + 15 = 40

Pilih menu (0-9): 2

--- Pengurangan ---
Masukkan angka pertama : ans
    -> Menggunakan hasil sebelumnya: 40
Masukkan angka kedua   : 10

Hasil: 40 - 10 = 30

Pilih menu (0-9): 4

--- Pembagian ---
Masukkan angka pertama : 30
Masukkan angka kedua   : 0

[Error] Tidak dapat membagi bilangan dengan nol (0).

Pilih menu (0-9): 8

--- Riwayat Perhitungan ---
  1. 25 + 15 = 40
  2. 40 - 10 = 30
```

---

## Dokumentasi PDF

Laporan dokumentasi singkat (2 halaman) tersedia pada berkas [`docs/Dokumentasi_Kalkulator_Sederhana.pdf`](docs/Dokumentasi_Kalkulator_Sederhana.pdf).
