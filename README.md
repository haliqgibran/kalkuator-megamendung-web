# Mega Mendung Smart Calculator

Mega Mendung adalah aplikasi web kalkulator canggih berbasis **Python Flask** dengan tema visual Mega Mendung bernuansa biru khas batik Mega Mendung. Aplikasi ini dibuat untuk tugas mata kuliah **Pengantar Pemrograman** dengan fokus pada fungsi perhitungan yang benar, tampilan modern, validasi input, dark/light mode, rumus, langkah-langkah perhitungan, dan riwayat/history.

## Tagline

**Mega Mendung Smart Calculator**

## Tema Project

Tema Mega Mendung terinspirasi dari motif awan batik Mega Mendung. Elemen visual dibuat original menggunakan CSS/SVG sederhana, bukan menyalin gambar batik tertentu. Palet warna utama menggunakan biru tua, biru muda, cyan, putih, dan abu-abu terang agar tampilan tetap modern, rapi, dan mudah dibaca.

## Fitur Utama

### 1. Operasi Aritmatika

- Penjumlahan `+`
- Pengurangan `-`
- Perkalian `×`
- Pembagian `÷`
- Pangkat
- Akar kuadrat
- Modulus `%`
- Floor division `//`

Validasi tersedia untuk pembagian nol, modulus nol, floor division nol, dan akar bilangan negatif.

### 2. Operator Logika

- AND
- OR
- NOT
- XOR
- NAND
- NOR

Input logika mendukung `True/False` dan `1/0`. Hasil menampilkan ekspresi logika dan langkah evaluasi.

### 3. Transformasi Bilangan

#### Konversi Basis Bilangan

- Decimal
- Binary
- Octal
- Hexadecimal

Semua basis dapat saling dikonversi. Input tidak valid, misalnya `102` sebagai Binary, akan ditolak dengan pesan error.

#### Konversi Suhu

- Celcius
- Fahrenheit
- Kelvin
- Reamur

Setiap konversi menampilkan rumus dan langkah perhitungan.

#### Konversi Mata Uang

Rate statis yang digunakan:

- 1 USD = 15500 IDR
- 1 EUR = 16800 IDR
- 1 SGD = 11500 IDR
- 1 JPY = 105 IDR
- 1 MYR = 3300 IDR

Nominal negatif akan ditolak.

### 4. Bonus

- Faktorial
- Fibonacci

Input wajib bilangan bulat non-negatif dan dibatasi maksimal 100 agar aplikasi tetap responsif.

## Fitur UI/UX

- Dashboard modern dengan sidebar kiri
- Card kalkulator di tengah
- Panel history di kanan
- Responsive/mobile friendly
- Dark mode dan light mode
- Preferensi tema tersimpan di `localStorage`
- Background motif Mega Mendung original berbasis CSS/SVG
- Card hasil berisi hasil akhir, rumus, dan langkah-langkah
- History aktif untuk semua kategori perhitungan

## Teknologi yang Digunakan

- Python
- Flask
- Jinja2
- HTML
- CSS
- JavaScript
- Bootstrap 5
- Gunicorn untuk deployment

## Struktur Folder

```text
Mega_Mendung/
├── app.py
├── requirements.txt
├── Procfile
├── README.md
├── DEPLOY_GUIDE.md
├── REPORT_TEMPLATE.md
├── VIDEO_SCRIPT.md
├── CHECKLIST_SUBMISSION.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

## Cara Instalasi dan Menjalankan Lokal di Windows

Jalankan perintah berikut dari folder tempat project disimpan:

```bat
python -m venv venv && venv\Scripts\activate && pip install -r requirements.txt && python app.py
```

Jika memakai `py launcher`:

```bat
py -m venv venv && venv\Scripts\activate && pip install -r requirements.txt && py app.py
```

Buka aplikasi di browser:

```text
http://127.0.0.1:5000
```

atau

```text
http://localhost:5000
```

## Cara Menjalankan Tanpa Virtual Environment

```bat
pip install -r requirements.txt && python app.py
```

## Deployment

Project sudah menyiapkan file berikut untuk deployment:

- `requirements.txt`
- `Procfile`
- `gunicorn`

Start command:

```bash
gunicorn app:app
```

Panduan lengkap tersedia di file `DEPLOY_GUIDE.md`.

## Screenshot Aplikasi

Tambahkan screenshot setelah aplikasi dijalankan:

```text
/static atau docs/screenshots/screenshot-home.png
/static atau docs/screenshots/screenshot-calculator.png
```

Placeholder screenshot laporan:

- Screenshot beranda: `[ISI SCREENSHOT BERANDA]`
- Screenshot fitur aritmatika: `[ISI SCREENSHOT ARITMATIKA]`
- Screenshot dark mode: `[ISI SCREENSHOT DARK MODE]`
- Screenshot tampilan mobile: `[ISI SCREENSHOT RESPONSIF]`

## Link Project

Isi setelah tersedia:

- GitHub Repository: `[ISI LINK GITHUB PUBLIC]`
- Website Live: `[ISI LINK DOMAIN .my.id]`
- Video Demo YouTube: `[ISI LINK VIDEO YOUTUBE]`

## Identitas Mahasiswa

Isi bagian ini sebelum dikumpulkan:

- Nama: Moch Haliq Gibran
- NIM: `[ISI NIM]`
- Kelas: `[ISI KELAS]`
- Mata Kuliah: Pengantar Pemrograman
- Dosen Pengampu: `[ISI NAMA DOSEN]`

## Catatan Validasi

Aplikasi sudah menangani validasi berikut:

- Pembagian dengan nol
- Modulus dengan nol
- Floor division dengan nol
- Akar bilangan negatif
- Input basis bilangan tidak valid
- Nilai suhu di bawah nol mutlak
- Nominal mata uang negatif
- Input faktorial/Fibonacci desimal atau negatif
- Input faktorial/Fibonacci terlalu besar

## Panduan Git Singkat

```bash
git init
git add .
git commit -m "Initial project setup"
git branch -M main
git remote add origin https://github.com/USERNAME/Mega-Mendung.git
git push -u origin main
```

Pastikan folder `venv/` tidak ikut masuk GitHub karena sudah dimasukkan ke `.gitignore`.


## Catatan Revisi Terbaru

- Nama mahasiswa diperbaiki menjadi **Moch Haliq Gibran**.
- Menu data diri dan seluruh tampilan foto data diri dihapus sesuai instruksi.
- Logo/kategori dari file yang diberikan pengguna ditambahkan pada navigasi dan kartu fitur.
- Penamaan project sudah konsisten menggunakan **Mega Mendung**.
