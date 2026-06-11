# Sistem Rekomendasi Tempat Belajar Mahasiswa

## 📖 Deskripsi

Sistem Rekomendasi Tempat Belajar Mahasiswa Berbasis Preferensi dan Lokasi adalah aplikasi Python yang dirancang untuk membantu mahasiswa di area Tembalang, Semarang menemukan tempat belajar yang paling sesuai dengan kebutuhan dan preferensi mereka.

Program ini menggunakan algoritma rekomendasi berbasis skor yang mempertimbangkan:
- **Lokasi/Jarak**: Jarak tempat dari lokasi pengguna
- **Preferensi Kebisingan**: Tingkat ketenangan yang diinginkan
- **Kecepatan Internet**: Kualitas koneksi internet yang tersedia
- **Budget**: Harga yang sesuai dengan kemampuan finansial
- **Kenyamanan**: Tingkat kenyamanan fasilitas
- **Fasilitas**: Ketersediaan fasilitas spesifik yang dibutuhkan
- **Rating**: Penilaian dari pengguna lain

## ✨ Fitur Utama

1. **Rekomendasi Berdasarkan Preferensi**
   - Pilih profil pengguna (Programmer, Mahasiswa Umum, Pelajar Hemat, dll)
   - Atau atur preferensi custom sesuai kebutuhan

2. **Filter Pencarian**
   - Filter berdasarkan tipe tempat (perpustakaan, kafe, study space, lab, dll)
   - Filter berdasarkan budget
   - Tampilkan tempat dengan rating terbaik
   - Tampilkan tempat dengan review terbanyak

3. **Pencarian Lokasi**
   - Cari tempat terdekat dari lokasi Anda
   - Atur jarak maksimal pencarian

4. **Detail Tempat Belajar**
   - Informasi lengkap tentang setiap tempat
   - Rating dan jumlah reviews
   - Jam operasional
   - Daftar lengkap fasilitas

## 🗂️ Struktur File

```
.
├── main.py                      # Entry point aplikasi
├── ui.py                        # Interface CLI
├── recommendation_system.py     # Core logic rekomendasi
├── data.py                      # Data tempat belajar
├── utils.py                     # Utility functions
├── requirements.txt             # Dependencies
├── README.md                    # Dokumentasi ini
└── config.py                    # Konfigurasi aplikasi
```

## 🚀 Cara Menjalankan

### Prasyarat
- Python 3.7 atau lebih tinggi
- Tidak ada package eksternal yang diperlukan

### Instalasi

1. Clone atau download repository ini

2. Masuk ke direktori project:
```bash
cd SISTEM-REKOMENDASI-TEMPAT-BELAJAR-MAHASISWA-BERBASIS-PREFERENSI-DAN-LOKASI
```

3. Jalankan aplikasi:
```bash
python main.py
```

Atau dengan Python 3:
```bash
python3 main.py
```

## 📱 Cara Penggunaan

### Menu Utama

Setelah menjalankan program, Anda akan melihat menu dengan opsi berikut:

```
1. Dapatkan Rekomendasi (dengan preferensi)
2. Tampilkan Tempat Terdekat
3. Filter Tempat Belajar
4. Lihat Detail Tempat
5. Pengaturan Lokasi
6. Keluar
```

### 1. Dapatkan Rekomendasi

**Langkah:**
1. Pilih menu 1
2. Masukkan lokasi Anda (pilih dari preset atau manual input)
3. Pilih profil pengguna atau atur preferensi custom
4. Program akan menampilkan 10 rekomendasi teratas

**Profil yang Tersedia:**
- **Programmer**: Fokus pada internet cepat, tempat senyap, dan power outlet
- **Mahasiswa Umum**: Balance antara harga, kenyamanan, dan fasilitas
- **Pelajar Hemat**: Prioritas harga gratis/murah, bisa outdoor
- **Profesional Sibuk**: Tempat premium dengan private room
- **Kelompok Belajar**: Tempat yang cocok untuk diskusi kelompok

### 2. Tampilkan Tempat Terdekat

Menampilkan tempat belajar terdekat dalam radius yang Anda tentukan (default 2 km).

### 3. Filter Tempat Belajar

Opsi filter:
- Berdasarkan tipe (perpustakaan, kafe, study space, lab, dll)
- Berdasarkan budget maksimal
- Rating terbaik
- Review terbanyak

### 4. Lihat Detail Tempat

Tampilkan informasi lengkap tentang tempat belajar tertentu, termasuk:
- Alamat dan jam operasional
- Harga
- Rating dan jumlah reviews
- Tingkat kebisingan
- Kecepatan internet
- Tingkat kenyamanan
- Daftar lengkap fasilitas

### 5. Pengaturan Lokasi

Ubah atau set ulang lokasi Anda sebagai referensi pencarian.

## 🏢 Daftar Tempat Belajar

Berikut adalah 8 tempat belajar yang tersedia di area Tembalang:

1. **Perpustakaan Universitas Diponegoro**
   - Rating: 4.7/5.0 | Harga: Gratis
   - Fasilitas: WiFi, AC, Toilet, Area Diskusi, Parkir

2. **Coffee Shop Tembalang Study**
   - Rating: 4.5/5.0 | Harga: Rp 25.000/jam
   - Fasilitas: WiFi, AC, Toilet, Power Outlet, Makanan

3. **Perpustakaan Kota Semarang - Cabang Tembalang**
   - Rating: 4.3/5.0 | Harga: Rp 5.000 (member)
   - Fasilitas: WiFi, AC, Toilet, Ruang Baca, Parkir

4. **Study Space Tembalang Hub**
   - Rating: 4.8/5.0 | Harga: Rp 50.000/sesi
   - Fasilitas: WiFi, AC, Private Room, Power Outlet, Locker

5. **Ruang Diskusi Komunitas Tembalang**
   - Rating: 4.2/5.0 | Harga: Gratis
   - Fasilitas: WiFi, AC, Whiteboard, Proyektor

6. **Kafe Buku & Kopi Tembalang**
   - Rating: 4.6/5.0 | Harga: Rp 35.000
   - Fasilitas: WiFi, AC, Kursi Nyaman, Makanan Sehat

7. **Lab Komputer Tembalang Public**
   - Rating: 4.4/5.0 | Harga: Rp 10.000/jam
   - Fasilitas: Internet Super Cepat, AC, Komputer, Printer

8. **Taman Edukatif Tembalang**
   - Rating: 3.9/5.0 | Harga: Gratis
   - Fasilitas: Udara Segar, Meja & Kursi, Area Hijau, Parkir

## 🔧 Algoritma Rekomendasi

Sistem menggunakan weighted scoring algorithm:

```
Final Score = (
    Distance Score × 0.2 +
    Noise Score × 0.15 +
    Internet Score × 0.15 +
    Budget Score × 0.2 +
    Comfort Score × 0.15 +
    Facility Score × 0.15
) × (Place Rating / 5.0)
```

Setiap komponen mempertimbangkan preferensi pengguna dan karakteristik tempat belajar.

## 📊 Parameter Preferensi

### Tingkat Kebisingan (1-10)
- Sangat Senyap (1-3): Ideal untuk fokus belajar individual
- Senyap (3-5): Cocok untuk konsentrasi
- Sedang (5-7): Netral
- Ramai (7-9): Cocok untuk diskusi
- Sangat Ramai (9-10): Untuk aktivitas sosial

### Kecepatan Internet (1-10)
- Tidak Perlu: Tidak memerlukan internet
- Lambat (1-3): Hanya untuk browsing dasar
- Sedang (4-6): Untuk email dan media sosial
- Cepat (7-8): Untuk streaming video
- Sangat Cepat (9-10): Untuk coding, upload/download

### Tingkat Kenyamanan
- Minimal: Ruang dasar, kursi sederhana
- Standar: Ruang yang nyaman, kursi standar
- Tinggi: Kursi empuk, meja bagus
- Premium: Fasilitas terbaik, ruang eksklusif

## 💡 Tips Penggunaan

1. **Untuk Efisiensi Maksimal**
   - Gunakan salah satu profil yang tersedia daripada mengatur custom
   - Profil sudah dioptimalkan berdasarkan kebutuhan tipikal

2. **Untuk Hasil Terbaik**
   - Berikan lokasi Anda yang akurat
   - Tentukan preferensi yang realistis sesuai kebutuhan
   - Lihat detail tempat sebelum mengunjungi

3. **Menghemat Budget**
   - Filter tempat dengan harga gratis atau murah
   - Gunakan profil "Pelajar Hemat" untuk rekomendasi terbaik

4. **Untuk Belajar Kelompok**
   - Gunakan profil "Kelompok Belajar"
   - Cari tempat dengan whiteboard dan proyektor

## 📧 Pengembangan Lebih Lanjut

Fitur yang bisa ditambahkan di masa depan:
- Database lengkap dengan lebih banyak tempat belajar
- Integrasi dengan Google Maps API untuk peta interaktif
- Sistem review dan rating dari user
- User login dan save preferences
- Integration dengan jadwal kuliah mahasiswa
- Mobile application
- Real-time availability checking

## 📝 Lisensi

Program ini dapat digunakan secara bebas untuk tujuan pendidikan dan non-komersial.

## 🤝 Kontribusi

Untuk kontribusi atau saran perbaikan, silakan buat issue atau pull request.

## 📞 Dukungan

Jika mengalami masalah atau ada pertanyaan, silakan:
1. Periksa dokumentasi ini
2. Buka issue di repository
3. Hubungi tim pengembang

---

**Selamat menggunakan Sistem Rekomendasi Tempat Belajar Mahasiswa!** 📚✨

Happy Learning di Tembalang! 🎓
