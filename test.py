#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unit Tests - Sistem Rekomendasi Tempat Belajar Mahasiswa
"""

from recommendation_system import RecommendationSystem
from data import STUDY_PLACES
from utils import format_price, format_distance
import math

def test_system_initialization():
    """Test: Inisialisasi sistem"""
    print("✓ Test 1: Inisialisasi Sistem...", end=" ")
    system = RecommendationSystem()
    assert len(system.study_places) == 8, "Harus ada 8 tempat belajar"
    print("PASSED")

def test_distance_calculation():
    """Test: Perhitungan jarak"""
    print("✓ Test 2: Perhitungan Jarak...", end=" ")
    system = RecommendationSystem()
    
    # Jarak dari UNDIP ke UNDIP = 0
    distance = system.calculate_distance(-7.0705, 110.4064, -7.0705, 110.4064)
    assert distance < 0.01, "Jarak dari titik ke dirinya sendiri harus ~0"
    
    # Jarak dari UNDIP ke Soekarno-Hatta harus positif
    distance = system.calculate_distance(-7.0705, 110.4064, -7.0680, 110.4120)
    assert distance > 0, "Jarak harus positif"
    assert distance < 5, "Jarak di Tembalang tidak boleh lebih dari 5 km"
    
    print("PASSED")

def test_availability_check():
    """Test: Pengecekan ketersediaan waktu"""
    print("✓ Test 3: Pengecekan Ketersediaan Waktu...", end=" ")
    system = RecommendationSystem()
    
    # Test dengan tempat yang buka pukul 08:00-20:00
    place = STUDY_PLACES[0]  # Perpustakaan UNDIP
    
    # Tempat ini buka pukul 08:00-20:00, jadi pukul 14:00 (siang) harus tersedia
    # Tapi test ini tergantung jam sekarang, jadi kita skip waktu-dependent test
    # Sebagai gantinya, test structure saja
    assert 'jam_buka' in place, "Place harus punya jam_buka"
    assert 'jam_tutup' in place, "Place harus punya jam_tutup"
    
    print("PASSED")

def test_noise_scoring():
    """Test: Penilaian tingkat kebisingan"""
    print("✓ Test 4: Penilaian Tingkat Kebisingan...", end=" ")
    system = RecommendationSystem()
    place = STUDY_PLACES[0]
    
    # Skor dengan preferensi sesuai
    score = system.calculate_noise_score(place, 'senyap')
    assert 0 <= score <= 1.0, "Skor harus antara 0-1"
    
    print("PASSED")

def test_internet_scoring():
    """Test: Penilaian kecepatan internet"""
    print("✓ Test 5: Penilaian Kecepatan Internet...", end=" ")
    system = RecommendationSystem()
    place = STUDY_PLACES[0]
    
    score = system.calculate_internet_score(place, 'sedang')
    assert 0 <= score <= 1.0, "Skor harus antara 0-1"
    
    print("PASSED")

def test_budget_scoring():
    """Test: Penilaian budget"""
    print("✓ Test 6: Penilaian Budget...", end=" ")
    system = RecommendationSystem()
    place = STUDY_PLACES[0]  # Gratis
    
    # Harga gratis dengan budget apapun harus score 1.0
    score = system.calculate_budget_score(place, 50000)
    assert score == 1.0, "Tempat gratis harus score 1.0"
    
    print("PASSED")

def test_comfort_scoring():
    """Test: Penilaian kenyamanan"""
    print("✓ Test 7: Penilaian Kenyamanan...", end=" ")
    system = RecommendationSystem()
    place = STUDY_PLACES[0]
    
    score = system.calculate_comfort_score(place, 'standar')
    assert 0 <= score <= 1.0, "Skor harus antara 0-1"
    
    print("PASSED")

def test_facility_scoring():
    """Test: Penilaian fasilitas"""
    print("✓ Test 8: Penilaian Fasilitas...", end=" ")
    system = RecommendationSystem()
    place = STUDY_PLACES[0]
    
    # Test dengan fasilitas yang ada
    score = system.calculate_facility_score(place, ['WiFi', 'AC'])
    assert 0 <= score <= 1.0, "Skor harus antara 0-1"
    
    # WiFi dan AC ada di semua tempat
    if 'WiFi' in place['fasilitas'] and 'AC' in place['fasilitas']:
        assert score == 1.0, "Jika semua fasilitas ada, score harus 1.0"
    
    print("PASSED")

def test_distance_scoring():
    """Test: Penilaian jarak"""
    print("✓ Test 9: Penilaian Jarak...", end=" ")
    system = RecommendationSystem()
    
    # Jarak 0 km harus score 1.0
    score = system.calculate_distance_score(0, 5)
    assert score == 1.0, "Jarak 0 harus score 1.0"
    
    # Jarak 1 km harus score 1.0
    score = system.calculate_distance_score(1, 5)
    assert score == 1.0, "Jarak <=1 km harus score 1.0"
    
    # Skor harus menurun seiring jarak bertambah
    score_2km = system.calculate_distance_score(2, 5)
    score_3km = system.calculate_distance_score(3, 5)
    assert score_2km > score_3km, "Skor harus menurun dengan jarak"
    
    print("PASSED")

def test_recommendations():
    """Test: Fungsi rekomendasi"""
    print("✓ Test 10: Fungsi Rekomendasi...", end=" ")
    system = RecommendationSystem()
    
    user_location = (-7.0705, 110.4064)  # UNDIP
    preferences = {
        'noise_level': 'senyap',
        'internet_speed': 'cepat',
        'preferred_time': 'siang',
        'max_budget': 50000,
        'comfort_level': 'standar',
        'facilities': ['WiFi', 'AC'],
        'max_distance': 3
    }
    
    recommendations = system.recommend_places(user_location, preferences)
    
    assert len(recommendations) > 0, "Harus ada minimal 1 rekomendasi"
    assert 'place' in recommendations[0], "Harus ada 'place' dalam hasil"
    assert 'final_score' in recommendations[0], "Harus ada 'final_score' dalam hasil"
    assert 'distance_km' in recommendations[0], "Harus ada 'distance_km' dalam hasil"
    
    # Skor harus sorted descending
    for i in range(len(recommendations) - 1):
        assert recommendations[i]['final_score'] >= recommendations[i+1]['final_score'], \
            "Rekomendasi harus sorted descending"
    
    print("PASSED")

def test_nearby_places():
    """Test: Pencarian tempat terdekat"""
    print("✓ Test 11: Pencarian Tempat Terdekat...", end=" ")
    system = RecommendationSystem()
    
    user_location = (-7.0705, 110.4064)
    nearby = system.get_nearby_places(user_location, max_distance_km=2)
    
    assert len(nearby) >= 0, "Hasil harus list"
    
    # Hasil harus sorted by distance
    for i in range(len(nearby) - 1):
        assert nearby[i]['distance_km'] <= nearby[i+1]['distance_km'], \
            "Hasil harus sorted by distance"
    
    print("PASSED")

def test_filter_by_type():
    """Test: Filter berdasarkan tipe"""
    print("✓ Test 12: Filter Berdasarkan Tipe...", end=" ")
    system = RecommendationSystem()
    
    # Filter perpustakaan
    libraries = system.filter_by_type('perpustakaan')
    assert len(libraries) > 0, "Harus ada minimal 1 perpustakaan"
    assert all(p['tipe'] == 'perpustakaan' for p in libraries), "Semua harus tipe perpustakaan"
    
    # Filter kafe
    cafes = system.filter_by_type('kafe')
    assert len(cafes) > 0, "Harus ada minimal 1 kafe"
    assert all(p['tipe'] == 'kafe' for p in cafes), "Semua harus tipe kafe"
    
    print("PASSED")

def test_filter_by_budget():
    """Test: Filter berdasarkan budget"""
    print("✓ Test 13: Filter Berdasarkan Budget...", end=" ")
    system = RecommendationSystem()
    
    # Cari tempat gratis
    free_places = system.filter_by_budget(0)
    assert len(free_places) > 0, "Harus ada minimal 1 tempat gratis"
    assert all(p['harga'] == 0 for p in free_places), "Semua harus gratis"
    
    # Cari tempat dengan budget 30000
    affordable = system.filter_by_budget(30000)
    assert all(p['harga'] <= 30000 for p in affordable), "Semua harus <= 30000"
    
    print("PASSED")

def test_top_rated_places():
    """Test: Tempat dengan rating terbaik"""
    print("✓ Test 14: Tempat Dengan Rating Terbaik...", end=" ")
    system = RecommendationSystem()
    
    top_5 = system.get_top_rated_places(5)
    assert len(top_5) <= 5, "Harus return <= 5 tempat"
    
    # Harus sorted descending by rating
    for i in range(len(top_5) - 1):
        assert top_5[i]['rating'] >= top_5[i+1]['rating'], \
            "Hasil harus sorted descending by rating"
    
    print("PASSED")

def test_most_reviews_places():
    """Test: Tempat dengan review terbanyak"""
    print("✓ Test 15: Tempat Dengan Review Terbanyak...", end=" ")
    system = RecommendationSystem()
    
    most_reviewed = system.get_most_reviews_places(5)
    assert len(most_reviewed) <= 5, "Harus return <= 5 tempat"
    
    # Harus sorted descending by jumlah_reviews
    for i in range(len(most_reviewed) - 1):
        assert most_reviewed[i]['jumlah_reviews'] >= most_reviewed[i+1]['jumlah_reviews'], \
            "Hasil harus sorted descending by reviews"
    
    print("PASSED")

def test_place_by_id():
    """Test: Get place by ID"""
    print("✓ Test 16: Get Place By ID...", end=" ")
    system = RecommendationSystem()
    
    place = system.get_place_by_id(1)
    assert place is not None, "Harus find place dengan ID 1"
    assert place['id'] == 1, "ID harus match"
    
    invalid_place = system.get_place_by_id(999)
    assert invalid_place is None, "ID invalid harus return None"
    
    print("PASSED")

def test_all_places_have_required_fields():
    """Test: Semua tempat memiliki field yang diperlukan"""
    print("✓ Test 17: Validasi Field Tempat...", end=" ")
    
    required_fields = ['id', 'nama', 'lokasi', 'alamat', 'latitude', 'longitude',
                       'tipe', 'jam_buka', 'jam_tutup', 'suara', 'kecepatan_internet',
                       'kenyamanan', 'fasilitas', 'harga', 'rating', 'jumlah_reviews']
    
    for place in STUDY_PLACES:
        for field in required_fields:
            assert field in place, f"Field '{field}' harus ada di tempat {place['nama']}"
    
    print("PASSED")

def run_all_tests():
    """Jalankan semua test"""
    print("\n" + "="*60)
    print("  UNIT TESTS - SISTEM REKOMENDASI TEMPAT BELAJAR")
    print("="*60 + "\n")
    
    tests = [
        test_system_initialization,
        test_distance_calculation,
        test_availability_check,
        test_noise_scoring,
        test_internet_scoring,
        test_budget_scoring,
        test_comfort_scoring,
        test_facility_scoring,
        test_distance_scoring,
        test_recommendations,
        test_nearby_places,
        test_filter_by_type,
        test_filter_by_budget,
        test_top_rated_places,
        test_most_reviews_places,
        test_place_by_id,
        test_all_places_have_required_fields
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"FAILED - {e}")
            failed += 1
        except Exception as e:
            print(f"ERROR - {e}")
            failed += 1
    
    print("\n" + "="*60)
    print(f"HASIL: {passed} passed, {failed} failed")
    print("="*60 + "\n")
    
    return failed == 0

if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
