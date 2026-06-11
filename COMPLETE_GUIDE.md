# 🎓 SISTEM REKOMENDASI TEMPAT BELAJAR MAHASISWA
## Versi Web - Area Tembalang, Semarang

### Berbasis Preferensi dan Lokasi untuk Mahasiswa UNDIP

---

## 📋 Daftar Isi
1. [Pengenalan](#pengenalan)
2. [Quick Start](#quick-start)
3. [Fitur Utama](#fitur-utama)
4. [Panduan Penggunaan](#panduan-penggunaan)
5. [Teknologi](#teknologi)
6. [Struktur Proyek](#struktur-proyek)
7. [API Dokumentasi](#api-dokumentasi)
8. [Troubleshooting](#troubleshooting)

---

## 🎯 Pengenalan

Sistem Rekomendasi Tempat Belajar Mahasiswa adalah aplikasi web yang dirancang untuk membantu mahasiswa khususnya di area **Tembalang, Semarang** menemukan tempat belajar yang paling sesuai dengan **preferensi dan lokasi mereka**.

Aplikasi ini menggunakan algoritma rekomendasi yang mempertimbangkan berbagai faktor:
- 📍 **Lokasi**: Jarak tempat dari posisi pengguna
- 🔇 **Kebisingan**: Tingkat ketenangan yang diinginkan
- ⚡ **Internet**: Kecepatan koneksi internet
- 💰 **Budget**: Harga yang sesuai
- 🪑 **Kenyamanan**: Kualitas fasilitas
- ✨ **Fasilitas**: Ketersediaan fasilitas spesifik
- ⭐ **Rating**: Penilaian dari pengguna lain

---

## 🚀 Quick Start

### Prasyarat
- Python 3.7+
- pip (Python package manager)

### Instalasi & Menjalankan (Linux/Mac)

```bash
# 1. Navigate ke project directory
cd SISTEM-REKOMENDASI-TEMPAT-BELAJAR-MAHASISWA-BERBASIS-PREFERENSI-DAN-LOKASI

# 2. Install dependencies
pip install -r requirements.txt

# 3. Jalankan aplikasi
python app.py

# 4. Buka browser dan akses
http://localhost:5000
```

### Menjalankan (Windows)

```bash
# 1. Double-click run.bat
# atau

# 2. Command prompt
pip install -r requirements.txt
python app.py
```

### Menjalankan dengan Script (Linux/Mac)

```bash
# Berikan permission
chmod +x run.sh

# Jalankan
./run.sh
```

---

## ✨ Fitur Utama

### 1️⃣ **Sistem Rekomendasi Cerdas**
- Rekomendasi berdasarkan preferensi pengguna
- Algoritma scoring yang mempertimbangkan 6 faktor utama
- Hasil terurut berdasarkan skor relevansi

### 2️⃣ **Peta Interaktif**
- Visualisasi lokasi tempat belajar
- Zoom dan pan interaktif
- Marker dengan informasi tempat
- Hasil rekomendasi ditampilkan di peta

### 3️⃣ **Pencarian Lokasi**
- Lokasi preset (UNDIP, Prof. Hamka, Soekarno-Hatta)
- Input manual koordinat latitude/longitude
- Pencarian jarak terdekat dengan radius customizable

### 4️⃣ **Filter & Sorting**
- Filter berdasarkan tipe tempat (perpustakaan, kafe, lab, etc.)
- Filter berdasarkan budget
- Tampilkan rating terbaik
- Tampilkan review terbanyak

### 5️⃣ **Detail Lengkap**
- Modal popup dengan informasi detail
- Grafik kualitas fasilitas
- Daftar lengkap fasilitas
- Badge kualitas otomatis

### 6️⃣ **Dashboard Statistik**
- Total tempat belajar
- Rating rata-rata
- Breakdown per tipe tempat

---

## 📖 Panduan Penggunaan

### Halaman Beranda
- Informasi tentang sistem
- Navigasi ke fitur-fitur utama
- Dashboard statistik

### Fitur Rekomendasi

**Langkah 1: Atur Lokasi**
- Pilih lokasi preset, ATAU
- Masukkan latitude/longitude manual

**Langkah 2: Atur Preferensi**
```
Tingkat Kebisingan:
  • Sangat Senyap (1-3): Untuk fokus belajar
  • Senyap (3-5): Standar quiet area
  • Sedang (5-7): Netral
  • Ramai (7-9): Cocok untuk diskusi
  • Sangat Ramai (9-10): Sosial area

Kecepatan Internet:
  • Tidak Perlu: Offline learning
  • Lambat (1-3): Basic browsing
  • Sedang (4-6): Email, media sosial
  • Cepat (7-8): Streaming video
  • Sangat Cepat (9-10): Coding, upload/download

Waktu Belajar:
  • Pagi (06:00-11:00)
  • Siang (11:00-17:00)
  • Malam (17:00-23:00)
  • Seharian

Budget: Masukkan jumlah maksimal (Rp)

Kenyamanan:
  • Minimal: Ruang dasar
  • Standar: Nyaman standard
  • Tinggi: Kursi empuk
  • Premium: Top facilities

Fasilitas: Pilih yang penting (multi-select)

Jarak Maksimal: Dalam kilometer

Tipe Tempat: Pilih jenis tempat yang diinginkan
```

**Langkah 3: Klik "Cari Rekomendasi"**
- Sistem akan memproses preferensi
- Menampilkan top 10 hasil terurut
- Menampilkan di peta dengan marker biru

**Langkah 4: Lihat Detail**
- Klik card untuk melihat detail lengkap
- Modal popup menampilkan:
  - Informasi dasar (jam, harga, rating)
  - Grafik kualitas fasilitas
  - Daftar lengkap fasilitas
  - Badge kualitas

### Fitur Tempat Terdekat
1. Atur jarak maksimal (default 2 km)
2. Klik "Cari Terdekat"
3. Hasil ditampilkan di peta (marker hijau)

### Fitur Filter
Pilih salah satu button:
- **Tipe**: Perpustakaan, Kafe, Lab, dll
- **Budget**: Gratis, ≤ Rp 30.000, etc
- **Rating Terbaik**: Top 10 by rating
- **Review Terbanyak**: Top 10 by reviews

---

## 🛠️ Teknologi

### Backend
```
Framework: Flask 2.0+
Language: Python 3.7+
Core: Recommendation System (standalone)
API: RESTful JSON
```

### Frontend
```
HTML5: Semantic structure
CSS3: Responsive design
JavaScript: Vanilla (no framework)
Libraries:
  - Leaflet.js: Interactive maps
  - Font Awesome: Icons
```

### Data & Algoritma
```
8 Tempat belajar di Tembalang
Algoritma: Weighted Scoring System
Distance: Haversine formula
```

---

## 📁 Struktur Proyek

```
.
├── 📄 app.py                        # Flask application
├── 📄 main.py                       # CLI entry point
├── 📄 recommendation_system.py      # Core recommendation engine
├── 📄 data.py                       # Study places data
├── 📄 utils.py                      # Utility functions
├── 📄 config.py                     # Configuration
├── 📄 ui.py                         # CLI interface
│
├── 📁 templates/
│   └── index.html                   # Main web template
│
├── 📁 static/
│   ├── css/
│   │   └── style.css               # Styling (responsive)
│   └── js/
│       └── main.js                 # Frontend logic
│
├── 📄 requirements.txt              # Python dependencies
├── 📄 MANUAL.md                     # CLI manual
├── 📄 WEB_README.md                 # Web guide
├── 📄 README.md                     # Project overview
├── 📄 THIS_FILE.md                  # This comprehensive guide
│
├── 🔧 run.sh                        # Linux/Mac startup script
├── 🔧 run.bat                       # Windows startup script
├── 📄 test.py                       # Unit tests
├── 📄 demo.py                       # Interactive demo
│
└── .git/                            # Git repository
```

---

## 🔌 API Dokumentasi

### 1. Get Recommendations
```http
POST /api/recommendations
Content-Type: application/json

Request Body:
{
  "latitude": -7.0720,
  "longitude": 110.4090,
  "noise_level": "sedang",
  "internet_speed": "cepat",
  "preferred_time": "siang",
  "max_budget": 50000,
  "comfort_level": "standar",
  "facilities": ["WiFi", "AC"],
  "max_distance": 3,
  "place_type": "semua"
}

Response:
{
  "success": true,
  "count": 10,
  "recommendations": [
    {
      "id": 1,
      "nama": "...",
      "final_score": 96.0,
      "distance_km": 0.271,
      "component_scores": {...}
    },
    ...
  ]
}
```

### 2. Get Nearby Places
```http
POST /api/nearby
Content-Type: application/json

Request:
{
  "latitude": -7.0720,
  "longitude": 110.4090,
  "max_distance": 2
}

Response:
{
  "success": true,
  "count": 5,
  "nearby": [
    {
      "id": 1,
      "nama": "...",
      "distance_km": 0.271,
      "distance_format": "271 m"
    }
  ]
}
```

### 3. Get Place Detail
```http
GET /api/place/{place_id}

Response:
{
  "success": true,
  "place": {
    "id": 1,
    "nama": "...",
    "alamat": "...",
    "rating": 4.7,
    "suara": 8,
    "kecepatan_internet": 9,
    "kenyamanan": 8,
    "fasilitas": [...]
  }
}
```

### 4. Filter Places
```http
POST /api/places/filter
Content-Type: application/json

Request:
{
  "filter_type": "type|budget|top_rated|most_reviewed",
  "filter_value": "perpustakaan|50000|null|null"
}

Response:
{
  "success": true,
  "count": 3,
  "results": [...]
}
```

### 5. Get Statistics
```http
GET /api/stats

Response:
{
  "success": true,
  "stats": {
    "total_places": 8,
    "avg_rating": 4.35,
    "types": {
      "perpustakaan": 2,
      "kafe": 2,
      ...
    }
  }
}
```

---

## 📊 Data Tempat Belajar

Aplikasi mencakup 8 tempat belajar di Tembalang:

| # | Nama | Tipe | Harga | Rating |
|---|------|------|-------|--------|
| 1 | Perpustakaan UNDIP | Perpustakaan | Gratis | 4.7/5 |
| 2 | Coffee Shop Tembalang Study | Kafe | Rp 25K | 4.5/5 |
| 3 | Perpustakaan Kota (Cabang) | Perpustakaan | Rp 5K | 4.3/5 |
| 4 | Study Space Tembalang Hub | Study Space | Rp 50K | 4.8/5 |
| 5 | Ruang Diskusi Komunitas | Komunitas | Gratis | 4.2/5 |
| 6 | Kafe Buku & Kopi | Kafe | Rp 35K | 4.6/5 |
| 7 | Lab Komputer Public | Lab | Rp 10K | 4.4/5 |
| 8 | Taman Edukatif | Outdoor | Gratis | 3.9/5 |

---

## ⚙️ Troubleshooting

### Problem: Port 5000 sudah digunakan
**Solusi:**
```python
# Edit app.py, ubah baris terakhir:
# Dari: app.run(debug=True, host='0.0.0.0', port=5000)
# Ke:   app.run(debug=True, host='0.0.0.0', port=5001)
```

### Problem: Module Flask tidak ditemukan
**Solusi:**
```bash
pip install Flask
# atau
pip install -r requirements.txt
```

### Problem: Peta tidak muncul
**Solusi:**
- Pastikan browser support WebGL
- Check internet connection
- Clear browser cache
- Gunakan browser modern (Chrome, Firefox, Safari, Edge)

### Problem: API tidak merespons
**Solusi:**
- Restart Flask app
- Check terminal untuk error messages
- Pastikan file `app.py` tidak ada error
- Check firewall settings

### Problem: Koordinat tidak akurat
**Solusi:**
- Gunakan koordinat dari Google Maps
- Format: -7.XXXX (latitude), 110.XXXX (longitude)
- Pastikan angka benar (negatif untuk selatan, positif untuk utara)

---

## 📱 Responsive Design

Aplikasi fully responsive:
- ✅ Desktop (1920px+)
- ✅ Laptop (1024px - 1920px)
- ✅ Tablet (600px - 1024px)
- ✅ Mobile (< 600px)

---

## 🔐 Security Notes

- Aplikasi ini untuk educational purpose
- Tidak ada authentication di versi ini
- Tidak ada data encryption untuk production
- Untuk production, tambahkan:
  - HTTPS/SSL
  - Input validation
  - Rate limiting
  - CORS protection

---

## 📚 Mode Penggunaan

### 1. Web Interface (Recommended)
```bash
python app.py
# Akses: http://localhost:5000
```

### 2. CLI Mode
```bash
python main.py
# Menu interaktif di terminal
```

### 3. Demo Mode
```bash
python demo.py
# Demonstrasi fitur-fitur
```

### 4. Testing
```bash
python test.py
# Unit tests
```

---

## 🚀 Pengembangan Selanjutnya

Fitur yang dapat ditambahkan:
- [ ] User authentication & login
- [ ] Database backend (SQLite/MySQL)
- [ ] User ratings & reviews
- [ ] Saved preferences
- [ ] Export to PDF/Excel
- [ ] Google Maps integration
- [ ] Real-time availability
- [ ] Mobile app (React Native/Flutter)
- [ ] Multi-language support
- [ ] Dark mode

---

## 📞 Support & Kontak

Untuk pertanyaan atau feedback:
1. Check documentation (MANUAL.md, WEB_README.md)
2. Review API documentation di atas
3. Check troubleshooting section
4. Buka issue di repository

---

## 📝 Lisensi

Aplikasi ini dapat digunakan untuk:
- ✅ Pendidikan
- ✅ Non-komersial
- ✅ Research
- ✅ Personal use

Untuk komersial, hubungi developer.

---

## 🎓 Credits

**Developed for:**
Mahasiswa Universitas Diponegoro Area Tembalang

**Framework & Libraries:**
- Flask (Python web framework)
- Leaflet.js (Interactive maps)
- Font Awesome (Icons)
- OpenStreetMap (Map tiles)

---

## 📈 Statistics

- **Total Locations**: 8 study places
- **Coverage Area**: Tembalang, Semarang
- **Average Rating**: 4.35/5.0
- **API Endpoints**: 6 main endpoints
- **Recommendation Factors**: 6 weighted factors
- **Response Time**: < 100ms

---

## 🎯 Target Users

- 👨‍🎓 Mahasiswa UNDIP
- 👩‍🎓 Mahasiswa lainnya di Tembalang
- 📚 Pelajar yang mencari tempat belajar ideal
- 🏫 Institusi pendidikan (integration)

---

**Selamat menggunakan Sistem Rekomendasi Tempat Belajar Mahasiswa!**

**Happy Learning! 🎓✨**

---

*Last Updated: May 2024*
*Version: 1.0.0 - Web Edition*
