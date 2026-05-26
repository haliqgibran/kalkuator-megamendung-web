# Panduan Deploy Mega Mendung

Identitas mahasiswa: **Moch Haliq Gibran**.

File ini berisi panduan deploy Mega Mendung ke hosting Python seperti Render, Railway, VPS, atau hosting lain yang mendukung Flask dan Gunicorn.

## 1. Persiapan Repository GitHub

Pastikan file berikut sudah ada di repository:

```text
app.py
requirements.txt
Procfile
templates/index.html
static/css/style.css
static/js/script.js
README.md
.gitignore
```

Pastikan `venv/` tidak ikut terupload.

## 2. Push ke GitHub

```bash
git init
git add .
git commit -m "Initial project setup"
git branch -M main
git remote add origin https://github.com/USERNAME/Mega-Mendung.git
git push -u origin main
```

Jika repository sudah pernah dibuat, gunakan:

```bash
git add .
git commit -m "Finalize Mega Mendung Flask calculator project"
git push
```

## 3. Deploy ke Render

1. Buka Render.
2. Pilih **New Web Service**.
3. Hubungkan akun GitHub.
4. Pilih repository `Mega-Mendung`.
5. Isi konfigurasi:
   - Runtime: Python
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
6. Deploy.
7. Setelah deploy selesai, buka URL yang diberikan Render.

## 4. Deploy ke Railway

1. Buka Railway.
2. Buat project baru dari GitHub repository.
3. Pilih repository `Mega-Mendung`.
4. Railway akan membaca `requirements.txt`.
5. Atur start command jika diperlukan:

```bash
gunicorn app:app
```

6. Generate domain dari Railway atau hubungkan domain sendiri.

## 5. Deploy ke VPS

Contoh langkah di server Linux:

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip nginx -y
git clone https://github.com/USERNAME/Mega-Mendung.git
cd Mega_Mendung
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
gunicorn --bind 0.0.0.0:8000 app:app
```

Untuk produksi, gunakan systemd dan Nginx reverse proxy.

## 6. Menghubungkan Domain .my.id

Langkah umum:

1. Beli atau siapkan domain `.my.id`.
2. Buka panel DNS domain.
3. Jika deploy di Render/Railway, tambahkan custom domain pada dashboard hosting.
4. Buat record DNS sesuai instruksi hosting:
   - `CNAME` untuk subdomain seperti `mega-mendung.namadomain.my.id`
   - `A record` jika hosting memberi IP server
5. Tunggu propagasi DNS.
6. Pastikan HTTPS aktif.

## 7. Environment Variable Opsional

Untuk produksi, tambahkan environment variable:

```text
SECRET_KEY=isi-dengan-random-secret-key
```

Aplikasi tetap dapat berjalan tanpa environment variable, tetapi `SECRET_KEY` khusus lebih aman untuk session Flask.

## 8. Checklist Setelah Deploy

- Website live dapat dibuka.
- Semua form dapat menghitung.
- History muncul setelah perhitungan.
- Dark/light mode berfungsi.
- Tampilan mobile rapi.
- Link website live sudah dimasukkan ke README dan laporan.
