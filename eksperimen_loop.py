import csv
import time
import platform
from datetime import datetime
from pathlib import Path

import pandas as pd
import matplotlib
matplotlib.use("Agg")  # Agar grafik tetap bisa disimpan di terminal/Docker
import matplotlib.pyplot as plt


JUMLAH_PERCOBAAN = 3
FOLDER_HASIL = Path("hasil_eksperimen_loop")
FILE_DATA = Path(__file__).resolve().parent / "data.csv"


if not FILE_DATA.exists():
    raise FileNotFoundError(
        f"File {FILE_DATA.name} tidak ditemukan. "
        "Pastikan data.csv berada satu folder dengan eksperimen_loop.py."
    )

with open(FILE_DATA, "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    data = [[int(angka) for angka in row] for row in reader if row]

if not data:
    raise ValueError("data.csv kosong atau tidak berisi matriks.")

jumlah_baris = len(data)
jumlah_kolom = len(data[0])

if any(len(row) != jumlah_kolom for row in data):
    raise ValueError("Jumlah kolom pada setiap baris data.csv harus sama.")

# ============================================================
# FUNGSI EKSPERIMEN
# ============================================================
def jumlah_per_baris(matriks):
    hasil = []
    for i in range(len(matriks)):
        total = 0
        for j in range(len(matriks[i])):
            total += matriks[i][j]
        hasil.append(total)
    return hasil


def jumlah_per_kolom(matriks):
    hasil = []
    for j in range(len(matriks[0])):
        total = 0
        for i in range(len(matriks)):
            total += matriks[i][j]
        hasil.append(total)
    return hasil

print("=== EKSPERIMEN LOOP PYTHON ===")
print("Hostname:", platform.node())
print("Tanggal:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
print(f"Ukuran matriks: {jumlah_baris} x {jumlah_kolom}")
print(f"Jumlah elemen: {jumlah_baris * jumlah_kolom:,}")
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
        hasil_terakhir = fungsi(data)
        selesai = time.perf_counter()

        durasi = selesai - mulai
        daftar_waktu.append(durasi)
        print(f"{nama_metode} - Percobaan {percobaan + 1}: {durasi:.6f} detik")

    rata_rata = sum(daftar_waktu) / len(daftar_waktu)
    hasil_akhir[nama_metode] = hasil_terakhir

    hasil_pengukuran.append({
        "Hostname": platform.node(),
        "Tanggal": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "Baris": jumlah_baris,
        "Kolom": jumlah_kolom,
        "Jumlah Elemen": jumlah_baris * jumlah_kolom,
        "Metode": nama_metode,
        "Percobaan 1 (detik)": daftar_waktu[0],
        "Percobaan 2 (detik)": daftar_waktu[1],
        "Percobaan 3 (detik)": daftar_waktu[2],
        "Rata-rata (detik)": rata_rata,
    })

total_dari_baris = sum(hasil_akhir["Akses Baris"])
total_dari_kolom = sum(hasil_akhir["Akses Kolom"])

if total_dari_baris != total_dari_kolom:
    raise AssertionError(
        "Total penjumlahan akses baris dan kolom tidak sama! "
        f"Baris={total_dari_baris}, Kolom={total_dari_kolom}"
    )

print(f"Validasi berhasil. Total seluruh elemen: {total_dari_baris}")

# ============================================================
# MEMBUAT TABEL DAN MENYIMPAN CSV
# ============================================================
FOLDER_HASIL.mkdir(exist_ok=True)
df = pd.DataFrame(hasil_pengukuran)
file_csv = FOLDER_HASIL / "tabel_hasil_loop.csv"
df.to_csv(file_csv, index=False, float_format="%.9f", encoding="utf-8-sig")

print("\n=== TABEL HASIL EKSPERIMEN ===")
print(df.to_string(index=False, formatters={
    "Percobaan 1 (detik)": "{:.6f}".format,
    "Percobaan 2 (detik)": "{:.6f}".format,
    "Percobaan 3 (detik)": "{:.6f}".format,
    "Rata-rata (detik)": "{:.6f}".format,
}))

# ============================================================
# MEMBUAT DAN MENYIMPAN GRAFIK
# ============================================================
plt.figure(figsize=(9, 6))

nama_akses = ["Akses Baris", "Akses Kolom"]
rata_waktu = [
    df.loc[df["Metode"] == nama, "Rata-rata (detik)"].iloc[0]
    for nama in nama_akses
]

batang = plt.bar(nama_akses, rata_waktu)
plt.title(f"Perbandingan Waktu Eksekusi Python Loop\nMatriks {jumlah_baris} x {jumlah_kolom}")
plt.xlabel("Pola Akses Data")
plt.ylabel("Waktu Rata-rata (detik)")
plt.grid(axis="y", linestyle="--", alpha=0.4)

for bar in batang:
    tinggi = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        tinggi,
        f"{tinggi:.6f}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()
file_grafik = FOLDER_HASIL / "grafik_perbandingan_loop.png"
plt.savefig(file_grafik, dpi=300, bbox_inches="tight")
plt.close()