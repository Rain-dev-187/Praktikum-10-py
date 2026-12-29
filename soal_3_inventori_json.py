"""Soal Praktik 3 - Aplikasi Inventori dengan JSON.

Data produk (nama, harga, stok) disimpan di berkas inventori.json.
Menu yang tersedia: tambah, lihat, cari, ubah stok, dan hapus produk.
Setiap perubahan langsung disimpan kembali ke berkas JSON.

Jalankan interaktif : python soal_3_inventori_json.py
Jalankan demo       : python soal_3_inventori_json.py --demo
"""

import json
import sys
from pathlib import Path

# Berkas JSON selalu berada di folder yang sama dengan program ini.
BERKAS_INVENTORI = Path(__file__).with_name("inventori.json")


# Memuat daftar produk dari berkas JSON (kosong bila belum ada).
def muat_inventori():
    try:
        with open(BERKAS_INVENTORI, "r", encoding="utf-8") as berkas:
            return json.load(berkas)
    except FileNotFoundError:
        return []


# Menyimpan daftar produk ke berkas JSON dengan indentasi rapi.
def simpan_inventori(produk_list):
    with open(BERKAS_INVENTORI, "w", encoding="utf-8") as berkas:
        json.dump(produk_list, berkas, indent=2, ensure_ascii=False)


# Menambah produk baru lalu menyimpan perubahan ke berkas.
def tambah_produk(produk_list, nama, harga, stok):
    produk_list.append({"nama": nama, "harga": harga, "stok": stok})
    simpan_inventori(produk_list)
    print(f"Produk '{nama}' ditambahkan.")


# Menampilkan seluruh produk dalam inventori.
def lihat_produk(produk_list):
    print("\n=== Daftar Produk ===")
    if not produk_list:
        print("Inventori kosong.")
        return
    for nomor, produk in enumerate(produk_list, start=1):
        print(
            f"{nomor}. {produk['nama']:<15} "
            f"harga Rp{produk['harga']:,}  stok {produk['stok']}"
        )


# Mencari produk berdasarkan nama (tidak peka huruf besar/kecil).
def cari_produk(produk_list, kata_kunci):
    hasil = [
        produk
        for produk in produk_list
        if kata_kunci.lower() in produk["nama"].lower()
    ]
    print(f"\nHasil pencarian '{kata_kunci}': {len(hasil)} produk")
    for produk in hasil:
        print(
            f"- {produk['nama']:<15} "
            f"harga Rp{produk['harga']:,}  stok {produk['stok']}"
        )
    return hasil


# Mengubah stok produk berdasarkan nama, lalu menyimpan perubahan.
def ubah_stok(produk_list, nama, stok_baru):
    for produk in produk_list:
        if produk["nama"].lower() == nama.lower():
            produk["stok"] = stok_baru
            simpan_inventori(produk_list)
            print(f"Stok '{produk['nama']}' diubah menjadi {stok_baru}.")
            return True
    print(f"Produk '{nama}' tidak ditemukan.")
    return False


# Menghapus produk berdasarkan nama, lalu menyimpan perubahan.
def hapus_produk(produk_list, nama):
    for produk in produk_list:
        if produk["nama"].lower() == nama.lower():
            produk_list.remove(produk)
            simpan_inventori(produk_list)
            print(f"Produk '{nama}' dihapus.")
            return True
    print(f"Produk '{nama}' tidak ditemukan.")
    return False


# Menjalankan mode demo: semua menu dicoba dengan data contoh.
def jalankan_demo():
    # Mulai dari inventori kosong supaya hasil demo selalu sama.
    produk_list = []
    simpan_inventori(produk_list)

    print("=== Menu Tambah Produk ===")
    tambah_produk(produk_list, "Mouse Wireless", 150000, 25)
    tambah_produk(produk_list, "Keyboard Mekanik", 450000, 12)
    tambah_produk(produk_list, "Monitor 24 Inci", 1650000, 7)
    tambah_produk(produk_list, "Headset Gaming", 350000, 0)

    lihat_produk(produk_list)

    print("\n=== Menu Cari Produk ===")
    cari_produk(produk_list, "mouse")

    print("\n=== Menu Ubah Stok ===")
    ubah_stok(produk_list, "Headset Gaming", 15)

    print("\n=== Menu Hapus Produk ===")
    hapus_produk(produk_list, "Monitor 24 Inci")

    lihat_produk(produk_list)
    print("\nSemua perubahan tersimpan di inventori.json")


# Menjalankan menu interaktif untuk pengguna.
def jalankan_interaktif():
    produk_list = muat_inventori()
    while True:
        print("\n=== Menu Inventori ===")
        print("1. Tambah produk")
        print("2. Lihat produk")
        print("3. Cari produk")
        print("4. Ubah stok")
        print("5. Hapus produk")
        print("0. Keluar")
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            nama = input("Nama produk : ")
            harga = int(input("Harga (Rp)  : "))
            stok = int(input("Stok        : "))
            tambah_produk(produk_list, nama, harga, stok)
        elif pilihan == "2":
            lihat_produk(produk_list)
        elif pilihan == "3":
            cari_produk(produk_list, input("Kata kunci: "))
        elif pilihan == "4":
            nama = input("Nama produk : ")
            stok = int(input("Stok baru   : "))
            ubah_stok(produk_list, nama, stok)
        elif pilihan == "5":
            hapus_produk(produk_list, input("Nama produk: "))
        elif pilihan == "0":
            print("Sampai jumpa.")
            break
        else:
            print("Pilihan tidak dikenal.")


# Titik masuk program: pilih mode demo atau interaktif.
def main():
    if "--demo" in sys.argv:
        jalankan_demo()
    else:
        jalankan_interaktif()


if __name__ == "__main__":
    main()
