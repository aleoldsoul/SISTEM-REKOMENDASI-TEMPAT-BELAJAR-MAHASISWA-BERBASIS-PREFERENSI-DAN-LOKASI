#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Flask Web Application - Sistem Rekomendasi Tempat Belajar Mahasiswa
"""

from flask import Flask, render_template, request, jsonify
from recommendation_system import RecommendationSystem
from utils import format_price, format_distance, get_place_quality_badges
from config import PRESET_LOCATIONS
import json

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False  # Support Unicode

# Initialize recommendation system
recommendation_system = RecommendationSystem()

@app.route('/')
def index():
    """Halaman utama"""
    return render_template('index.html')

@app.route('/api/recommendations', methods=['POST'])
def get_recommendations():
    """API endpoint untuk mendapatkan rekomendasi"""
    try:
        data = request.json
        
        # Parse user location
        user_lat = float(data.get('latitude', -7.0720))
        user_lon = float(data.get('longitude', 110.4090))
        user_location = (user_lat, user_lon)
        
        # Parse preferences
        preferences = {
            'noise_level': data.get('noise_level', 'sedang'),
            'internet_speed': data.get('internet_speed', 'sedang'),
            'preferred_time': data.get('preferred_time', 'seharian'),
            'max_budget': int(data.get('max_budget', 50000)),
            'comfort_level': data.get('comfort_level', 'standar'),
            'facilities': data.get('facilities', ['WiFi', 'AC']),
            'max_distance': float(data.get('max_distance', 3))
        }
        
        # Filter by type if specified
        if data.get('place_type') and data.get('place_type') != 'semua':
            preferences['place_type'] = data.get('place_type')
        
        # Get recommendations
        recommendations = recommendation_system.recommend_places(user_location, preferences)
        
        # Format response
        results = []
        for rec in recommendations[:10]:  # Top 10
            place = rec['place']
            badges = get_place_quality_badges(place)
            
            results.append({
                'id': place['id'],
                'nama': place['nama'],
                'alamat': place['alamat'],
                'tipe': place['tipe'],
                'latitude': place['latitude'],
                'longitude': place['longitude'],
                'harga': place['harga'],
                'harga_format': format_price(place['harga']),
                'rating': place['rating'],
                'jumlah_reviews': place['jumlah_reviews'],
                'jam_buka': place['jam_buka'],
                'jam_tutup': place['jam_tutup'],
                'suara': place['suara'],
                'kecepatan_internet': place['kecepatan_internet'],
                'kenyamanan': place['kenyamanan'],
                'fasilitas': place['fasilitas'],
                'distance_km': rec['distance_km'],
                'distance_format': format_distance(rec['distance_km']),
                'final_score': round(rec['final_score'] * 100, 2),
                'badges': badges,
                'component_scores': {
                    'distance': round(rec['component_scores']['distance'] * 100, 2),
                    'noise': round(rec['component_scores']['noise'] * 100, 2),
                    'internet': round(rec['component_scores']['internet'] * 100, 2),
                    'budget': round(rec['component_scores']['budget'] * 100, 2),
                    'comfort': round(rec['component_scores']['comfort'] * 100, 2),
                    'facility': round(rec['component_scores']['facility'] * 100, 2)
                }
            })
        
        return jsonify({
            'success': True,
            'count': len(results),
            'recommendations': results
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/nearby', methods=['POST'])
def get_nearby():
    """API endpoint untuk mendapatkan tempat terdekat"""
    try:
        data = request.json
        
        user_lat = float(data.get('latitude', -7.0720))
        user_lon = float(data.get('longitude', 110.4090))
        user_location = (user_lat, user_lon)
        max_distance = float(data.get('max_distance', 2))
        
        nearby = recommendation_system.get_nearby_places(user_location, max_distance)
        
        results = []
        for item in nearby:
            place = item['place']
            results.append({
                'id': place['id'],
                'nama': place['nama'],
                'alamat': place['alamat'],
                'tipe': place['tipe'],
                'latitude': place['latitude'],
                'longitude': place['longitude'],
                'rating': place['rating'],
                'distance_km': item['distance_km'],
                'distance_format': format_distance(item['distance_km']),
                'harga_format': format_price(place['harga'])
            })
        
        return jsonify({
            'success': True,
            'count': len(results),
            'nearby': results
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/place/<int:place_id>', methods=['GET'])
def get_place_detail(place_id):
    """API endpoint untuk mendapatkan detail tempat"""
    try:
        place = recommendation_system.get_place_by_id(place_id)
        
        if not place:
            return jsonify({
                'success': False,
                'error': 'Tempat tidak ditemukan'
            }), 404
        
        badges = get_place_quality_badges(place)
        
        return jsonify({
            'success': True,
            'place': {
                'id': place['id'],
                'nama': place['nama'],
                'lokasi': place['lokasi'],
                'alamat': place['alamat'],
                'tipe': place['tipe'],
                'latitude': place['latitude'],
                'longitude': place['longitude'],
                'jam_buka': place['jam_buka'],
                'jam_tutup': place['jam_tutup'],
                'harga': place['harga'],
                'harga_format': format_price(place['harga']),
                'rating': place['rating'],
                'jumlah_reviews': place['jumlah_reviews'],
                'suara': place['suara'],
                'kecepatan_internet': place['kecepatan_internet'],
                'kenyamanan': place['kenyamanan'],
                'fasilitas': place['fasilitas'],
                'badges': badges
            }
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/places/filter', methods=['POST'])
def filter_places():
    """API endpoint untuk filter tempat"""
    try:
        data = request.json
        filter_type = data.get('filter_type')
        filter_value = data.get('filter_value')
        
        if filter_type == 'type':
            results = recommendation_system.filter_by_type(filter_value)
        elif filter_type == 'budget':
            results = recommendation_system.filter_by_budget(int(filter_value))
        elif filter_type == 'top_rated':
            results = recommendation_system.get_top_rated_places(10)
        elif filter_type == 'most_reviewed':
            results = recommendation_system.get_most_reviews_places(10)
        else:
            return jsonify({
                'success': False,
                'error': 'Filter type tidak valid'
            }), 400
        
        formatted_results = []
        for place in results:
            formatted_results.append({
                'id': place['id'],
                'nama': place['nama'],
                'alamat': place['alamat'],
                'rating': place['rating'],
                'harga_format': format_price(place['harga']),
                'jumlah_reviews': place['jumlah_reviews']
            })
        
        return jsonify({
            'success': True,
            'count': len(formatted_results),
            'results': formatted_results
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/preset-locations', methods=['GET'])
def get_preset_locations():
    """API endpoint untuk mendapatkan lokasi preset"""
    locations = []
    for key, location in PRESET_LOCATIONS.items():
        locations.append({
            'id': key,
            'name': location['name'],
            'latitude': location['latitude'],
            'longitude': location['longitude']
        })
    
    return jsonify({
        'success': True,
        'locations': locations
    })

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """API endpoint untuk statistik sistem"""
    places = recommendation_system.study_places
    
    type_count = {}
    for place in places:
        tipe = place['tipe']
        type_count[tipe] = type_count.get(tipe, 0) + 1
    
    avg_rating = sum(p['rating'] for p in places) / len(places)
    
    return jsonify({
        'success': True,
        'stats': {
            'total_places': len(places),
            'avg_rating': round(avg_rating, 2),
            'types': type_count
        }
    })

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'success': False,
        'error': 'Halaman tidak ditemukan'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({
        'success': False,
        'error': 'Terjadi error pada server'
    }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
