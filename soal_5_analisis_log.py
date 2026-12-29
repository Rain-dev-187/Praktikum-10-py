"""Soal Praktik 5 - Penganalisis Log Server.

Program membaca berkas server.log, menghitung jumlah baris berlevel
ERROR, WARNING, dan INFO, lalu menulis ringkasannya ke ringkasan.txt.
Bila server.log belum ada, program membuat contoh log lebih dulu.

Jalankan: python soal_5_analisis_log.py
"""

from pathlib import Path

# Berkas log dan ringkasan berada di folder yang sama dengan program.
FOLDER = Path(__file__).parent
BERKAS_LOG = FOLDER / "server.log"
BERKAS_RINGKASAN = FOLDER / "ringkasan.txt"
LEVEL_LIST = ["ERROR", "WARNING", "INFO"]


# Membuat contoh server.log bila berkasnya belum ada.
def buat_contoh_log():
    baris_contoh = [
        "2026-12-15 08:00:01 INFO Server dimulai pada port 8000",
        "2026-12-15 08:01:12 INFO Pengguna admin berhasil masuk",
        "2026-12-15 08:05:40 WARNING Penggunaan memori mencapai 80%",
        "2026-12-15 08:10:03 INFO Permintaan GET /dashboard berhasil",
        "2026-12-15 08:12:55 ERROR Koneksi database terputus",
        "2026-12-15 08:13:20 INFO Koneksi database tersambung kembali",
        "2026-12-15 08:20:31 WARNING Disk hampir penuh, tersisa 10%",
        "2026-12-15 08:25:47 ERROR Gagal mengirim email notifikasi",
        "2026-12-15 08:30:02 INFO Pencadangan data selesai",
        "2026-12-15 08:35:19 ERROR Halaman /laporan tidak ditemukan",
        "2026-12-15 08:40:44 INFO Pengguna admin keluar",
        "2026-12-15 08:45:10 WARNING Waktu respons melambat di atas 2 detik",
    ]
    BERKAS_LOG.write_text("\n".join(baris_contoh) + "\n", encoding="utf-8")
    print("Berkas server.log contoh dibuat.")


# Menghitung jumlah baris untuk tiap level log.
def hitung_level():
    jumlah = {level: 0 for level in LEVEL_LIST}
    total_baris = 0
    # Baca baris demi baris agar hemat memori untuk log besar.
    with open(BERKAS_LOG, "r", encoding="utf-8") as berkas:
        for baris in berkas:
            total_baris += 1
            for level in LEVEL_LIST:
                if level in baris:
                    jumlah[level] += 1
                    break
    return jumlah, total_baris


# Menulis hasil hitungan ke ringkasan.txt dan menampilkannya.
def tulis_ringkasan(jumlah, total_baris):
    baris_ringkasan = [
        "Ringkasan Log Server",
        "====================",
        f"Total baris : {total_baris}",
        f"ERROR       : {jumlah['ERROR']}",
        f"WARNING     : {jumlah['WARNING']}",
        f"INFO        : {jumlah['INFO']}",
    ]
    isi = "\n".join(baris_ringkasan) + "\n"
    BERKAS_RINGKASAN.write_text(isi, encoding="utf-8")
    print("\n" + isi)
    print("Ringkasan ditulis ke ringkasan.txt")


# Titik masuk program: siapkan log, hitung, lalu tulis ringkasan.
def main():
    if not BERKAS_LOG.exists():
        buat_contoh_log()
    jumlah, total_baris = hitung_level()
    tulis_ringkasan(jumlah, total_baris)


if __name__ == "__main__":
    main()
