"""Soal Praktik 2 - Pengelola Nilai Mahasiswa dengan CSV.

Program menyimpan nama mahasiswa dan nilai 3 mata kuliah ke berkas
nilai.csv memakai modul csv. Berkas lalu dibaca kembali untuk
menghitung rata-rata tiap mahasiswa dan mencari nilai tertinggi.

Jalankan: python soal_2_pengelola_nilai_csv.py
"""

import csv
from pathlib import Path

# Berkas CSV selalu berada di folder yang sama dengan program ini.
BERKAS_NILAI = Path(__file__).with_name("nilai.csv")
MATA_KULIAH = ["Pemrograman Python", "Basis Data", "Sistem Operasi"]


# Menyimpan daftar nilai mahasiswa ke berkas CSV.
def simpan_nilai(data_mahasiswa):
    # newline="" mencegah baris kosong tambahan pada Windows.
    with open(BERKAS_NILAI, "w", newline="", encoding="utf-8") as berkas:
        penulis = csv.writer(berkas)
        penulis.writerow(["nama"] + MATA_KULIAH)
        penulis.writerows(data_mahasiswa)


# Membaca kembali berkas CSV menjadi daftar dictionary.
def baca_nilai():
    with open(BERKAS_NILAI, "r", newline="", encoding="utf-8") as berkas:
        pembaca = csv.DictReader(berkas)
        return list(pembaca)


# Menghitung rata-rata 3 nilai mata kuliah satu mahasiswa.
def hitung_rata_rata(baris):
    total = sum(float(baris[mk]) for mk in MATA_KULIAH)
    return total / len(MATA_KULIAH)


# Mencari nilai tertinggi dari semua mahasiswa dan mata kuliah.
def cari_nilai_tertinggi(data):
    tertinggi = None
    for baris in data:
        for mk in MATA_KULIAH:
            nilai = float(baris[mk])
            if tertinggi is None or nilai > tertinggi[2]:
                tertinggi = (baris["nama"], mk, nilai)
    return tertinggi


# Titik masuk program: simpan, baca kembali, lalu analisis.
def main():
    data_awal = [
        ["Andi Pratama", 85, 78, 90],
        ["Budi Santoso", 70, 82, 75],
        ["Dewi Anggraini", 92, 88, 95],
        ["Fitri Rahmawati", 80, 85, 79],
        ["Gilang Ramadhan", 65, 72, 68],
    ]
    simpan_nilai(data_awal)
    print(f"Data {len(data_awal)} mahasiswa disimpan ke nilai.csv")

    data = baca_nilai()
    print("\n=== Rata-rata Nilai Tiap Mahasiswa ===")
    for baris in data:
        rata_rata = hitung_rata_rata(baris)
        print(f"{baris['nama']:<18} rata-rata: {rata_rata:.2f}")

    nama, mata_kuliah, nilai = cari_nilai_tertinggi(data)
    print("\n=== Nilai Tertinggi ===")
    print(f"{nama} - {mata_kuliah}: {nilai:.0f}")


if __name__ == "__main__":
    main()
