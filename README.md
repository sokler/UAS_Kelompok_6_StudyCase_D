# UAS AKSO - Studi Kasus D
## Analisis Urutan Akses Data dan Cache Memory

### 1. Deskripsi Proyek

Proyek ini merupakan eksperimen untuk menganalisis pengaruh pola akses data terhadap waktu eksekusi program dalam proses penjumlahan matriks.

Eksperimen membandingkan dua metode, yaitu:
- **Python Loop:** Menggunakan perulangan untuk menjumlahkan elemen matriks.
- **NumPy:** Menggunakan fungsi NumPy untuk melakukan operasi penjumlahan matriks.

Setiap metode diuji menggunakan dua pola akses data:
- **Akses Baris:** Membaca data berdasarkan urutan baris.
- **Akses Kolom:** Membaca data berdasarkan urutan kolom.

Hasil pengujian digunakan untuk membandingkan waktu eksekusi dan memahami hubungannya dengan cache memory serta spatial locality.

### 2. Struktur Folder

```text
UAS_Kelompok_6_StudiKasus_D/
│
├── buat_data.py
├── data.csv
├── eksperimen_loop.py
├── eksperimen_numpy.py
├── eksperimen_googlecollab.ipynb
├── Notebook_Eksperimen_AKSO_Studi_Kasus_D.ipynb
├── Dockerfile
├── requirements.txt
│
├── hasil_eksperimen_loop/
│   ├── grafik_perbandingan_loop.png
│   └── tabel_hasil_loop.csv
│
└── hasil_eksperimen_numpy/
    ├── grafik_perbandingan_numpy.png
    └── tabel_hasil_numpy.csv
```

### 3. Persyaratan

Sebelum menjalankan program, pastikan perangkat sudah memiliki:
- Python 3.12 atau versi yang kompatibel.
- NumPy.
- Pandas.
- Matplotlib.
- Jupyter Notebook atau Visual Studio Code.
- Docker (opsional).

### 4. Instalasi

**Langkah 1.** Clone atau unduh repository proyek.

**Langkah 2.** Buka folder proyek melalui terminal.

**Langkah 3.** Instal library yang diperlukan:

```bash
pip install -r requirements.txt
```

### 5. Cara Menjalankan Program

**A. Membuat Data**

Untuk membuat data matriks, jalankan:

```bash
python buat_data.py
```

Program akan menghasilkan file `data.csv` yang digunakan dalam eksperimen.

**B. Menjalankan Python Loop**

```bash
python eksperimen_loop.py
```

Program akan menjalankan pengujian akses baris dan kolom menggunakan Python Loop.

**C. Menjalankan NumPy**

```bash
python eksperimen_numpy.py
```

Program akan menjalankan pengujian akses baris dan kolom menggunakan NumPy.

**D. Menjalankan Notebook**

Buka file berikut menggunakan Jupyter Notebook atau Visual Studio Code:

- `Notebook_Eksperimen_AKSO_Studi_Kasus_D.ipynb`
- `eksperimen_googlecollab.ipynb`

Jalankan seluruh cell untuk melihat proses eksperimen, tabel hasil, grafik, dan analisis.

### 6. Menjalankan dengan Docker

Docker digunakan agar lingkungan eksperimen dapat dijalankan secara lebih konsisten pada perangkat lain.

**Membangun image Docker:**

```bash
docker build -t eksperimen-akso .
```

**Menjalankan eksperimen NumPy:**

```bash
docker run --rm eksperimen-akso
```

**Menjalankan eksperimen Python Loop:**

```bash
docker run --rm eksperimen-akso python eksperimen_loop.py
```

### 7. Hasil Eksperimen

Hasil eksperimen disimpan dalam dua folder:

- `hasil_eksperimen_loop/`: Berisi tabel dan grafik hasil pengujian Python Loop.
- `hasil_eksperimen_numpy/`: Berisi tabel dan grafik hasil pengujian NumPy.

File CSV digunakan untuk menyimpan hasil pengukuran waktu eksekusi, sedangkan file PNG digunakan untuk menampilkan grafik perbandingan.

### 8. Tujuan Eksperimen

Melalui eksperimen ini, diharapkan dapat diketahui:
1. Perbedaan waktu eksekusi Python Loop dan NumPy.
2. Pengaruh akses baris dan kolom terhadap waktu eksekusi.
3. Perbedaan hasil pengujian pada perangkat yang berbeda.
4. Hubungan pola akses data dengan cache memory dan spatial locality.

### 9. Anggota Kelompok

**Kelompok 6**

Mata Kuliah: Arsitektur Komputer dan Sistem Operasi

Studi Kasus: D - Urutan Akses Data dan Cache

Nama anggota:
1. Muhammad Bachrelvi
2. Cindy Laora
3. Zikra Rabiuldeni

---

**Catatan:** Hasil eksperimen dapat berbeda tergantung spesifikasi perangkat, sistem operasi, dan kondisi runtime yang digunakan.
