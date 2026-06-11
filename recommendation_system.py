import math
from typing import List, Dict, Tuple
from data import STUDY_PLACES

class RecommendationSystem:
    """Sistem rekomendasi tempat belajar berdasarkan preferensi dan lokasi"""
    
    def __init__(self):
        self.study_places = STUDY_PLACES
        
    def calculate_distance(self, lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """
        Menghitung jarak antara dua koordinat menggunakan Haversine formula
        Mengembalikan jarak dalam kilometer
        """
        R = 6371  # Radius bumi dalam km
        
        lat1_rad = math.radians(lat1)
        lat2_rad = math.radians(lat2)
        delta_lat = math.radians(lat2 - lat1)
        delta_lon = math.radians(lon2 - lon1)
        
        a = math.sin(delta_lat/2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(delta_lon/2)**2
        c = 2 * math.asin(math.sqrt(a))
        
        return R * c
    
    def check_availability(self, place: Dict, preferred_time: str) -> bool:
        """
        Mengecek apakah tempat tersedia pada waktu yang dipilih
        preferred_time: 'pagi' (06:00-11:00), 'siang' (11:00-17:00), 'malam' (17:00-23:00)
        """
        jam_buka = int(place['jam_buka'].split(':')[0])
        jam_tutup = int(place['jam_tutup'].split(':')[0])
        
        time_ranges = {
            'pagi': (6, 11),
            'siang': (11, 17),
            'malam': (17, 23),
            'seharian': (6, 23)
        }
        
        if preferred_time not in time_ranges:
            return True
            
        start, end = time_ranges[preferred_time]
        return jam_buka <= start and jam_tutup >= end
    
    def calculate_noise_score(self, place: Dict, preferred_noise: str) -> float:
        """Menghitung skor berdasarkan tingkat kebisingan"""
        noise_levels = {
            'sangat_senyap': (1, 3),
            'senyap': (3, 5),
            'sedang': (5, 7),
            'ramai': (7, 9),
            'sangat_ramai': (9, 10)
        }
        
        if preferred_noise not in noise_levels:
            return 1.0
            
        min_val, max_val = noise_levels[preferred_noise]
        place_noise = place['suara']
        
        # Semakin dekat dengan preferensi, semakin tinggi skornya
        if min_val <= place_noise <= max_val:
            return 1.0
        else:
            distance = min(abs(place_noise - min_val), abs(place_noise - max_val))
            return max(0, 1.0 - (distance / 10))
    
    def calculate_internet_score(self, place: Dict, required_internet: str) -> float:
        """Menghitung skor berdasarkan kecepatan internet"""
        internet_levels = {
            'tidak_perlu': 0.8,  # Tidak terlalu penting
            'lambat': (1, 3),
            'sedang': (4, 6),
            'cepat': (7, 8),
            'sangat_cepat': (9, 10)
        }
        
        if required_internet not in internet_levels:
            return 1.0
            
        requirement = internet_levels[required_internet]
        if isinstance(requirement, float):
            return requirement
            
        min_val, max_val = requirement
        place_speed = place['kecepatan_internet']
        
        if min_val <= place_speed <= max_val:
            return 1.0
        elif place_speed > max_val:
            return 1.0
        else:
            return max(0, place_speed / min_val)
    
    def calculate_budget_score(self, place: Dict, max_budget: int) -> float:
        """Menghitung skor berdasarkan harga"""
        place_price = place['harga']
        
        if place_price <= max_budget:
            return 1.0
        else:
            # Kurangi skor jika melebihi budget
            excess = place_price - max_budget
            penalty = min(excess / max_budget if max_budget > 0 else 0.5, 0.5)
            return max(0, 1.0 - penalty)
    
    def calculate_comfort_score(self, place: Dict, preferred_comfort: str) -> float:
        """Menghitung skor berdasarkan tingkat kenyamanan"""
        comfort_levels = {
            'minimal': (1, 4),
            'standar': (5, 6),
            'tinggi': (7, 8),
            'premium': (9, 10)
        }
        
        if preferred_comfort not in comfort_levels:
            return 1.0
            
        min_val, max_val = comfort_levels[preferred_comfort]
        place_comfort = place['kenyamanan']
        
        if min_val <= place_comfort <= max_val:
            return 1.0
        elif place_comfort > max_val:
            return 1.0
        else:
            return max(0, place_comfort / min_val)
    
    def calculate_facility_score(self, place: Dict, required_facilities: List[str]) -> float:
        """Menghitung skor berdasarkan fasilitas"""
        if not required_facilities:
            return 0.8  # Default score jika tidak ada preferensi
        
        place_facilities = place['fasilitas']
        matched = sum(1 for facility in required_facilities if facility in place_facilities)
        
        return matched / len(required_facilities)
    
    def calculate_distance_score(self, distance_km: float, max_distance: float = 5) -> float:
        """Menghitung skor berdasarkan jarak (lebih dekat lebih baik)"""
        if distance_km <= 1:
            return 1.0
        elif distance_km <= max_distance:
            return 1.0 - (distance_km / (max_distance * 2))
        else:
            return max(0, 1.0 - (distance_km / (max_distance * 3)))
    
    def recommend_places(
        self,
        user_location: Tuple[float, float],
        preferences: Dict
    ) -> List[Dict]:
        """
        Merekomendasikan tempat belajar berdasarkan preferensi pengguna
        
        Args:
            user_location: Tuple (latitude, longitude)
            preferences: Dict dengan kunci:
                - noise_level: str ('sangat_senyap' sampai 'sangat_ramai')
                - internet_speed: str ('tidak_perlu' sampai 'sangat_cepat')
                - preferred_time: str ('pagi', 'siang', 'malam', 'seharian')
                - max_budget: int (dalam Rupiah)
                - comfort_level: str ('minimal' sampai 'premium')
                - facilities: List[str]
                - max_distance: float (dalam km)
                - place_type: str atau List[str]
        
        Returns:
            List[Dict] berisi tempat-tempat yang direkomendasikan dengan skor
        """
        results = []
        user_lat, user_lon = user_location
        
        for place in self.study_places:
            # Filter berdasarkan tipe tempat jika ada preferensi
            if 'place_type' in preferences:
                place_types = preferences['place_type']
                if isinstance(place_types, str):
                    place_types = [place_types]
                if place['tipe'] not in place_types:
                    continue
            
            # Hitung skor berbagai aspek
            distance = self.calculate_distance(user_lat, user_lon, place['latitude'], place['longitude'])
            distance_score = self.calculate_distance_score(
                distance, 
                preferences.get('max_distance', 5)
            )
            
            noise_score = self.calculate_noise_score(
                place, 
                preferences.get('noise_level', 'sedang')
            )
            
            internet_score = self.calculate_internet_score(
                place, 
                preferences.get('internet_speed', 'sedang')
            )
            
            budget_score = self.calculate_budget_score(
                place, 
                preferences.get('max_budget', 50000)
            )
            
            comfort_score = self.calculate_comfort_score(
                place, 
                preferences.get('comfort_level', 'standar')
            )
            
            facility_score = self.calculate_facility_score(
                place, 
                preferences.get('facilities', [])
            )
            
            # Cek ketersediaan waktu
            availability = self.check_availability(
                place, 
                preferences.get('preferred_time', 'seharian')
            )
            
            if not availability:
                continue
            
            # Hitung skor akhir (weighted average)
            # Bobot dapat disesuaikan sesuai kebutuhan
            weights = {
                'distance': 0.2,
                'noise': 0.15,
                'internet': 0.15,
                'budget': 0.2,
                'comfort': 0.15,
                'facility': 0.15
            }
            
            final_score = (
                distance_score * weights['distance'] +
                noise_score * weights['noise'] +
                internet_score * weights['internet'] +
                budget_score * weights['budget'] +
                comfort_score * weights['comfort'] +
                facility_score * weights['facility']
            ) * place['rating'] / 5.0  # Kalikan dengan rating asli
            
            results.append({
                'place': place,
                'final_score': final_score,
                'distance_km': distance,
                'component_scores': {
                    'distance': distance_score,
                    'noise': noise_score,
                    'internet': internet_score,
                    'budget': budget_score,
                    'comfort': comfort_score,
                    'facility': facility_score
                }
            })
        
        # Sort berdasarkan skor (tertinggi pertama)
        results.sort(key=lambda x: x['final_score'], reverse=True)
        return results
    
    def get_nearby_places(
        self,
        user_location: Tuple[float, float],
        max_distance_km: float = 2
    ) -> List[Dict]:
        """Mendapatkan tempat-tempat terdekat dari lokasi pengguna"""
        nearby = []
        user_lat, user_lon = user_location
        
        for place in self.study_places:
            distance = self.calculate_distance(user_lat, user_lon, place['latitude'], place['longitude'])
            if distance <= max_distance_km:
                nearby.append({
                    'place': place,
                    'distance_km': distance
                })
        
        nearby.sort(key=lambda x: x['distance_km'])
        return nearby
    
    def get_place_by_id(self, place_id: int) -> Dict:
        """Mendapatkan detail tempat belajar berdasarkan ID"""
        for place in self.study_places:
            if place['id'] == place_id:
                return place
        return None
    
    def filter_by_type(self, place_type: str) -> List[Dict]:
        """Filter tempat belajar berdasarkan tipe"""
        return [place for place in self.study_places if place['tipe'] == place_type]
    
    def filter_by_budget(self, max_price: int) -> List[Dict]:
        """Filter tempat belajar berdasarkan budget"""
        return [place for place in self.study_places if place['harga'] <= max_price]
    
    def get_top_rated_places(self, limit: int = 5) -> List[Dict]:
        """Mendapatkan tempat belajar dengan rating terbaik"""
        sorted_places = sorted(self.study_places, key=lambda x: x['rating'], reverse=True)
        return sorted_places[:limit]
    
    def get_most_reviews_places(self, limit: int = 5) -> List[Dict]:
        """Mendapatkan tempat belajar dengan jumlah review terbanyak"""
        sorted_places = sorted(self.study_places, key=lambda x: x['jumlah_reviews'], reverse=True)
        return sorted_places[:limit]
