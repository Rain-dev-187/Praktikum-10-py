"""Soal Praktik 4 - Sistem Konfigurasi dengan Pickle.

Dictionary pengaturan aplikasi disimpan ke berkas config.pkl memakai
modul pickle (serialisasi biner), dibaca kembali, diubah satu
pengaturannya, lalu disimpan lagi.

Catatan keamanan: pickle hanya boleh dipakai untuk data buatan
sendiri yang tepercaya, bukan data dari pihak lain.

Jalankan: python soal_4_konfigurasi_pickle.py
"""

import pickle
from pathlib import Path

# Berkas pickle selalu berada di folder yang sama dengan program ini.
BERKAS_CONFIG = Path(__file__).with_name("config.pkl")


# Menyimpan dictionary pengaturan ke berkas pickle (mode "wb").
def simpan_konfigurasi(pengaturan):
    with open(BERKAS_CONFIG, "wb") as berkas:
        pickle.dump(pengaturan, berkas)


# Membaca kembali dictionary pengaturan dari berkas pickle (mode "rb").
def muat_konfigurasi():
    with open(BERKAS_CONFIG, "rb") as berkas:
        return pickle.load(berkas)


# Menampilkan isi pengaturan satu per satu.
def tampilkan_konfigurasi(judul, pengaturan):
    print(f"\n=== {judul} ===")
    for kunci, nilai in pengaturan.items():
        print(f"{kunci:<15}: {nilai}")


# Titik masuk program: simpan, baca, ubah, simpan lagi, baca lagi.
def main():
    pengaturan_awal = {
        "tema": "gelap",
        "bahasa": "id",
        "ukuran_font": 14,
        "notifikasi": True,
        "volume": 80,
    }
    simpan_konfigurasi(pengaturan_awal)
    print("Pengaturan awal disimpan ke config.pkl")

    pengaturan = muat_konfigurasi()
    tampilkan_konfigurasi("Pengaturan Hasil Baca", pengaturan)

    # Ubah satu pengaturan, lalu simpan kembali ke berkas.
    pengaturan["tema"] = "terang"
    pengaturan["ukuran_font"] = 16
    simpan_konfigurasi(pengaturan)
    print("\nPengaturan 'tema' dan 'ukuran_font' diubah, lalu disimpan lagi.")

    pengaturan_baru = muat_konfigurasi()
    tampilkan_konfigurasi("Pengaturan Setelah Diubah", pengaturan_baru)


if __name__ == "__main__":
    main()
