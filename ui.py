import os
import sys
from typing import Dict, Tuple
from recommendation_system import RecommendationSystem
from utils import (
    format_price, format_distance, is_open_now, 
    get_place_info_summary, get_place_quality_badges,
    get_recommendations_for_profile, print_separator, print_header
)

class UserInterface:
    """Interface CLI untuk Sistem Rekomendasi Tempat Belajar"""
    
    def __init__(self):
        self.recommendation_system = RecommendationSystem()
        self.user_location = (-7.0720, 110.4090)  # Default: Central Tembalang
    
    def clear_screen(self):
        """Membersihkan layar terminal"""
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def display_welcome(self):
        """Menampilkan halaman sambutan"""
        self.clear_screen()
        print_header("SISTEM REKOMENDASI TEMPAT BELAJAR MAHASISWA")
        print("\n📍 BERBASIS PREFERENSI DAN LOKASI - AREA TEMBALANG\n")
        print("Selamat datang! Program ini akan membantu Anda menemukan tempat belajar")
        print("yang paling sesuai dengan preferensi dan kebutuhan Anda.\n")
    
    def get_user_location(self) -> Tuple[float, float]:
        """Meminta input lokasi pengguna"""
        print("\n" + "="*60)
        print("MASUKKAN LOKASI ANDA")
        print("="*60)
        print("\nOpsi predefined:")
        print("1. Universitas Diponegoro Tembalang (-7.0705, 110.4064)")
        print("2. Jl. Prof. Hamka (-7.0735, 110.4085)")
        print("3. Jl. Soekarno-Hatta (-7.0680, 110.4120)")
        print("4. Masukkan koordinat manual")
        
        choice = input("\nPilih opsi (1-4): ").strip()
        
        locations = {
            '1': (-7.0705, 110.4064),
            '2': (-7.0735, 110.4085),
            '3': (-7.0680, 110.4120)
        }
        
        if choice in locations:
            return locations[choice]
        elif choice == '4':
            try:
                lat = float(input("Masukkan latitude: "))
                lon = float(input("Masukkan longitude: "))
                return (lat, lon)
            except ValueError:
                print("❌ Input tidak valid. Menggunakan lokasi default.")
                return self.user_location
        else:
            print("❌ Pilihan tidak valid. Menggunakan lokasi default.")
            return self.user_location
    
    def get_preferences_from_user(self) -> Dict:
        """Meminta preferensi dari pengguna secara interaktif"""
        preferences = {}
        
        print("\n" + "="*60)
        print("ATUR PREFERENSI ANDA")
        print("="*60)
        
        # Pilih profil atau custom
        print("\nPilih profil pengguna:")
        print("1. Programmer")
        print("2. Mahasiswa Umum")
        print("3. Pelajar Hemat")
        print("4. Profesional Sibuk")
        print("5. Kelompok Belajar")
        print("6. Custom Preferences")
        
        profile_choice = input("\nPilih opsi (1-6): ").strip()
        
        profiles_map = {
            '1': 'programmer',
            '2': 'mahasiswa_umum',
            '3': 'pelajar_hemat',
            '4': 'profesional_sibuk',
            '5': 'kelompok_belajar'
        }
        
        if profile_choice in profiles_map:
            preferences = get_recommendations_for_profile(profiles_map[profile_choice])
            print(f"\n✅ Profil '{profiles_map[profile_choice]}' dipilih!")
            return preferences
        
        # Custom preferences
        print("\n--- Tingkat Kebisingan ---")
        print("1. Sangat Senyap (1-3)")
        print("2. Senyap (3-5)")
        print("3. Sedang (5-7)")
        print("4. Ramai (7-9)")
        print("5. Sangat Ramai (9-10)")
        noise_choice = input("Pilih (1-5) [default: 3]: ").strip() or '3'
        noise_map = {'1': 'sangat_senyap', '2': 'senyap', '3': 'sedang', '4': 'ramai', '5': 'sangat_ramai'}
        preferences['noise_level'] = noise_map.get(noise_choice, 'sedang')
        
        print("\n--- Kecepatan Internet ---")
        print("1. Tidak perlu")
        print("2. Lambat")
        print("3. Sedang")
        print("4. Cepat")
        print("5. Sangat Cepat")
        internet_choice = input("Pilih (1-5) [default: 3]: ").strip() or '3'
        internet_map = {'1': 'tidak_perlu', '2': 'lambat', '3': 'sedang', '4': 'cepat', '5': 'sangat_cepat'}
        preferences['internet_speed'] = internet_map.get(internet_choice, 'sedang')
        
        print("\n--- Waktu Belajar Pilihan ---")
        print("1. Pagi (06:00-11:00)")
        print("2. Siang (11:00-17:00)")
        print("3. Malam (17:00-23:00)")
        print("4. Seharian")
        time_choice = input("Pilih (1-4) [default: 4]: ").strip() or '4'
        time_map = {'1': 'pagi', '2': 'siang', '3': 'malam', '4': 'seharian'}
        preferences['preferred_time'] = time_map.get(time_choice, 'seharian')
        
        print("\n--- Budget Maksimal (Rp) ---")
        budget = input("Masukkan budget (default: 50000): ").strip() or '50000'
        try:
            preferences['max_budget'] = int(budget)
        except ValueError:
            preferences['max_budget'] = 50000
        
        print("\n--- Tingkat Kenyamanan ---")
        print("1. Minimal")
        print("2. Standar")
        print("3. Tinggi")
        print("4. Premium")
        comfort_choice = input("Pilih (1-4) [default: 2]: ").strip() or '2'
        comfort_map = {'1': 'minimal', '2': 'standar', '3': 'tinggi', '4': 'premium'}
        preferences['comfort_level'] = comfort_map.get(comfort_choice, 'standar')
        
        print("\n--- Fasilitas Penting ---")
        print("Pilih fasilitas yang penting (pisahkan dengan koma)")
        print("Opsi: WiFi, AC, Toilet, Power Outlet, Makanan & Minuman, Private Room")
        facilities = input("Masukkan fasilitas: ").strip()
        if facilities:
            preferences['facilities'] = [f.strip() for f in facilities.split(',')]
        else:
            preferences['facilities'] = ['WiFi', 'AC']
        
        print("\n--- Jarak Maksimal (km) ---")
        distance = input("Masukkan jarak maksimal (default: 3): ").strip() or '3'
        try:
            preferences['max_distance'] = float(distance)
        except ValueError:
            preferences['max_distance'] = 3.0
        
        return preferences
    
    def display_recommendations(self, recommendations: list, show_scores: bool = True):
        """Menampilkan hasil rekomendasi"""
        if not recommendations:
            print("\n❌ Tidak ada tempat belajar yang sesuai dengan preferensi Anda.")
            return
        
        print_header("HASIL REKOMENDASI", 60)
        
        for idx, rec in enumerate(recommendations, 1):
            place = rec['place']
            score = rec['final_score']
            distance = rec['distance_km']
            
            print(f"\n{idx}. {place['nama']}")
            print("-" * 60)
            print(f"   📍 Lokasi: {place['alamat']}")
            print(f"   💰 Harga: {format_price(place['harga'])}")
            print(f"   ⭐ Rating: {place['rating']}/5.0 ({place['jumlah_reviews']} reviews)")
            print(f"   📏 Jarak: {format_distance(distance)}")
            print(f"   🕐 Jam: {place['jam_buka']} - {place['jam_tutup']}", end="")
            
            if is_open_now(place['jam_buka'], place['jam_tutup']):
                print(" ✅ BUKA SEKARANG")
            else:
                print(" 🔴 TUTUP")
            
            if show_scores:
                print(f"\n   Skor: {score:.2%}")
            
            # Badges
            badges = get_place_quality_badges(place)
            if badges:
                print(f"   {' | '.join(badges)}")
            
            print(f"\n   Fasilitas: {', '.join(place['fasilitas'][:4])}")
            if len(place['fasilitas']) > 4:
                print(f"              {', '.join(place['fasilitas'][4:])}")
    
    def display_place_details(self, place: Dict):
        """Menampilkan detail lengkap tempat belajar"""
        self.clear_screen()
        print_header(place['nama'], 60)
        
        print(f"\nAlamat: {place['alamat']}")
        print(f"Tipe: {place['tipe'].upper()}")
        print(f"Jam Operasional: {place['jam_buka']} - {place['jam_tutup']}")
        print(f"\nHarga: {format_price(place['harga'])}")
        print(f"Rating: ⭐ {place['rating']}/5.0")
        print(f"Jumlah Reviews: {place['jumlah_reviews']}")
        
        print(f"\n--- Kualitas Fasilitas ---")
        print(f"Tingkat Kebisingan: {'🔇' * (11 - place['suara'])} {place['suara']}/10")
        print(f"Kecepatan Internet: {'⚡' * place['kecepatan_internet']} {place['kecepatan_internet']}/10")
        print(f"Kenyamanan: {'🪑' * place['kenyamanan']} {place['kenyamanan']}/10")
        
        print(f"\n--- Fasilitas ---")
        for facility in place['fasilitas']:
            print(f"✓ {facility}")
        
        badges = get_place_quality_badges(place)
        if badges:
            print(f"\n--- Badge ---")
            for badge in badges:
                print(f"✓ {badge}")
    
    def show_nearby_places(self):
        """Menampilkan tempat-tempat terdekat"""
        print_header("TEMPAT BELAJAR TERDEKAT", 60)
        
        distance = input("\nMasukkan jarak maksimal (km) [default: 2]: ").strip() or '2'
        try:
            max_distance = float(distance)
        except ValueError:
            max_distance = 2.0
        
        nearby = self.recommendation_system.get_nearby_places(self.user_location, max_distance)
        
        if not nearby:
            print(f"\n❌ Tidak ada tempat belajar dalam jarak {max_distance} km dari lokasi Anda.")
            return
        
        for idx, item in enumerate(nearby, 1):
            place = item['place']
            dist = item['distance_km']
            print(f"\n{idx}. {place['nama']}")
            print(f"   📍 {place['alamat']}")
            print(f"   📏 Jarak: {format_distance(dist)}")
            print(f"   ⭐ Rating: {place['rating']}/5.0")
    
    def show_filtered_results(self):
        """Menampilkan hasil filter"""
        print_header("FILTER TEMPAT BELAJAR", 60)
        
        print("\nOpsi filter:")
        print("1. Berdasarkan Tipe")
        print("2. Berdasarkan Budget")
        print("3. Rating Terbaik")
        print("4. Review Terbanyak")
        
        choice = input("\nPilih opsi (1-4): ").strip()
        
        if choice == '1':
            print("\nTipe tempat: perpustakaan, kafe, study_space, lab, komunitas, outdoor")
            place_type = input("Masukkan tipe: ").strip()
            results = self.recommendation_system.filter_by_type(place_type)
        elif choice == '2':
            budget = input("Masukkan budget maksimal (Rp): ").strip()
            try:
                max_price = int(budget)
                results = self.recommendation_system.filter_by_budget(max_price)
            except ValueError:
                print("❌ Input tidak valid")
                return
        elif choice == '3':
            results = self.recommendation_system.get_top_rated_places(10)
        elif choice == '4':
            results = self.recommendation_system.get_most_reviews_places(10)
        else:
            print("❌ Pilihan tidak valid")
            return
        
        if not results:
            print("\n❌ Tidak ada hasil yang sesuai.")
            return
        
        print(f"\n--- Hasil ({len(results)} tempat ditemukan) ---\n")
        for idx, place in enumerate(results, 1):
            print(f"{idx}. {place['nama']}")
            print(f"   💰 {format_price(place['harga'])} | ⭐ {place['rating']}/5.0")
    
    def run(self):
        """Menjalankan aplikasi utama"""
        self.display_welcome()
        
        while True:
            print("\n" + "="*60)
            print("MENU UTAMA")
            print("="*60)
            print("\n1. Dapatkan Rekomendasi (dengan preferensi)")
            print("2. Tampilkan Tempat Terdekat")
            print("3. Filter Tempat Belajar")
            print("4. Lihat Detail Tempat")
            print("5. Pengaturan Lokasi")
            print("6. Keluar")
            
            choice = input("\nPilih menu (1-6): ").strip()
            
            if choice == '1':
                self.user_location = self.get_user_location()
                preferences = self.get_preferences_from_user()
                
                print("\n⏳ Memproses rekomendasi...")
                recommendations = self.recommendation_system.recommend_places(
                    self.user_location,
                    preferences
                )
                
                if recommendations:
                    self.display_recommendations(recommendations[:10])
                    
                    # Opsi lihat detail
                    detail_choice = input("\nLihat detail tempat? (y/n): ").strip().lower()
                    if detail_choice == 'y':
                        try:
                            place_num = int(input("Nomor tempat (1-10): ").strip())
                            if 1 <= place_num <= len(recommendations):
                                place = recommendations[place_num - 1]['place']
                                self.display_place_details(place)
                                input("\nTekan Enter untuk kembali...")
                        except (ValueError, IndexError):
                            print("❌ Input tidak valid")
                else:
                    print("\n❌ Tidak ada rekomendasi yang sesuai dengan preferensi Anda.")
            
            elif choice == '2':
                self.user_location = self.get_user_location()
                self.show_nearby_places()
            
            elif choice == '3':
                self.show_filtered_results()
            
            elif choice == '4':
                try:
                    place_id = int(input("\nMasukkan ID tempat (1-8): ").strip())
                    place = self.recommendation_system.get_place_by_id(place_id)
                    if place:
                        self.display_place_details(place)
                        input("\nTekan Enter untuk kembali...")
                    else:
                        print("❌ ID tempat tidak ditemukan")
                except ValueError:
                    print("❌ Input tidak valid")
            
            elif choice == '5':
                self.user_location = self.get_user_location()
                print(f"\n✅ Lokasi diperbarui: ({self.user_location[0]}, {self.user_location[1]})")
            
            elif choice == '6':
                print("\n👋 Terima kasih telah menggunakan Sistem Rekomendasi Tempat Belajar!")
                print("Selamat belajar di Tembalang!\n")
                break
            
            else:
                print("\n❌ Pilihan tidak valid. Silakan coba lagi.")
