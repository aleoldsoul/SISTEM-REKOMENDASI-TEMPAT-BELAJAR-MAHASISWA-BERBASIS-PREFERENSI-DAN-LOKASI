# Panduan Menjalankan Aplikasi Web

## Instalasi Flask

Sebelum menjalankan aplikasi web, pastikan Flask sudah terinstall:

```bash
# Install Flask
pip install Flask

# Atau install semua dependencies
pip install -r requirements.txt
```

## Menjalankan Aplikasi

### 1. Command Line
```bash
# Jalankan aplikasi Flask
python app.py

# Atau menggunakan Python 3
python3 app.py
```

Aplikasi akan berjalan di: **http://localhost:5000**

### 2. Akses via Browser
- Buka browser Anda
- Ketik URL: `http://localhost:5000`
- Halaman utama akan terbuka dengan interface interaktif

## Fitur-Fitur Web

### 1. **Halaman Utama (Home)**
- Informasi singkat tentang sistem
- Dashboard dengan statistik

### 2. **Rekomendasi (Recommendations)**
- Form untuk mengatur preferensi:
  - Lokasi (preset atau manual input)
  - Tingkat kebisingan
  - Kecepatan internet
  - Waktu belajar
  - Budget maksimal
  - Tingkat kenyamanan
  - Fasilitas penting
  - Jarak maksimal
  - Tipe tempat
- Peta interaktif dengan Leaflet
- Daftar rekomendasi teratas

### 3. **Tempat Terdekat (Nearby)**
- Cari tempat belajar dalam jarak tertentu
- Tampilan di peta
- Informasi jarak dan rating

### 4. **Filter**
- Filter berdasarkan tipe tempat
- Filter berdasarkan budget
- Rating terbaik
- Review terbanyak

### 5. **Detail Tempat**
- Modal popup dengan detail lengkap
- Informasi fasilitas
- Grafik kualitas (kebisingan, internet, kenyamanan)
- Badge kualitas

## API Endpoints

Aplikasi menyediakan REST API yang dapat diakses:

### 1. Get Recommendations
```
POST /api/recommendations
Content-Type: application/json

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
```

### 2. Get Nearby Places
```
POST /api/nearby
Content-Type: application/json

{
    "latitude": -7.0720,
    "longitude": 110.4090,
    "max_distance": 2
}
```

### 3. Get Place Detail
```
GET /api/place/{place_id}
```

### 4. Filter Places
```
POST /api/places/filter
Content-Type: application/json

{
    "filter_type": "type|budget|top_rated|most_reviewed",
    "filter_value": "value"
}
```

### 5. Get Preset Locations
```
GET /api/preset-locations
```

### 6. Get Statistics
```
GET /api/stats
```

## Struktur File Web

```
.
├── app.py                           # Flask application
├── templates/
│   └── index.html                   # Main HTML template
├── static/
│   ├── css/
│   │   └── style.css               # Styling CSS
│   └── js/
│       └── main.js                 # Frontend JavaScript
└── [file Python lainnya]            # Core recommendation system
```

## Teknologi yang Digunakan

### Backend
- **Flask**: Web framework Python
- **Python**: Server-side logic
- **JSON**: Format data

### Frontend
- **HTML5**: Struktur halaman
- **CSS3**: Styling responsif
- **JavaScript (Vanilla)**: Interaktivitas
- **Leaflet.js**: Interactive map library
- **Font Awesome**: Icons

### Data
- Lebih dari 8 tempat belajar di Tembalang
- Algoritma scoring berdasarkan preferensi
- Perhitungan jarak menggunakan Haversine formula

## Tips Penggunaan

1. **Untuk hasil terbaik:**
   - Gunakan lokasi yang akurat
   - Atur preferensi sesuai kebutuhan
   - Lihat detail tempat sebelum mengunjungi

2. **Interface responsif:**
   - Web dapat diakses dari desktop maupun mobile
   - Peta interaktif dapat di-zoom dan di-pan
   - Semua fitur tersedia di mobile

3. **Eksplorasi peta:**
   - Klik marker untuk melihat popup
   - Klik "Lihat Detail" untuk informasi lengkap
   - Peta secara otomatis menyesuaikan zoom

## Troubleshooting

### Port 5000 sudah digunakan
```bash
# Ubah port di app.py
# Ganti: app.run(debug=True, host='0.0.0.0', port=5000)
# Menjadi: app.run(debug=True, host='0.0.0.0', port=5001)
```

### Module Flask tidak ditemukan
```bash
# Install Flask
pip install Flask
```

### Peta tidak muncul
- Pastikan browser support WebGL
- Check internet connection untuk loading map tiles
- Clear browser cache jika ada masalah

### API tidak merespons
- Restart aplikasi Flask
- Check terminal untuk error messages
- Pastikan port 5000 tidak diblokir firewall

## Pengembangan Lanjutan

Fitur yang bisa ditambahkan:
- User authentication dan login
- Database untuk menyimpan preferensi user
- Rating dan review dari user
- Export results ke PDF/Excel
- Integration dengan Google Maps API
- Real-time availability checking
- Mobile app dengan React Native/Flutter

## Support

Jika ada masalah, pastikan:
1. Python 3.7+ terinstall
2. Flask sudah diinstall
3. Port 5000 tersedia
4. Tidak ada error di terminal

## License

Aplikasi ini dapat digunakan untuk tujuan pendidikan dan non-komersial.

---

**Happy Learning! Selamat menggunakan Sistem Rekomendasi Tempat Belajar Mahasiswa** 🎓
