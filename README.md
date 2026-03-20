# 🛡️ Zen Security Tool

![Version](https://img.shields.io/badge/Version-1.0.0-crimson?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![Security](https://img.shields.io/badge/Security-Analyzer-green?style=for-the-badge)

**Zen Security Tool** adalah aplikasi desktop berbasis Python yang dirancang untuk menganalisis keamanan password secara mendalam. Menggabungkan algoritma evaluasi kekuatan password dan verifikasi kebocoran data (Data Breach) secara real-time.

---

## 🚀 Fitur Utama

- **[🧠] Strength Analyzer**: Menghitung skor keamanan berdasarkan kompleksitas karakter, panjang, dan pola.
- **[🧪] Leak Checker**: Terintegrasi dengan API *Have I Been Pwned* menggunakan metode *k-Anonymity* (SHA-1 hashing) untuk memastikan password Anda tidak pernah terkirim secara utuh ke internet.
- **[🎨] Cyber-Dark UI**: Antarmuka modern dengan tema *Carbon Black* dan *Crimson Red* untuk pengalaman pengguna yang eksklusif.
- **[🚨] Risk Assessment**: Memberikan edukasi mengenai risiko keamanan jika password yang digunakan terlalu lemah atau sudah bocor.

---

## 🛠️ Instalasi

1. **Clone Repository**
   ```bash
   git clone https://github.com/zen-studi/.git
   cd zen-security

2. Install Library
Pastikan Anda memiliki Python 3.x dan install library pendukung
```bash
pip install requests

3. Install Requirements
Dibutuhkan satu perintah agar tools berjalan lancar
```bash
pip install -r requirements.txt

4. Jalankan Aplikasi
```bash
python zen_security.py

🖥️ Preview Output
Analisis Kekuatan Cek Kebocoran
[📊] Strength Score: 5/5 [🔴] RESULT: COMPROMISED
[🟢] Status: STRONG 

🔒 Keamanan & Privasi
​Alat ini mengutamakan privasi Anda:
​Tidak ada password yang disimpan.
​Transmisi Aman: Hanya 5 karakter pertama dari SHA-1 hash yang dikirim ke API untuk pencarian (k-Anonymity), sehingga password asli tetap berada di perangkat lokal Anda.
​
👤 Creator
​Name: Zen Terlalu Handsomw
​Project: Security Analyzer v1.0 Final
​“Security is not a product, but a process.”
