import random
import csv
import platform
from datetime import datetime

N = int(input("Masukkan 3 digit terakhir NIM ketua: "))

random.seed(N) 

baris = 500
kolom = 500

data = []

for i in range(baris):
    row = []
    for j in range(kolom):
        angka = random.randint(1, 100)
        row.append(angka)
    data.append(row)

with open("data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

print("Data berhasil dibuat!")
print("Ukuran data:", baris, "x", kolom)
print("Hostname laptop:", platform.node())
print("Tanggal:", datetime.now().strftime("%d-%m-%Y"))
print("File tersimpan: data.csv")