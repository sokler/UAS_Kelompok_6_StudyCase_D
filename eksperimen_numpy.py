import csv
import time
import platform
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # Agar grafik bisa disimpan tanpa membuka jendela
import matplotlib.pyplot as plt


JUMLAH_PERCOBAAN = 3
FOLDER_HASIL = Path("hasil_eksperimen_numpy")
FILE_DATA = Path(__file__).resolve().parent / "data.csv"


if not FILE_DATA.exists():
    raise FileNotFoundError(
        f"File {FILE_DATA.name} tidak ditemukan. "
        "Pastikan data.csv berada satu folder dengan eksperimen_numpy.py."
    )

try:
    matriks = np.loadtxt(FILE_DATA, delimiter=",", dtype=np.float64)
except ValueError as error:
    raise ValueError("Isi data.csv harus berupa angka dan dipisahkan dengan koma.") from error

if matriks.ndim != 2 or matriks.size == 0:
    raise ValueError("data.csv kosong atau tidak membentuk matriks dua dimensi.")

jumlah_baris, jumlah_kolom = matriks.shape

# ============================================================
# FUNGSI EKSPERIMEN NUMPY
# ============================================================
def jumlah_per_baris(data):
    # Jumlahkan setiap baris, lalu jumlahkan seluruh hasilnya.
    return np.sum(data, axis=1).sum()


def jumlah_per_kolom(data):
    # Jumlahkan setiap kolom, lalu jumlahkan seluruh hasilnya.
    return np.sum(data, axis=0).sum()

print("=== EKSPERIMEN NUMPY ===")
print("Hostname:", platform.node())
print("Tanggal:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
print("Versi NumPy:", np.__version__)
print(f"Ukuran matriks: {jumlah_baris} x {jumlah_kolom}")
print(f"Jumlah elemen: {matriks.size:,}")
print(f"Jumlah pengulangan: {JUMLAH_PERCOBAAN}")

hasil_pengukuran = []
hasil_akhir = {}

metode = {
    "Akses Baris": jumlah_per_baris,
    "Akses Kolom": jumlah_per_kolom,
}

for nama_metode, fungsi in metode.items():
    daftar_waktu = []
    hasil_terakhir = None

    for percobaan in range(JUMLAH_PERCOBAAN):
        mulai = time.perf_counter()
        hasil_terakhir = fungsi(matriks)
        selesai = time.perf_counter()

        durasi = selesai - mulai
        daftar_waktu.append(durasi)
        hasil_pengukuran.append({
            "Metode": nama_metode,
            "Percobaan": percobaan + 1,
            "Waktu (detik)": durasi,
        })
        print(f"{nama_metode} - Percobaan {percobaan + 1}: {durasi:.6f} detik")

    rata_rata = sum(daftar_waktu) / len(daftar_waktu)
    hasil_akhir[nama_metode] = {
        "Waktu Percobaan 1": daftar_waktu[0],
        "Waktu Percobaan 2": daftar_waktu[1],
        "Waktu Percobaan 3": daftar_waktu[2],
        "Rata-rata (detik)": rata_rata,
        "Total Hasil": hasil_terakhir,
    }
    print(f"Rata-rata {nama_metode}: {rata_rata:.6f} detik\n")


# ============================================================
# MENYIMPAN HASIL EKSPERIMEN
# ============================================================

# Membuat folder hasil di lokasi yang sama dengan file Python
FOLDER_HASIL = Path(__file__).resolve().parent / "hasil_eksperimen_numpy"
FOLDER_HASIL.mkdir(parents=True, exist_ok=True)

# Mengubah hasil pengukuran menjadi tabel
tabel_hasil = pd.DataFrame([
    {
        "Metode": nama_metode,
        "Waktu Percobaan 1": data["Waktu Percobaan 1"],
        "Waktu Percobaan 2": data["Waktu Percobaan 2"],
        "Waktu Percobaan 3": data["Waktu Percobaan 3"],
        "Rata-rata (detik)": data["Rata-rata (detik)"],
        "Total Hasil": data["Total Hasil"],
    }
    for nama_metode, data in hasil_akhir.items()
])

# Menyimpan tabel ke CSV
FILE_CSV = FOLDER_HASIL / "tabel_hasil_numpy.csv"
tabel_hasil.to_csv(FILE_CSV, index=False)

# ============================================================
# MEMBUAT GRAFIK PERBANDINGAN
# ============================================================

plt.figure(figsize=(8, 5))

plt.bar(
    tabel_hasil["Metode"],
    tabel_hasil["Rata-rata (detik)"]
)

plt.title("Perbandingan Waktu Eksekusi NumPy")
plt.xlabel("Metode Akses")
plt.ylabel("Waktu Rata-rata (detik)")
plt.tight_layout()

# Menyimpan grafik ke PNG
FILE_GRAFIK = FOLDER_HASIL / "grafik_perbandingan_numpy.png"
plt.savefig(FILE_GRAFIK, dpi=300)
plt.close()

