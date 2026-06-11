# Data untuk tempat belajar di area Tembalang
# Semarang, Jawa Tengah

STUDY_PLACES = [
    {
        'id': 1,
        'nama': 'Perpustakaan Universitas Diponegoro',
        'lokasi': 'Tembalang',
        'alamat': 'Jl. Imam Barjo, Tembalang, Semarang',
        'latitude': -7.0705,
        'longitude': 110.4064,
        'tipe': 'perpustakaan',
        'jam_buka': '08:00',
        'jam_tutup': '20:00',
        'suara': 8,  # Tingkat kebisingan 1-10 (1=senyap, 10=berisik)
        'kecepatan_internet': 9,  # 1-10
        'kenyamanan': 8,  # 1-10
        'fasilitas': ['WiFi', 'AC', 'Toilet', 'Area Diskusi', 'Parkir'],
        'harga': 0,  # Gratis
        'rating': 4.7,
        'jumlah_reviews': 245
    },
    {
        'id': 2,
        'nama': 'Coffee Shop Tembalang Study',
        'lokasi': 'Tembalang',
        'alamat': 'Jl. Prof. Hamka, Tembalang, Semarang',
        'latitude': -7.0735,
        'longitude': 110.4085,
        'tipe': 'kafe',
        'jam_buka': '07:00',
        'jam_tutup': '22:00',
        'suara': 6,
        'kecepatan_internet': 8,
        'kenyamanan': 7,
        'fasilitas': ['WiFi', 'AC', 'Toilet', 'Power Outlet', 'Makanan & Minuman'],
        'harga': 25000,  # Per jam atau minimal pembelian
        'rating': 4.5,
        'jumlah_reviews': 189
    },
    {
        'id': 3,
        'nama': 'Perpustakaan Kota Semarang - Cabang Tembalang',
        'lokasi': 'Tembalang',
        'alamat': 'Jl. Soekarno-Hatta, Tembalang, Semarang',
        'latitude': -7.0680,
        'longitude': 110.4120,
        'tipe': 'perpustakaan',
        'jam_buka': '09:00',
        'jam_tutup': '18:00',
        'suara': 7,
        'kecepatan_internet': 7,
        'kenyamanan': 7,
        'fasilitas': ['WiFi', 'AC', 'Toilet', 'Ruang Baca', 'Parkir'],
        'harga': 5000,  # Kartu member
        'rating': 4.3,
        'jumlah_reviews': 120
    },
    {
        'id': 4,
        'nama': 'Study Space Tembalang Hub',
        'lokasi': 'Tembalang',
        'alamat': 'Jl. Gadebaya, Tembalang, Semarang',
        'latitude': -7.0725,
        'longitude': 110.4050,
        'tipe': 'study_space',
        'jam_buka': '06:00',
        'jam_tutup': '23:00',
        'suara': 4,  # Sangat senyap
        'kecepatan_internet': 9,
        'kenyamanan': 9,
        'fasilitas': ['WiFi', 'AC', 'Toilet', 'Private Room', 'Power Outlet', 'Locker'],
        'harga': 50000,  # Per sesi 4 jam
        'rating': 4.8,
        'jumlah_reviews': 320
    },
    {
        'id': 5,
        'nama': 'Ruang Diskusi Komunitas Tembalang',
        'lokasi': 'Tembalang',
        'alamat': 'Jl. Diponegoro, Tembalang, Semarang',
        'latitude': -7.0715,
        'longitude': 110.4095,
        'tipe': 'komunitas',
        'jam_buka': '10:00',
        'jam_tutup': '19:00',
        'suara': 7,
        'kecepatan_internet': 6,
        'kenyamanan': 6,
        'fasilitas': ['WiFi Gratis', 'AC', 'Toilet', 'Whiteboard', 'Proyektor'],
        'harga': 0,
        'rating': 4.2,
        'jumlah_reviews': 95
    },
    {
        'id': 6,
        'nama': 'Kafe Buku & Kopi Tembalang',
        'lokasi': 'Tembalang',
        'alamat': 'Jl. Gajah Mada, Tembalang, Semarang',
        'latitude': -7.0690,
        'longitude': 110.4110,
        'tipe': 'kafe',
        'jam_buka': '07:30',
        'jam_tutup': '21:00',
        'suara': 5,
        'kecepatan_internet': 8,
        'kenyamanan': 8,
        'fasilitas': ['WiFi', 'AC', 'Toilet', 'Kursi Nyaman', 'Makanan Sehat'],
        'harga': 35000,
        'rating': 4.6,
        'jumlah_reviews': 210
    },
    {
        'id': 7,
        'nama': 'Lab Komputer Tembalang Public',
        'lokasi': 'Tembalang',
        'alamat': 'Jl. Raya Tembalang, Tembalang, Semarang',
        'latitude': -7.0740,
        'longitude': 110.4140,
        'tipe': 'lab',
        'jam_buka': '08:00',
        'jam_tutup': '17:00',
        'suara': 6,
        'kecepatan_internet': 10,  # Sangat cepat
        'kenyamanan': 7,
        'fasilitas': ['Internet Super Cepat', 'AC', 'Toilet', 'Komputer', 'Printer'],
        'harga': 10000,  # Per jam
        'rating': 4.4,
        'jumlah_reviews': 145
    },
    {
        'id': 8,
        'nama': 'Taman Edukatif Tembalang',
        'lokasi': 'Tembalang',
        'alamat': 'Jl. Layang Mandala, Tembalang, Semarang',
        'latitude': -7.0760,
        'longitude': 110.4130,
        'tipe': 'outdoor',
        'jam_buka': '06:00',
        'jam_tutup': '19:00',
        'suara': 5,
        'kecepatan_internet': 4,  # Sinyal rendah
        'kenyamanan': 6,
        'fasilitas': ['Udara Segar', 'Meja & Kursi', 'Area Hijau', 'Toilet', 'Parkir'],
        'harga': 0,
        'rating': 3.9,
        'jumlah_reviews': 78
    }
]

# Kategori preferensi
PREFERENCES = {
    'tingkat_kebisingan': ['sangat_senyap', 'senyap', 'sedang', 'ramai', 'sangat_ramai'],
    'kecepatan_internet': ['tidak_perlu', 'lambat', 'sedang', 'cepat', 'sangat_cepat'],
    'tipe_tempat': ['perpustakaan', 'kafe', 'study_space', 'lab', 'komunitas', 'outdoor'],
    'jam_operasional': ['pagi', 'siang', 'malam', 'seharian'],
    'fasilitas_penting': ['WiFi', 'AC', 'Toilet', 'Power Outlet', 'Makanan & Minuman', 'Private Room'],
    'budget': ['gratis', 'murah', 'sedang', 'mahal'],
    'kenyamanan': ['minimal', 'standar', 'tinggi', 'premium']
}
