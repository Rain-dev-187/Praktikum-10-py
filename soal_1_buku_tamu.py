"""Soal Praktik 1 - Program Buku Tamu.

Program meminta nama, institusi, dan pesan dari pengguna, lalu
menambahkannya ke berkas tamu.txt (mode append). Setelah itu seluruh
isi buku tamu ditampilkan kembali.

Jalankan interaktif : python soal_1_buku_tamu.py
Jalankan demo       : python soal_1_buku_tamu.py --demo
"""

import sys
from pathlib import Path

# Berkas buku tamu selalu berada di folder yang sama dengan program ini.
BERKAS_TAMU = Path(__file__).with_name("tamu.txt")


# Menambahkan satu entri tamu ke berkas dengan mode append ("a").
def tambah_tamu(nama, institusi, pesan):
    # Mode "a" menambahkan di akhir berkas tanpa menghapus isi lama.
    with open(BERKAS_TAMU, "a", encoding="utf-8") as berkas:
        berkas.write(f"{nama} | {institusi} | {pesan}\n")


# Membaca dan menampilkan seluruh isi buku tamu.
def tampilkan_tamu():
    print("\n=== Isi Buku Tamu ===")
    # Tangani berkas yang belum ada agar program tidak berhenti error.
    try:
        with open(BERKAS_TAMU, "r", encoding="utf-8") as berkas:
            baris_list = berkas.readlines()
    except FileNotFoundError:
        print("Buku tamu masih kosong.")
        return
    # Tampilkan tiap baris dengan nomor urut.
    for nomor, baris in enumerate(baris_list, start=1):
        print(f"{nomor}. {baris.strip()}")
    print(f"Total tamu tercatat: {len(baris_list)}")


# Menjalankan mode demo dengan data contoh agar bukti run nyata.
def jalankan_demo():
    # Mulai dari berkas kosong supaya hasil demo selalu sama.
    BERKAS_TAMU.write_text("", encoding="utf-8")
    data_contoh = [
        ("Andi Pratama", "UKRI", "Acara seminarnya sangat bermanfaat."),
        ("Budi Santoso", "PT Teknologi Nusantara", "Terima kasih atas undangannya."),
        ("Dewi Anggraini", "Universitas Padjadjaran", "Materi disampaikan dengan jelas."),
    ]
    # Masukkan data contoh satu per satu seperti input pengguna.
    for nama, institusi, pesan in data_contoh:
        print(f"Nama      : {nama}")
        print(f"Institusi : {institusi}")
        print(f"Pesan     : {pesan}")
        tambah_tamu(nama, institusi, pesan)
        print("Data tamu berhasil disimpan.\n")
    tampilkan_tamu()


# Menjalankan mode interaktif dengan input dari pengguna.
def jalankan_interaktif():
    print("=== Buku Tamu ===")
    nama = input("Nama      : ")
    institusi = input("Institusi : ")
    pesan = input("Pesan     : ")
    tambah_tamu(nama, institusi, pesan)
    print("Data tamu berhasil disimpan.")
    tampilkan_tamu()


# Titik masuk program: pilih mode demo atau interaktif.
def main():
    if "--demo" in sys.argv:
        jalankan_demo()
    else:
        jalankan_interaktif()


if __name__ == "__main__":
    main()
