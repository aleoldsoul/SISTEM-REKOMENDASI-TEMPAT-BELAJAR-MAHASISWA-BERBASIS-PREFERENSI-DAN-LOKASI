# SISTEM-REKOMENDASI-TEMPAT-BELAJAR-MAHASISWA-BERBASIS-PREFERENSI-DAN-LOKASI
membikin suatu program untuk pencarian sistem rekomendasi tempat belajar mahasiswa berbasis prefrensi dan lokasi di sekitar tembalang

## Deployment

Aplikasi ini dapat dihosting pada layanan web seperti Railway, Render, atau Heroku agar dapat diakses terus-menerus tanpa perlu menjalankan `python3 app.py` secara manual.

### File pendukung deployment
- `Procfile` untuk menjalankan aplikasi dengan `gunicorn`
- `runtime.txt` untuk menetapkan versi Python
- `requirements.txt` sudah menyertakan `gunicorn`

### Langkah cepat
1. Push repository ini ke GitHub.
2. Buat project baru di Railway/Render/Heroku.
3. Atur repository GitHub dan pilih branch `main`.
4. Gunakan perintah start:
   - `gunicorn app:app`
5. Build command otomatis biasanya:
   - `pip install -r requirements.txt`

### Jalankan secara lokal
```bash
pip install -r requirements.txt
gunicorn app:app
```

Setelah deploy, halaman utama akan langsung bisa dibuka dari URL layanan hosting tanpa perlu menjalankan program di komputer Anda.
