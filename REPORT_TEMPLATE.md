# Laporan Tugas Pengantar Pemrograman

## Judul Project

**Mega Mendung Smart Calculator**

## Identitas Mahasiswa

- Nama: Moch Haliq Gibran
- NIM: `[ISI NIM]`
- Kelas: `[ISI KELAS]`
- Mata Kuliah: Pengantar Pemrograman
- Dosen Pengampu: `[ISI NAMA DOSEN]`

## 1. Latar Belakang

Perkembangan aplikasi berbasis web membuat proses perhitungan dapat dilakukan secara lebih interaktif, cepat, dan mudah diakses. Kalkulator tidak hanya dapat digunakan untuk operasi aritmatika sederhana, tetapi juga dapat dikembangkan menjadi kalkulator canggih yang mendukung operator logika, konversi basis bilangan, konversi suhu, konversi mata uang, serta fitur tambahan seperti faktorial dan Fibonacci.

Project Mega Mendung dibuat sebagai implementasi materi Pengantar Pemrograman menggunakan Python Flask. Aplikasi ini juga mengangkat tema Mega Mendung sebagai elemen visual budaya Indonesia agar tampilan aplikasi memiliki karakter yang khas, modern, dan tetap mudah digunakan.

## 2. Tujuan

Tujuan pembuatan aplikasi ini adalah:

1. Membuat aplikasi web kalkulator canggih menggunakan Python Flask.
2. Menerapkan HTML, CSS, JavaScript, Bootstrap 5, dan Jinja2 dalam satu project.
3. Menyediakan fitur aritmatika, logika, dan transformasi bilangan sesuai instruksi tugas.
4. Menampilkan hasil akhir, rumus, dan langkah-langkah perhitungan.
5. Menyediakan history perhitungan agar pengguna dapat melihat riwayat penggunaan.
6. Membuat antarmuka modern, responsif, dan memiliki dark/light mode.

## 3. Tema Project Mega Mendung

Mega Mendung menggunakan tema visual Mega Mendung bernuansa budaya Indonesia. Tema diterapkan melalui warna biru tua, biru muda, putih, cyan, serta motif awan sederhana berbasis CSS/SVG. Motif dibuat sebagai ornamen background dan aksen card agar tidak mengganggu keterbacaan teks.

## 4. Fitur Aplikasi

### 4.1 Operasi Aritmatika

Fitur aritmatika terdiri dari:

- Penjumlahan
- Pengurangan
- Perkalian
- Pembagian
- Pangkat
- Akar kuadrat
- Modulus
- Floor division

Validasi yang diterapkan:

- Pembagian dengan nol ditolak.
- Modulus dengan nol ditolak.
- Floor division dengan nol ditolak.
- Akar bilangan negatif ditolak.

### 4.2 Operator Logika

Operator logika yang tersedia:

- AND
- OR
- NOT
- XOR
- NAND
- NOR

Input dapat berupa `True/False` atau `1/0`.

### 4.3 Transformasi Bilangan

Transformasi bilangan meliputi:

- Konversi basis bilangan Decimal, Binary, Octal, Hexadecimal.
- Konversi suhu Celcius, Fahrenheit, Kelvin, Reamur.
- Konversi mata uang IDR, USD, EUR, SGD, JPY, dan MYR menggunakan rate statis.

### 4.4 Bonus

Fitur bonus:

- Faktorial
- Fibonacci

Input dibatasi pada bilangan bulat non-negatif maksimal 100.

## 5. Teknologi yang Digunakan

- Python sebagai bahasa backend.
- Flask sebagai framework web.
- Jinja2 sebagai template engine.
- HTML untuk struktur halaman.
- CSS untuk desain tampilan.
- JavaScript untuk interaksi UI, dark/light mode, dan request perhitungan.
- Bootstrap 5 untuk dukungan tampilan responsif.
- Gunicorn untuk deployment.

## 6. Rancangan UI/UX

Rancangan UI menggunakan konsep modern dashboard:

- Sidebar kiri berisi brand Mega Mendung dan menu kategori.
- Area tengah berisi card kalkulator dan hasil perhitungan.
- Panel kanan berisi history perhitungan.
- Pada mobile, sidebar dapat dibuka melalui tombol menu dan history turun ke bawah.
- Dark/light mode dapat diubah melalui tombol toggle.

## 7. Alur Kerja Aplikasi

1. Pengguna memilih kategori kalkulator dari sidebar.
2. Pengguna mengisi input pada form.
3. JavaScript mengirim data ke route `/calculate` menggunakan Fetch API.
4. Flask memproses data sesuai kategori.
5. Flask melakukan validasi input.
6. Jika valid, Flask mengembalikan hasil akhir, rumus, langkah-langkah, dan history.
7. JavaScript menampilkan hasil pada card hasil dan memperbarui history.
8. Jika input salah, aplikasi menampilkan pesan error tanpa crash.

## 8. Penjelasan Kode Utama

### 8.1 `app.py`

File `app.py` berisi konfigurasi Flask, route utama, route API perhitungan, fungsi validasi, dan semua logika kalkulator. Route `/calculate` menerima data JSON, lalu mengarahkan proses ke fungsi sesuai kategori seperti `calculate_arithmetic`, `calculate_logic`, `calculate_base`, `calculate_temperature`, `calculate_currency`, dan `calculate_bonus`.

### 8.2 `templates/index.html`

File ini merupakan template Jinja2 yang membentuk struktur halaman utama. Di dalamnya terdapat sidebar, section beranda, form setiap kategori kalkulator, card hasil, dan panel history.

### 8.3 `static/css/style.css`

File CSS mengatur tema visual Mega Mendung, termasuk warna light mode, dark mode, layout dashboard, responsive design, card, tombol, form, history, dan motif Mega Mendung original berbasis CSS/SVG.

### 8.4 `static/js/script.js`

File JavaScript mengatur perpindahan tab/section, toggle dark/light mode dengan `localStorage`, pengiriman data form ke Flask, render hasil perhitungan, render error, dan pembaruan history.

## 9. Screenshot Aplikasi

Masukkan screenshot berikut:

1. Screenshot Beranda: `[TEMPEL SCREENSHOT DI SINI]`
2. Screenshot Aritmatika: `[TEMPEL SCREENSHOT DI SINI]`
3. Screenshot Logika: `[TEMPEL SCREENSHOT DI SINI]`
4. Screenshot Basis Bilangan: `[TEMPEL SCREENSHOT DI SINI]`
5. Screenshot Dark Mode: `[TEMPEL SCREENSHOT DI SINI]`
6. Screenshot Mobile/Responsive: `[TEMPEL SCREENSHOT DI SINI]`

## 10. Hasil Pengujian

| No | Fitur | Input | Hasil yang Diharapkan | Status |
|---:|---|---|---|---|
| 1 | Penjumlahan | 10 + 30 | 40 | Berhasil |
| 2 | Pembagian nol | 10 ÷ 0 | Pesan error | Berhasil |
| 3 | Akar negatif | √-9 | Pesan error | Berhasil |
| 4 | AND | True AND False | False | Berhasil |
| 5 | NOT | NOT True | False | Berhasil |
| 6 | Binary ke Decimal | 1010 | 10 | Berhasil |
| 7 | Binary invalid | 102 | Pesan error | Berhasil |
| 8 | Celcius ke Fahrenheit | 100 | 212 Fahrenheit | Berhasil |
| 9 | IDR ke USD | 15500 | 1 USD | Berhasil |
| 10 | Nominal negatif | -1000 | Pesan error | Berhasil |
| 11 | Faktorial | 5 | 120 | Berhasil |
| 12 | Fibonacci | 7 | 13 | Berhasil |
| 13 | Dark/light mode | Toggle mode | Tema berubah | Berhasil |
| 14 | History | Beberapa perhitungan | Riwayat tampil | Berhasil |

## 11. Link Project

- GitHub Repository: `[ISI LINK GITHUB PUBLIC]`
- Website Live: `[ISI LINK DOMAIN .my.id]`
- Video Demo YouTube: `[ISI LINK VIDEO YOUTUBE]`

## 12. Kesimpulan

Mega Mendung berhasil dibuat sebagai aplikasi kalkulator canggih berbasis Python Flask. Aplikasi ini memenuhi fitur utama yang diminta, yaitu operasi aritmatika, operator logika, transformasi bilangan, rumus, langkah-langkah perhitungan, validasi error, history, UI responsif, dan dark/light mode. Selain itu, tema Mega Mendung diterapkan sebagai identitas visual agar aplikasi memiliki nilai budaya dan tampilan yang menarik.
