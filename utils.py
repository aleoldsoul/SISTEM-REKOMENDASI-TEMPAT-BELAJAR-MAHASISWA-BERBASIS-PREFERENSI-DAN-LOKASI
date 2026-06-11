from typing import Dict, List
from datetime import datetime

def format_price(price: int) -> str:
    """Format harga dalam Rupiah"""
    if price == 0:
        return "Gratis"
    return f"Rp {price:,}".replace(",", ".")

def format_distance(distance_km: float) -> str:
    """Format jarak dalam km atau m"""
    if distance_km < 0.001:
        return f"{distance_km * 1000000:.0f} mm"
    elif distance_km < 1:
        return f"{distance_km * 1000:.0f} m"
    else:
        return f"{distance_km:.2f} km"

def get_current_hour() -> int:
    """Mendapatkan jam sekarang"""
    return datetime.now().hour

def is_open_now(jam_buka: str, jam_tutup: str) -> bool:
    """Mengecek apakah tempat sedang buka"""
    current_hour = get_current_hour()
    open_hour = int(jam_buka.split(':')[0])
    close_hour = int(jam_tutup.split(':')[0])
    
    return open_hour <= current_hour < close_hour

def get_time_period() -> str:
    """Mendapatkan periode waktu saat ini"""
    hour = get_current_hour()
    if 6 <= hour < 11:
        return 'pagi'
    elif 11 <= hour < 17:
        return 'siang'
    elif 17 <= hour < 23:
        return 'malam'
    else:
        return 'dini_hari'

def get_place_info_summary(place: Dict) -> str:
    """Mendapatkan ringkasan informasi tempat belajar"""
    summary = f"""
NAMA: {place['nama']}
LOKASI: {place['alamat']}
TIPE: {place['tipe'].upper()}
JAM OPERASIONAL: {place['jam_buka']} - {place['jam_tutup']}
HARGA: {format_price(place['harga'])}
RATING: ★ {place['rating']}/5.0 ({place['jumlah_reviews']} reviews)
"""
    return summary.strip()

def get_place_quality_badges(place: Dict) -> List[str]:
    """Mendapatkan badge kualitas untuk tempat belajar"""
    badges = []
    
    if place['rating'] >= 4.7:
        badges.append("⭐ Rating Excellent")
    elif place['rating'] >= 4.3:
        badges.append("⭐ Rating Good")
    
    if place['suara'] <= 3:
        badges.append("🔇 Sangat Senyap")
    elif place['suara'] <= 5:
        badges.append("🔕 Senyap")
    
    if place['kecepatan_internet'] >= 8:
        badges.append("⚡ Internet Cepat")
    
    if place['harga'] == 0:
        badges.append("💰 Gratis")
    elif place['harga'] <= 25000:
        badges.append("💰 Terjangkau")
    
    if place['kenyamanan'] >= 8:
        badges.append("🪑 Nyaman")
    
    if 'WiFi' in place['fasilitas'] and 'AC' in place['fasilitas']:
        badges.append("✨ Fasilitas Lengkap")
    
    return badges

def get_recommendations_for_profile(profile_name: str) -> Dict:
    """Mendapatkan preferensi rekomendasi berdasarkan profil pengguna"""
    profiles = {
        'programmer': {
            'noise_level': 'senyap',
            'internet_speed': 'sangat_cepat',
            'preferred_time': 'siang',
            'max_budget': 50000,
            'comfort_level': 'tinggi',
            'facilities': ['WiFi', 'Power Outlet', 'AC'],
            'max_distance': 3,
            'place_type': ['study_space', 'lab', 'kafe']
        },
        'mahasiswa_umum': {
            'noise_level': 'sedang',
            'internet_speed': 'cepat',
            'preferred_time': 'seharian',
            'max_budget': 35000,
            'comfort_level': 'standar',
            'facilities': ['WiFi', 'AC', 'Toilet'],
            'max_distance': 2.5,
            'place_type': ['perpustakaan', 'kafe', 'study_space']
        },
        'pelajar_hemat': {
            'noise_level': 'senyap',
            'internet_speed': 'sedang',
            'preferred_time': 'malam',
            'max_budget': 0,
            'comfort_level': 'minimal',
            'facilities': ['WiFi', 'Toilet'],
            'max_distance': 5,
            'place_type': ['perpustakaan', 'komunitas', 'outdoor']
        },
        'profesional_sibuk': {
            'noise_level': 'sangat_senyap',
            'internet_speed': 'sangat_cepat',
            'preferred_time': 'pagi',
            'max_budget': 100000,
            'comfort_level': 'premium',
            'facilities': ['WiFi', 'Power Outlet', 'AC', 'Private Room'],
            'max_distance': 2,
            'place_type': ['study_space']
        },
        'kelompok_belajar': {
            'noise_level': 'ramai',
            'internet_speed': 'cepat',
            'preferred_time': 'siang',
            'max_budget': 50000,
            'comfort_level': 'tinggi',
            'facilities': ['WiFi', 'AC', 'Whiteboard', 'Proyektor'],
            'max_distance': 3,
            'place_type': ['kafe', 'komunitas', 'study_space']
        }
    }
    
    return profiles.get(profile_name, profiles['mahasiswa_umum'])

def calculate_recommendation_accuracy(actual_rating: float, predicted_score: float) -> float:
    """Menghitung akurasi rekomendasi"""
    # Normalize predicted score ke skala 1-5
    normalized_score = 1 + (predicted_score * 4)
    
    # Calculate error
    error = abs(actual_rating - normalized_score)
    accuracy = max(0, 1 - (error / 5))
    
    return accuracy * 100

def print_separator(char: str = "-", width: int = 60):
    """Mencetak garis separator"""
    print(char * width)

def print_header(text: str, width: int = 60):
    """Mencetak header dengan formatting"""
    print("\n")
    print("=" * width)
    print(f"  {text.center(width - 4)}")
    print("=" * width)
