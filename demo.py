#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script Demo - Sistem Rekomendasi Tempat Belajar Mahasiswa
Menunjukkan penggunaan API recommendation system secara programmatik
"""

from recommendation_system import RecommendationSystem
from utils import format_price, format_distance, print_header, get_place_quality_badges
from config import PRESET_LOCATIONS

def demo_basic_recommendation():
    """Demo 1: Rekomendasi Dasar"""
    print_header("DEMO 1: REKOMENDASI DASAR", 60)
    
    system = RecommendationSystem()
    
    # Lokasi user: di sekitar UNDIP
    user_location = (PRESET_LOCATIONS['undip']['latitude'], 
                     PRESET_LOCATIONS['undip']['longitude'])
    
    # Preferensi sederhana
    preferences = {
        'noise_level': 'sunyi',
        'internet_speed': 'cepat',
        'preferred_time': 'siang',
        'max_budget': 50000,
        'comfort_level': 'standar',
        'facilities': ['WiFi', 'AC'],
        'max_distance': 3
    }
    
    print("📍 Lokasi: UNDIP Tembalang")
    print("🎯 Preferensi: Tempat sunyi, internet cepat, pukul siang")
    print()
    
    recommendations = system.recommend_places(user_location, preferences)
    
    # Tampilkan top 5
    for idx, rec in enumerate(recommendations[:5], 1):
        place = rec['place']
        score = rec['final_score']
        distance = rec['distance_km']
        
        print(f"{idx}. {place['nama']}")
        print(f"   Skor: {score:.2%} | Jarak: {format_distance(distance)}")
        print(f"   Harga: {format_price(place['harga'])} | Rating: {place['rating']}/5.0")
        print()

def demo_nearby_places():
    """Demo 2: Tempat Terdekat"""
    print_header("DEMO 2: TEMPAT BELAJAR TERDEKAT", 60)
    
    system = RecommendationSystem()
    
    # Lokasi user di pusat Tembalang
    user_location = (PRESET_LOCATIONS['soekarno_hatta']['latitude'],
                     PRESET_LOCATIONS['soekarno_hatta']['longitude'])
    
    print("📍 Lokasi: Jl. Soekarno-Hatta")
    print("🔍 Mencari tempat dalam radius 1.5 km\n")
    
    nearby = system.get_nearby_places(user_location, max_distance_km=1.5)
    
    for idx, item in enumerate(nearby, 1):
        place = item['place']
        distance = item['distance_km']
        
        print(f"{idx}. {place['nama']}")
        print(f"   📏 Jarak: {format_distance(distance)}")
        print(f"   ⭐ Rating: {place['rating']}/5.0")
        print()

def demo_filter_by_type():
    """Demo 3: Filter Berdasarkan Tipe"""
    print_header("DEMO 3: FILTER BERDASARKAN TIPE TEMPAT", 60)
    
    system = RecommendationSystem()
    
    types_to_demo = ['perpustakaan', 'kafe', 'lab']
    
    for place_type in types_to_demo:
        results = system.filter_by_type(place_type)
        print(f"\n🏷️ Tipe: {place_type.upper()} ({len(results)} tempat)")
        
        for place in results:
            print(f"   • {place['nama']} - {format_price(place['harga'])}")

def demo_filter_by_budget():
    """Demo 4: Filter Berdasarkan Budget"""
    print_header("DEMO 4: FILTER BERDASARKAN BUDGET", 60)
    
    system = RecommendationSystem()
    
    budgets = [0, 25000, 50000]
    
    for budget in budgets:
        results = system.filter_by_budget(budget)
        print(f"\n💰 Budget Maksimal: {format_price(budget)} ({len(results)} tempat)")
        
        for place in results[:3]:  # Tampilkan 3 teratas
            print(f"   • {place['nama']} - {format_price(place['harga'])}")

def demo_top_rated():
    """Demo 5: Tempat dengan Rating Terbaik"""
    print_header("DEMO 5: TEMPAT DENGAN RATING TERBAIK", 60)
    
    system = RecommendationSystem()
    
    top_places = system.get_top_rated_places(limit=5)
    
    for idx, place in enumerate(top_places, 1):
        print(f"{idx}. {place['nama']}")
        print(f"   ⭐ {place['rating']}/5.0 ({place['jumlah_reviews']} reviews)")
        print()

def demo_detailed_place():
    """Demo 6: Detail Lengkap Tempat"""
    print_header("DEMO 6: DETAIL LENGKAP TEMPAT BELAJAR", 60)
    
    system = RecommendationSystem()
    
    # Ambil detail tempat ID 4 (Study Space Tembalang Hub)
    place = system.get_place_by_id(4)
    
    if place:
        print(f"NAMA: {place['nama']}")
        print(f"ALAMAT: {place['alamat']}")
        print(f"TIPE: {place['tipe']}")
        print()
        
        print("📋 INFORMASI DASAR:")
        print(f"  Jam Buka: {place['jam_buka']} - {place['jam_tutup']}")
        print(f"  Harga: {format_price(place['harga'])}")
        print(f"  Rating: ⭐ {place['rating']}/5.0 ({place['jumlah_reviews']} reviews)")
        print()
        
        print("📊 KUALITAS FASILITAS:")
        print(f"  Tingkat Kebisingan: {place['suara']}/10", end="")
        print(f"🔇 Senyap" if place['suara'] <= 3 else f"🔕 Agak Senyap" if place['suara'] <= 5 else f"🔊 Ramai")
        print(f"  Kecepatan Internet: {place['kecepatan_internet']}/10", end="")
        print(" ⚡ CEPAT" if place['kecepatan_internet'] >= 8 else "")
        print(f"  Kenyamanan: {place['kenyamanan']}/10", end="")
        print(" 🪑 NYAMAN" if place['kenyamanan'] >= 8 else "")
        print()
        
        print("✨ FASILITAS:")
        for facility in place['fasilitas']:
            print(f"  ✓ {facility}")
        print()
        
        badges = get_place_quality_badges(place)
        if badges:
            print("🏅 BADGE KUALITAS:")
            for badge in badges:
                print(f"  {badge}")

def demo_distance_calculation():
    """Demo 7: Perhitungan Jarak"""
    print_header("DEMO 7: PERHITUNGAN JARAK ANTAR LOKASI", 60)
    
    system = RecommendationSystem()
    
    locations = {
        'UNDIP': (PRESET_LOCATIONS['undip']['latitude'], 
                  PRESET_LOCATIONS['undip']['longitude']),
        'Prof. Hamka': (PRESET_LOCATIONS['prof_hamka']['latitude'],
                        PRESET_LOCATIONS['prof_hamka']['longitude']),
        'Soekarno-Hatta': (PRESET_LOCATIONS['soekarno_hatta']['latitude'],
                           PRESET_LOCATIONS['soekarno_hatta']['longitude'])
    }
    
    loc_names = list(locations.keys())
    
    print("Jarak antara lokasi-lokasi di Tembalang:\n")
    
    for i, loc1 in enumerate(loc_names):
        for loc2 in loc_names[i+1:]:
            lat1, lon1 = locations[loc1]
            lat2, lon2 = locations[loc2]
            
            distance = system.calculate_distance(lat1, lon1, lat2, lon2)
            print(f"{loc1} ↔ {loc2}: {format_distance(distance)}")

def demo_combined_analysis():
    """Demo 8: Analisis Gabungan"""
    print_header("DEMO 8: ANALISIS GABUNGAN UNTUK BERBAGAI PROFIL", 60)
    
    system = RecommendationSystem()
    user_location = (PRESET_LOCATIONS['undip']['latitude'],
                     PRESET_LOCATIONS['undip']['longitude'])
    
    profiles = {
        'Programmer': {
            'noise_level': 'sunyi',
            'internet_speed': 'sangat_cepat',
            'preferred_time': 'siang',
            'max_budget': 50000,
            'comfort_level': 'tinggi',
            'facilities': ['WiFi', 'Power Outlet', 'AC'],
            'max_distance': 3
        },
        'Pelajar Hemat': {
            'noise_level': 'sunyi',
            'internet_speed': 'sedang',
            'preferred_time': 'malam',
            'max_budget': 0,
            'comfort_level': 'minimal',
            'facilities': ['WiFi'],
            'max_distance': 5
        },
        'Kelompok Belajar': {
            'noise_level': 'ramai',
            'internet_speed': 'cepat',
            'preferred_time': 'siang',
            'max_budget': 50000,
            'comfort_level': 'tinggi',
            'facilities': ['Whiteboard', 'WiFi'],
            'max_distance': 3
        }
    }
    
    for profile_name, preferences in profiles.items():
        recommendations = system.recommend_places(user_location, preferences)
        
        print(f"\n👤 PROFIL: {profile_name}")
        print(f"   Rekomendasi Teratas: {recommendations[0]['place']['nama']}")
        print(f"   Skor: {recommendations[0]['final_score']:.2%}")
        print(f"   Harga: {format_price(recommendations[0]['place']['harga'])}")

def run_all_demos():
    """Jalankan semua demo"""
    demos = [
        demo_basic_recommendation,
        demo_nearby_places,
        demo_filter_by_type,
        demo_filter_by_budget,
        demo_top_rated,
        demo_detailed_place,
        demo_distance_calculation,
        demo_combined_analysis
    ]
    
    for idx, demo_func in enumerate(demos, 1):
        try:
            demo_func()
            print("\n" + "="*60 + "\n")
        except Exception as e:
            print(f"❌ Error dalam demo {idx}: {e}\n")
        
        if idx < len(demos):
            input("Tekan Enter untuk demo berikutnya...")

if __name__ == "__main__":
    print("\n" + "="*60)
    print("  DEMO SISTEM REKOMENDASI TEMPAT BELAJAR MAHASISWA")
    print("="*60 + "\n")
    
    print("Menu Demo:")
    print("1. Jalankan semua demo")
    print("2. Demo 1: Rekomendasi Dasar")
    print("3. Demo 2: Tempat Terdekat")
    print("4. Demo 3: Filter Tipe")
    print("5. Demo 4: Filter Budget")
    print("6. Demo 5: Rating Terbaik")
    print("7. Demo 6: Detail Tempat")
    print("8. Demo 7: Perhitungan Jarak")
    print("9. Demo 8: Analisis Profil")
    
    choice = input("\nPilih demo (1-9): ").strip()
    
    demos_map = {
        '1': run_all_demos,
        '2': demo_basic_recommendation,
        '3': demo_nearby_places,
        '4': demo_filter_by_type,
        '5': demo_filter_by_budget,
        '6': demo_top_rated,
        '7': demo_detailed_place,
        '8': demo_distance_calculation,
        '9': demo_combined_analysis
    }
    
    demo = demos_map.get(choice)
    if demo:
        demo()
        print("\n✅ Demo selesai!")
    else:
        print("❌ Pilihan tidak valid")
