# Praktikum Pemrograman Python - Pertemuan 10

## File Processing dan Serialisasi Data

- **Nama:** Ahmad Sahrul F
- **NPM:** 20241320031
- **Kelas:** A1
- **Mata Kuliah:** Pemrograman Python
- **Program Studi:** Sistem Informasi

---

# A. Jawaban Soal Teori

## 1. File Teks dan File Biner

File teks berisi huruf dan angka yang bisa dibaca manusia, contohnya
`.txt`, `.csv`, dan `.json`. File biner berisi data dalam bentuk
byte yang tidak bisa dibaca langsung, contohnya gambar, video, dan
berkas pickle `.pkl`.

File teks dipakai untuk data yang perlu dibaca atau diubah manusia,
seperti catatan, log, dan data tabel sederhana. File biner dipakai
untuk data yang hanya dibaca program, seperti gambar, suara, dan
objek Python yang disimpan dengan pickle.

## 2. Mode File r, w, a, x dan Pernyataan with

- `r` (read): membuka file untuk dibaca. Error jika file tidak ada.
- `w` (write): membuka file untuk ditulis. Isi lama dihapus, dan
  file dibuat baru jika belum ada.
- `a` (append): menambah isi di akhir file tanpa menghapus isi lama.
- `x` (exclusive): membuat file baru untuk ditulis. Error jika file
  sudah ada, jadi isi lama tidak tertimpa.

Pernyataan `with` membuka file dan menutupnya secara otomatis
setelah blok selesai, termasuk jika terjadi error di tengah jalan.
Cara ini lebih aman daripada membuka dan menutup file secara manual.

## 3. Kelebihan dan Kekurangan CSV dibanding JSON

CSV adalah data tabel yang dipisah koma, satu baris untuk satu data.

- Kelebihan CSV: sederhana, ukuran file kecil, dan mudah dibuka di
  Excel. Cocok untuk data tabel yang rata.
- Kekurangan CSV: semua nilai terbaca sebagai teks, tidak bisa
  menyimpan data bersarang (data di dalam data), dan tanda koma di
  dalam teks bisa mengacaukan kolom.

JSON menyimpan data dengan pasangan kunci dan nilai, mirip dictionary.

- Kelebihan JSON: bisa menyimpan data bersarang, tipe data jelas
  (angka, teks, benar/salah), dan mudah dibaca manusia.
- Kekurangan JSON: ukuran file lebih besar dan kurang nyaman untuk
  data tabel besar yang rata.

## 4. Mengapa Pickle Tidak Aman untuk Data Tak Tepercaya

Pickle menyimpan objek Python dalam bentuk biner. Saat berkas pickle
dibaca kembali dengan `pickle.load()`, Python bisa menjalankan kode
yang tersimpan di dalamnya. Jika berkas itu dibuat oleh orang jahat,
kode berbahaya bisa berjalan di komputer kita. Karena itu, pickle
hanya boleh dipakai untuk data buatan sendiri yang tepercaya, bukan
data dari internet atau pihak lain.

## 5. read(), readline(), dan readlines()

- `read()` membaca seluruh isi file menjadi satu teks. Cepat dan
  sederhana, tetapi boros memori jika file sangat besar.
- `readline()` membaca satu baris saja setiap kali dipanggil. Hemat
  memori, cocok untuk memproses file besar baris demi baris.
- `readlines()` membaca semua baris menjadi daftar (list). Praktis
  jika jumlah baris sedikit, tetapi tetap memuat seluruh file ke
  memori seperti `read()`.

Untuk file besar, cara paling hemat memori adalah mengulang file
langsung dengan `for baris in berkas`.

## 6. Serialisasi dan Deserialisasi

Serialisasi adalah mengubah data di dalam program (misalnya
dictionary atau list) menjadi bentuk yang bisa disimpan ke file
atau dikirim ke program lain. Deserialisasi adalah kebalikannya,
yaitu mengubah data dari file kembali menjadi data di program.

Tiga format serialisasi yang umum:

1. JSON: teks, mudah dibaca manusia, dipakai antarprogram dan web.
2. CSV: teks berbentuk tabel, cocok untuk data baris dan kolom.
3. Pickle: biner khusus Python, bisa menyimpan hampir semua objek
   Python, tetapi tidak aman untuk data tak tepercaya.

## 7. Menangani File yang Tidak Ada

File yang tidak ada ditangani dengan `try-except FileNotFoundError`,
lalu program memberi pesan yang jelas atau membuat file baru,
tergantung kebutuhan.

Kita tidak boleh menangkap semua exception (misalnya
`except Exception`) karena error lain yang tidak diduga, seperti
salah ketik nama variabel, akan ikut tertutup. Akibatnya bug sulit
ditemukan. Tangkap hanya error yang memang diperkirakan terjadi.

## 8. Kelebihan pathlib dibanding os.path

`pathlib` memakai objek `Path` sehingga penulisan jalur file lebih
singkat dan mudah dibaca. Contohnya, menggabungkan folder cukup
dengan tanda `/`, seperti `Path("data") / "nilai.csv"`. Modul ini
juga menyediakan cara langsung untuk memeriksa file ada
(`exists()`), membaca teks (`read_text()`), dan mengambil nama atau
ekstensi file. Sebaliknya, `os.path` memakai fungsi terpisah dan
teks biasa sehingga kode lebih panjang.

---

# B. Penjelasan Soal Praktik

## Soal 1 - Program Buku Tamu
File: `soal_1_buku_tamu.py` (menghasilkan `tamu.txt`)

Program meminta nama, institusi, dan pesan, lalu menambahkannya ke
`tamu.txt` dengan mode append (`"a"`) sehingga data lama tidak
hilang. Setelah itu seluruh isi buku tamu ditampilkan dengan nomor
urut. Mode `--demo` memakai data contoh agar hasil run bisa
dibuktikan tanpa mengetik manual.

Jalankan: `python soal_1_buku_tamu.py` atau
`python soal_1_buku_tamu.py --demo`

## Soal 2 - Pengelola Nilai dengan CSV
File: `soal_2_pengelola_nilai_csv.py` (menghasilkan `nilai.csv`)

Data 5 mahasiswa dan nilai 3 mata kuliah disimpan ke `nilai.csv`
dengan modul `csv`, lalu dibaca kembali memakai `csv.DictReader`.
Program menghitung rata-rata tiap mahasiswa dan mencari nilai
tertinggi. Hasil: rata-rata tertinggi Dewi Anggraini 91,67 dan
nilai tertinggi 95 pada mata kuliah Sistem Operasi.

Jalankan: `python soal_2_pengelola_nilai_csv.py`

## Soal 3 - Aplikasi Inventori dengan JSON
File: `soal_3_inventori_json.py` (menghasilkan `inventori.json`)

Data produk (nama, harga, stok) disimpan di `inventori.json`. Menu
yang tersedia: tambah, lihat, cari, ubah stok, dan hapus produk.
Setiap perubahan langsung disimpan kembali ke berkas JSON. Mode
`--demo` mencoba semua menu dengan data contoh: 4 produk
ditambahkan, pencarian "mouse" menemukan 1 produk, stok Headset
Gaming diubah menjadi 15, dan Monitor 24 Inci dihapus sehingga
tersisa 3 produk.

Jalankan: `python soal_3_inventori_json.py` atau
`python soal_3_inventori_json.py --demo`

## Soal 4 - Sistem Konfigurasi dengan Pickle
File: `soal_4_konfigurasi_pickle.py` (menghasilkan `config.pkl`)

Dictionary pengaturan (tema, bahasa, ukuran font, notifikasi,
volume) disimpan ke `config.pkl` dengan `pickle.dump()`, dibaca
kembali dengan `pickle.load()`, diubah temanya menjadi "terang" dan
ukuran font menjadi 16, lalu disimpan dan dibaca lagi untuk
membuktikan perubahan tersimpan.

Jalankan: `python soal_4_konfigurasi_pickle.py`

## Soal 5 - Penganalisis Log Server
File: `soal_5_analisis_log.py` (membaca `server.log`,
menghasilkan `ringkasan.txt`)

Program membaca `server.log` baris demi baris, menghitung jumlah
baris ERROR, WARNING, dan INFO, lalu menulis ringkasannya ke
`ringkasan.txt`. Jika `server.log` belum ada, program membuat
contoh log lebih dulu. Hasil: total 12 baris, terdiri dari 3 ERROR,
3 WARNING, dan 6 INFO.

Jalankan: `python soal_5_analisis_log.py`

---

# Bukti Hasil Run

## Soal Praktik 1
<img width="1280" height="694" alt="bukti_praktikum_soal1" src="https://github.com/user-attachments/assets/4b14120a-720e-42e8-a306-658154a290cf" />


## Soal Praktik 2
<img width="1280" height="419" alt="bukti_praktikum_soal2" src="https://github.com/user-attachments/assets/33626b91-a27a-44e8-8dc5-670212ba688c" />

## Soal Praktik 3
<img width="1280" height="914" alt="bukti_praktikum_soal3" src="https://github.com/user-attachments/assets/6d2d1644-c789-40f8-b686-8e7ea59e01e9" />


## Soal Praktik 4
<img width="1280" height="584" alt="bukti_praktikum_soal4" src="https://github.com/user-attachments/assets/3f47d002-d689-458b-8e98-42071d0306a8" />


## Soal Praktik 5
<img width="1280" height="391" alt="bukti_praktikum_soal5" src="https://github.com/user-attachments/assets/995feea5-156e-43ac-ba8f-47461db42110" />

