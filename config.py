# Konfigurasi Sistem Rekomendasi Tempat Belajar Mahasiswa

# Koordinat Default Tembalang (Pusat area Tembalang, Semarang)
DEFAULT_LOCATION = {
    'latitude': -7.0720,
    'longitude': 110.4090,
    'name': 'Central Tembalang'
}

# Preset Lokasi
PRESET_LOCATIONS = {
    'undip': {
        'latitude': -7.0705,
        'longitude': 110.4064,
        'name': 'Universitas Diponegoro Tembalang'
    },
    'prof_hamka': {
        'latitude': -7.0735,
        'longitude': 110.4085,
        'name': 'Jl. Prof. Hamka'
    },
    'soekarno_hatta': {
        'latitude': -7.0680,
        'longitude': 110.4120,
        'name': 'Jl. Soekarno-Hatta'
    },
    'diponegoro': {
        'latitude': -7.0715,
        'longitude': 110.4095,
        'name': 'Jl. Diponegoro'
    }
}

# Bobot Algoritma Rekomendasi (dapat disesuaikan)
RECOMMENDATION_WEIGHTS = {
    'distance': 0.20,      # Jarak lokasi
    'noise': 0.15,         # Tingkat kebisingan
    'internet': 0.15,      # Kecepatan internet
    'budget': 0.20,        # Harga/budget
    'comfort': 0.15,       # Kenyamanan
    'facility': 0.15       # Fasilitas
}

# Kategori Noise Level
NOISE_CATEGORIES = {
    'sangat_senyap': {'range': (1, 3), 'emoji': '🔇'},
    'senyap': {'range': (3, 5), 'emoji': '🔕'},
    'sedang': {'range': (5, 7), 'emoji': '🔔'},
    'ramai': {'range': (7, 9), 'emoji': '🔊'},
    'sangat_ramai': {'range': (9, 10), 'emoji': '📢'}
}

# Kategori Internet Speed
INTERNET_CATEGORIES = {
    'tidak_perlu': {'weight': 0.8},
    'lambat': {'range': (1, 3)},
    'sedang': {'range': (4, 6)},
    'cepat': {'range': (7, 8)},
    'sangat_cepat': {'range': (9, 10)}
}

# Kategori Comfort Level
COMFORT_CATEGORIES = {
    'minimal': {'range': (1, 4)},
    'standar': {'range': (5, 6)},
    'tinggi': {'range': (7, 8)},
    'premium': {'range': (9, 10)}
}

# Kategori Budget
BUDGET_CATEGORIES = {
    'gratis': (0, 0),
    'sangat_murah': (0, 15000),
    'murah': (15001, 35000),
    'sedang': (35001, 75000),
    'mahal': (75001, 150000),
    'sangat_mahal': (150001, float('inf'))
}

# Tipe-tipe Tempat Belajar
PLACE_TYPES = {
    'perpustakaan': {
        'emoji': '📚',
        'deskripsi': 'Perpustakaan dengan koleksi buku dan ruang baca'
    },
    'kafe': {
        'emoji': '☕',
        'deskripsi': 'Kafe yang nyaman untuk belajar dengan minuman'
    },
    'study_space': {
        'emoji': '🏢',
        'deskripsi': 'Ruang belajar khusus dengan fasilitas lengkap'
    },
    'lab': {
        'emoji': '💻',
        'deskripsi': 'Laboratorium komputer dengan internet cepat'
    },
    'komunitas': {
        'emoji': '👥',
        'deskripsi': 'Ruang komunitas untuk diskusi kelompok'
    },
    'outdoor': {
        'emoji': '🌳',
        'deskripsi': 'Taman atau area outdoor untuk belajar'
    }
}

# Fasilitas yang Umum Dibutuhkan
COMMON_FACILITIES = [
    'WiFi',
    'AC',
    'Toilet',
    'Power Outlet',
    'Makanan & Minuman',
    'Parkir',
    'Ruang Diskusi',
    'Whiteboard',
    'Proyektor',
    'Private Room',
    'Locker',
    'Kursi Nyaman'
]

# Jam Operasional Kategori
TIME_PERIODS = {
    'pagi': {
        'range': (6, 11),
        'deskripsi': 'Pagi (06:00-11:00)',
        'emoji': '🌅'
    },
    'siang': {
        'range': (11, 17),
        'deskripsi': 'Siang (11:00-17:00)',
        'emoji': '☀️'
    },
    'malam': {
        'range': (17, 23),
        'deskripsi': 'Malam (17:00-23:00)',
        'emoji': '🌙'
    },
    'dini_hari': {
        'range': (23, 6),
        'deskripsi': 'Dini Hari (23:00-06:00)',
        'emoji': '🌃'
    },
    'seharian': {
        'range': (6, 23),
        'deskripsi': 'Seharian (06:00-23:00)',
        'emoji': '⏰'
    }
}

# Setting UI
UI_CONFIG = {
    'width': 60,
    'separator_char': '=',
    'colors_enabled': False,  # Nonaktifkan untuk terminal yang tidak support colors
    'clear_screen_on_start': True
}

# Rating Konstanta
RATING_CONFIG = {
    'min_rating': 3.5,      # Rating minimum untuk ditampilkan
    'excellent': 4.7,       # Rating excellent
    'good': 4.3,            # Rating good
    'fair': 3.9             # Rating fair
}

# Radius Pencarian Default (dalam km)
DEFAULT_SEARCH_RADIUS = 2.0
MAX_SEARCH_RADIUS = 10.0

# Pagination
RESULTS_PER_PAGE = 10
MAX_RESULTS = 50

# Pesan-pesan Aplikasi
MESSAGES = {
    'welcome': 'Selamat datang di Sistem Rekomendasi Tempat Belajar Mahasiswa!',
    'goodbye': 'Terima kasih telah menggunakan aplikasi. Selamat belajar!',
    'loading': 'Memproses... Mohon tunggu.',
    'no_results': 'Tidak ada hasil yang sesuai dengan preferensi Anda.',
    'error': 'Terjadi kesalahan dalam memproses data.',
    'invalid_input': 'Input tidak valid. Silakan coba lagi.'
}

# Format Output
OUTPUT_FORMAT = {
    'rating_symbol': '⭐',
    'location_symbol': '📍',
    'price_symbol': '💰',
    'distance_symbol': '📏',
    'facility_symbol': '✓',
    'open_symbol': '✅',
    'closed_symbol': '🔴'
}

# Validasi Input
VALIDATION = {
    'min_latitude': -90,
    'max_latitude': 90,
    'min_longitude': -180,
    'max_longitude': 180,
    'min_distance': 0.1,
    'max_distance': 100,
    'max_budget': 1000000
}

# Analytics (untuk tracking penggunaan)
ANALYTICS_ENABLED = False
