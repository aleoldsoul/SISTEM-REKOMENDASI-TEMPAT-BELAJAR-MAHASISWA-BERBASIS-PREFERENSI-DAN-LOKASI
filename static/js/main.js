// Sistem Rekomendasi Tempat Belajar Mahasiswa - Main JavaScript

// Global variables
let map;
let markers = [];
let presetLocations = {};
let userMarker = null;
let routeLine = null;

// Initialize when document is ready
document.addEventListener('DOMContentLoaded', function() {
    initializeMap();
    loadPresetLocations();
    loadStatistics();
});

// ========== Map Functions ==========
function initializeMap() {
    // Initialize Leaflet map centered on Tembalang
    map = L.map('map').setView([-7.0720, 110.4090], 13);
    
    // Add tile layer
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '© OpenStreetMap contributors',
        maxZoom: 19
    }).addTo(map);

    updateUserLocationMarker();
}

function updateUserLocationMarker() {
    const lat = parseFloat(document.getElementById('latitude').value) || -7.0720;
    const lon = parseFloat(document.getElementById('longitude').value) || 110.4090;

    if (userMarker) {
        map.removeLayer(userMarker);
    }

    userMarker = L.circleMarker([lat, lon], {
        radius: 8,
        fillColor: '#2ecc71',
        color: '#27ae60',
        weight: 2,
        fillOpacity: 0.9
    }).addTo(map).bindPopup('<strong>Lokasi Anda</strong>');
}

function drawRouteToPlace(lat, lon) {
    if (routeLine) {
        map.removeLayer(routeLine);
    }

    updateUserLocationMarker();

    const userLat = parseFloat(document.getElementById('latitude').value) || -7.0720;
    const userLon = parseFloat(document.getElementById('longitude').value) || 110.4090;

    routeLine = L.polyline(
        [
            [userLat, userLon],
            [lat, lon]
        ],
        {
            color: '#2980b9',
            weight: 4,
            dashArray: '8, 8'
        }
    ).addTo(map);

    map.fitBounds(routeLine.getBounds(), { padding: [50, 50] });
}

function getDirections(lat, lon) {
    const userLat = parseFloat(document.getElementById('latitude').value) || -7.0720;
    const userLon = parseFloat(document.getElementById('longitude').value) || 110.4090;
    const url = `https://www.google.com/maps/dir/${userLat},${userLon}/${lat},${lon}/?travelmode=driving`;
    window.open(url, '_blank');
}

function addMarkerToMap(place, color = 'blue') {
    const marker = L.marker([place.latitude, place.longitude])
        .addTo(map)
        .bindPopup(`
            <strong>${place.nama}</strong><br>
            ${place.alamat}<br>
            Rating: ${place.rating}/5.0<br>
            <div style="margin-top: 10px; display: flex; gap: 8px; flex-wrap: wrap;">
                <button onclick="showPlaceDetail(${place.id})" style="padding: 5px 10px; background: #3498db; color: white; border: none; border-radius: 3px; cursor: pointer;">
                    Lihat Detail
                </button>
                <button onclick="drawRouteToPlace(${place.latitude}, ${place.longitude})" style="padding: 5px 10px; background: #27ae60; color: white; border: none; border-radius: 3px; cursor: pointer;">
                    Lihat Rute
                </button>
                <button onclick="getDirections(${place.latitude}, ${place.longitude})" style="padding: 5px 10px; background: #e67e22; color: white; border: none; border-radius: 3px; cursor: pointer;">
                    Arahkan
                </button>
            </div>
        `);
    markers.push(marker);
    return marker;
}

function clearMapMarkers() {
    markers.forEach(marker => map.removeLayer(marker));
    markers = [];
}

function fitMapBounds(places) {
    if (places.length === 0) return;
    
    const bounds = L.latLngBounds(
        places.map(p => [p.latitude, p.longitude])
    );
    map.fitBounds(bounds, { padding: [50, 50] });
}

// ========== API Functions ==========
function loadPresetLocations() {
    fetch('/api/preset-locations')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                data.locations.forEach(loc => {
                    presetLocations[loc.id] = loc;
                });
            }
        })
        .catch(error => console.error('Error loading locations:', error));
}

function loadStatistics() {
    fetch('/api/stats')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                const stats = data.stats;
                const statsContainer = document.getElementById('statsContainer');
                
                let html = `
                    <div class="stat-card">
                        <div class="stat-value">${stats.total_places}</div>
                        <div class="stat-label">Total Tempat Belajar</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">${stats.avg_rating.toFixed(1)}</div>
                        <div class="stat-label">Rating Rata-rata</div>
                    </div>
                `;
                
                Object.entries(stats.types).forEach(([type, count]) => {
                    const typeEmoji = {
                        'perpustakaan': '📚',
                        'kafe': '☕',
                        'study_space': '🏢',
                        'lab': '💻',
                        'komunitas': '👥',
                        'outdoor': '🌳'
                    }[type] || '📍';
                    
                    html += `
                        <div class="stat-card">
                            <div class="stat-value">${count}</div>
                            <div class="stat-label">${typeEmoji} ${type.charAt(0).toUpperCase() + type.slice(1)}</div>
                        </div>
                    `;
                });
                
                statsContainer.innerHTML = html;
            }
        })
        .catch(error => console.error('Error loading statistics:', error));
}

// ========== Recommendation Functions ==========
function getRecommendations() {
    showLoading(true);
    
    const facilities = Array.from(document.querySelectorAll('input[name="facilities"]:checked'))
        .map(el => el.value);
    
    updateUserLocationMarker();

    const requestData = {
        latitude: parseFloat(document.getElementById('latitude').value),
        longitude: parseFloat(document.getElementById('longitude').value),
        noise_level: document.getElementById('noiseLevel').value,
        internet_speed: document.getElementById('internetSpeed').value,
        preferred_time: document.getElementById('preferredTime').value,
        max_budget: parseInt(document.getElementById('maxBudget').value),
        comfort_level: document.getElementById('comfortLevel').value,
        facilities: facilities,
        max_distance: parseFloat(document.getElementById('maxDistance').value),
        place_type: document.getElementById('placeType').value
    };
    
    fetch('/api/recommendations', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(requestData)
    })
    .then(response => response.json())
    .then(data => {
        showLoading(false);
        
        if (data.success) {
            displayRecommendations(data.recommendations);
            clearMapMarkers();
            data.recommendations.forEach(place => addMarkerToMap(place, 'blue'));
            if (data.recommendations.length > 0) {
                fitMapBounds(data.recommendations);
            }
            document.getElementById('resultsContainer').style.display = 'block';
            scrollToSection('recommendations');
        } else {
            showAlert('Error: ' + data.error, 'error');
        }
    })
    .catch(error => {
        showLoading(false);
        console.error('Error:', error);
        showAlert('Terjadi error: ' + error.message, 'error');
    });
}

function displayRecommendations(recommendations) {
    const container = document.getElementById('recommendationsList');
    
    if (recommendations.length === 0) {
        container.innerHTML = `
            <div class="empty-state" style="grid-column: 1 / -1;">
                <div class="empty-state-icon">😢</div>
                <div class="empty-state-title">Tidak Ada Hasil</div>
                <div class="empty-state-message">Tidak ada tempat belajar yang sesuai dengan preferensi Anda. Coba ubah preferensi Anda.</div>
            </div>
        `;
        return;
    }
    
    let html = '';
    recommendations.forEach(place => {
        html += createPlaceCard(place, true);
    });
    
    container.innerHTML = html;
}

// ========== Nearby Functions ==========
function getNearbyPlaces() {
    updateUserLocationMarker();
    showLoading(true);
    
    const requestData = {
        latitude: parseFloat(document.getElementById('latitude').value),
        longitude: parseFloat(document.getElementById('longitude').value),
        max_distance: parseFloat(document.getElementById('nearbyDistance').value)
    };
    
    fetch('/api/nearby', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(requestData)
    })
    .then(response => response.json())
    .then(data => {
        showLoading(false);
        
        if (data.success) {
            displayNearbyPlaces(data.nearby);
            clearMapMarkers();
            data.nearby.forEach(place => addMarkerToMap(place, 'green'));
            if (data.nearby.length > 0) {
                fitMapBounds(data.nearby);
            }
            document.getElementById('nearbyResults').style.display = 'block';
            scrollToSection('nearby');
        } else {
            showAlert('Error: ' + data.error, 'error');
        }
    })
    .catch(error => {
        showLoading(false);
        console.error('Error:', error);
        showAlert('Terjadi error: ' + error.message, 'error');
    });
}

function displayNearbyPlaces(places) {
    const container = document.getElementById('nearbyList');
    
    if (places.length === 0) {
        container.innerHTML = `
            <div class="empty-state" style="grid-column: 1 / -1;">
                <div class="empty-state-icon">📍</div>
                <div class="empty-state-title">Tidak Ada Tempat Terdekat</div>
                <div class="empty-state-message">Tidak ada tempat belajar dalam jarak yang Anda tentukan.</div>
            </div>
        `;
        return;
    }
    
    let html = '';
    places.forEach(place => {
        html += createPlaceCard(place, false);
    });
    
    container.innerHTML = html;
}

// ========== Filter Functions ==========
function filterByType(type) {
    showLoading(true);
    
    fetch('/api/places/filter', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            filter_type: 'type',
            filter_value: type
        })
    })
    .then(response => response.json())
    .then(data => {
        showLoading(false);
        displayFilterResults(data.results, `Filter: ${type.toUpperCase()}`);
        clearMapMarkers();
        if (data.results.length > 0) {
            fetch(`/api/place/${data.results[0].id}`)
                .then(r => r.json())
                .then(d => {
                    data.results.forEach(place => addMarkerToMap(place, 'red'));
                    fitMapBounds(data.results);
                });
        }
        document.getElementById('filterResults').style.display = 'block';
        scrollToSection('filters');
    })
    .catch(error => {
        showLoading(false);
        console.error('Error:', error);
        showAlert('Terjadi error: ' + error.message, 'error');
    });
}

function filterByBudget(budget) {
    showLoading(true);
    
    fetch('/api/places/filter', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            filter_type: 'budget',
            filter_value: budget
        })
    })
    .then(response => response.json())
    .then(data => {
        showLoading(false);
        displayFilterResults(data.results, `Filter: Budget ≤ Rp ${budget.toLocaleString('id-ID')}`);
        clearMapMarkers();
        if (data.results.length > 0) {
            data.results.forEach(place => addMarkerToMap(place, 'red'));
            fitMapBounds(data.results);
        }
        document.getElementById('filterResults').style.display = 'block';
        scrollToSection('filters');
    })
    .catch(error => {
        showLoading(false);
        console.error('Error:', error);
        showAlert('Terjadi error: ' + error.message, 'error');
    });
}

function getTopRated() {
    showLoading(true);
    
    fetch('/api/places/filter', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            filter_type: 'top_rated',
            filter_value: null
        })
    })
    .then(response => response.json())
    .then(data => {
        showLoading(false);
        displayFilterResults(data.results, 'Filter: Rating Terbaik');
        clearMapMarkers();
        if (data.results.length > 0) {
            data.results.forEach(place => addMarkerToMap(place, 'red'));
            fitMapBounds(data.results);
        }
        document.getElementById('filterResults').style.display = 'block';
        scrollToSection('filters');
    })
    .catch(error => {
        showLoading(false);
        console.error('Error:', error);
        showAlert('Terjadi error: ' + error.message, 'error');
    });
}

function getMostReviewed() {
    showLoading(true);
    
    fetch('/api/places/filter', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            filter_type: 'most_reviewed',
            filter_value: null
        })
    })
    .then(response => response.json())
    .then(data => {
        showLoading(false);
        displayFilterResults(data.results, 'Filter: Review Terbanyak');
        clearMapMarkers();
        if (data.results.length > 0) {
            data.results.forEach(place => addMarkerToMap(place, 'red'));
            fitMapBounds(data.results);
        }
        document.getElementById('filterResults').style.display = 'block';
        scrollToSection('filters');
    })
    .catch(error => {
        showLoading(false);
        console.error('Error:', error);
        showAlert('Terjadi error: ' + error.message, 'error');
    });
}

function displayFilterResults(results, title) {
    const container = document.getElementById('filterList');
    
    let html = `<h4 style="margin-bottom: 20px;">${title}</h4>`;
    
    if (results.length === 0) {
        html += `
            <div class="empty-state" style="grid-column: 1 / -1;">
                <div class="empty-state-icon">🔍</div>
                <div class="empty-state-title">Tidak Ada Hasil</div>
                <div class="empty-state-message">Tidak ada tempat belajar yang sesuai dengan filter Anda.</div>
            </div>
        `;
    } else {
        results.forEach(place => {
            html += `
                <div class="place-card" onclick="showPlaceDetail(${place.id})">
                    <div class="place-header">
                        <div class="place-name">${place.nama}</div>
                    </div>
                    <div class="place-body">
                        <div class="place-info-row">
                            <span class="place-info-label">Rating</span>
                            <span class="place-rating">⭐ ${place.rating}/5.0</span>
                        </div>
                        <div class="place-info-row">
                            <span class="place-info-label">Harga</span>
                            <span class="place-price">${place.harga_format}</span>
                        </div>
                        <div class="place-info-row">
                            <span class="place-info-label">Reviews</span>
                            <span>${place.jumlah_reviews}</span>
                        </div>
                    </div>
                </div>
            `;
        });
    }
    
    container.innerHTML = html;
}

// ========== Detail Modal Functions ==========
function showPlaceDetail(placeId) {
    showLoading(true);
    
    fetch(`/api/place/${placeId}`)
        .then(response => response.json())
        .then(data => {
            showLoading(false);
            
            if (data.success) {
                const place = data.place;
                
                let html = `
                    <div style="background: linear-gradient(135deg, #3498db 0%, #2980b9 100%); color: white; padding: 20px;">
                        <h2 style="color: white; margin-bottom: 10px;">${place.nama}</h2>
                        <p style="color: rgba(255,255,255,0.9);">${place.alamat}</p>
                    </div>
                    
                    <div style="padding: 20px;">
                        <div style="margin-bottom: 20px;">
                            <h4>Informasi Dasar</h4>
                            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 15px;">
                                <div>
                                    <strong>Tipe</strong><br>
                                    ${place.tipe.toUpperCase()}
                                </div>
                                <div>
                                    <strong>Jam Operasional</strong><br>
                                    ${place.jam_buka} - ${place.jam_tutup}
                                </div>
                                <div>
                                    <strong>Harga</strong><br>
                                    <span style="color: #27ae60; font-weight: bold;">${place.harga_format}</span>
                                </div>
                                <div>
                                    <strong>Rating</strong><br>
                                    <span style="color: #f39c12;">⭐ ${place.rating}/5.0</span>
                                </div>
                            </div>
                        </div>
                        
                        <div style="margin-bottom: 20px;">
                            <h4>Kualitas Fasilitas</h4>
                            <div style="display: grid; gap: 10px;">
                                <div>
                                    <strong>Tingkat Kebisingan: ${place.suara}/10</strong>
                                    <div style="background: #ecf0f1; height: 8px; border-radius: 4px; overflow: hidden;">
                                        <div style="background: #e74c3c; height: 100%; width: ${place.suara * 10}%;"></div>
                                    </div>
                                </div>
                                <div>
                                    <strong>Kecepatan Internet: ${place.kecepatan_internet}/10</strong>
                                    <div style="background: #ecf0f1; height: 8px; border-radius: 4px; overflow: hidden;">
                                        <div style="background: #27ae60; height: 100%; width: ${place.kecepatan_internet * 10}%;"></div>
                                    </div>
                                </div>
                                <div>
                                    <strong>Kenyamanan: ${place.kenyamanan}/10</strong>
                                    <div style="background: #ecf0f1; height: 8px; border-radius: 4px; overflow: hidden;">
                                        <div style="background: #3498db; height: 100%; width: ${place.kenyamanan * 10}%;"></div>
                                    </div>
                                </div>
                            </div>
                        </div>
                        
                        <div style="margin-bottom: 20px;">
                            <h4>Fasilitas</h4>
                            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px;">
                                ${place.fasilitas.map(f => `<div style="background: #ecf0f1; padding: 10px; border-radius: 5px;">✓ ${f}</div>`).join('')}
                            </div>
                        </div>
                        
                        ${place.badges.length > 0 ? `
                            <div>
                                <h4>Badge Kualitas</h4>
                                <div style="display: flex; flex-wrap: wrap; gap: 10px;">
                                    ${place.badges.map(badge => `<div style="background: #3498db; color: white; padding: 8px 12px; border-radius: 20px; font-size: 0.9rem;">${badge}</div>`).join('')}
                                </div>
                            </div>
                        ` : ''}
                        <div style="margin-top: 20px; display: flex; gap: 10px; flex-wrap: wrap;">
                            <button class="btn btn-secondary btn-small" onclick="drawRouteToPlace(${place.latitude}, ${place.longitude}); closeModal();">Lihat Rute di Peta</button>
                            <button class="btn btn-primary btn-small" onclick="getDirections(${place.latitude}, ${place.longitude});">Buka Google Maps</button>
                        </div>
                    </div>
                `;
                
                document.getElementById('modalBody').innerHTML = html;
                document.getElementById('placeModal').style.display = 'block';
            } else {
                showAlert('Error: ' + data.error, 'error');
            }
        })
        .catch(error => {
            showLoading(false);
            console.error('Error:', error);
            showAlert('Terjadi error: ' + error.message, 'error');
        });
}

function closeModal() {
    document.getElementById('placeModal').style.display = 'none';
}

// ========== Helper Functions ==========
function createPlaceCard(place, showScore = false) {
    let html = `
        <div class="place-card" onclick="showPlaceDetail(${place.id})">
            <div class="place-header">
                <div class="place-type">${place.tipe}</div>
                <div class="place-name">${place.nama}</div>
            </div>
            <div class="place-body">
                <div class="place-location">
                    <span>📍</span>
                    <span>${place.alamat.substring(0, 50)}...</span>
                </div>
    `;
    
    html += `
                <div class="place-info-row">
                    <span class="place-info-label">Rating</span>
                    <span class="place-rating">⭐ ${place.rating}/5.0</span>
                </div>
                <div class="place-info-row">
                    <span class="place-info-label">Harga</span>
                    <span class="place-price">${place.harga_format}</span>
                </div>
                <div class="place-info-row">
                    <span class="place-info-label">Jam</span>
                    <span>${place.jam_buka} - ${place.jam_tutup}</span>
                </div>
    `;
    
    if (showScore && place.distance_km !== undefined) {
        html += `
                <div class="place-info-row">
                    <span class="place-info-label">Jarak</span>
                    <span class="place-distance">${place.distance_format}</span>
                </div>
                
                <div class="score-bar">
                    <strong>Skor: ${place.final_score}%</strong>
        `;
        
        const scores = place.component_scores;
        html += `
                    <div class="score-item">
                        <span class="score-label">Jarak</span>
                        <span class="score-value">${scores.distance}%</span>
                    </div>
                    <div class="score-item">
                        <span class="score-label">Kebisingan</span>
                        <span class="score-value">${scores.noise}%</span>
                    </div>
                    <div class="score-item">
                        <span class="score-label">Internet</span>
                        <span class="score-value">${scores.internet}%</span>
                    </div>
                    <div class="score-item">
                        <span class="score-label">Budget</span>
                        <span class="score-value">${scores.budget}%</span>
                    </div>
                    <div class="score-item">
                        <span class="score-label">Kenyamanan</span>
                        <span class="score-value">${scores.comfort}%</span>
                    </div>
                    <div class="score-item">
                        <span class="score-label">Fasilitas</span>
                        <span class="score-value">${scores.facility}%</span>
                    </div>
                </div>
        `;
    }
    
    if (place.badges && place.badges.length > 0) {
        html += `
                <div class="place-footer">
                    <div class="place-badges">
        `;
        place.badges.forEach(badge => {
            const badgeClass = badge.includes('Rating') ? 'badge-warning' : badge.includes('💰') ? 'badge-success' : '';
            html += `<span class="badge ${badgeClass}">${badge.substring(0, 15)}</span>`;
        });
        html += `
                    </div>
                </div>
        `;
    }
    
    html += `
                <div class="place-actions">
                    <button class="btn btn-secondary btn-small" onclick="event.stopPropagation(); drawRouteToPlace(${place.latitude}, ${place.longitude});">Lihat Rute</button>
                    <button class="btn btn-primary btn-small" onclick="event.stopPropagation(); getDirections(${place.latitude}, ${place.longitude});">Arahkan</button>
                </div>
            </div>
        </div>
    `;
    
    return html;
}

function updatePresetLocation() {
    const selectElement = document.getElementById('presetLocation');
    const selectedId = selectElement.value;
    
    if (selectedId && presetLocations[selectedId]) {
        const location = presetLocations[selectedId];
        document.getElementById('latitude').value = location.latitude;
        document.getElementById('longitude').value = location.longitude;
        updateUserLocationMarker();
    }
}

function scrollToSection(sectionId) {
    const element = document.getElementById(sectionId);
    if (element) {
        setTimeout(() => {
            element.scrollIntoView({ behavior: 'smooth' });
        }, 300);
    }
}

function showLoading(show) {
    document.getElementById('loadingSpinner').style.display = show ? 'flex' : 'none';
}

function showAlert(message, type = 'info') {
    const alertClass = `alert alert-${type}`;
    const alertHTML = `
        <div class="${alertClass}" style="position: fixed; top: 20px; right: 20px; z-index: 999; max-width: 400px;">
            ${message}
            <span onclick="this.parentElement.style.display='none';" style="float: right; cursor: pointer; font-weight: bold;">×</span>
        </div>
    `;
    
    document.body.insertAdjacentHTML('afterbegin', alertHTML);
    
    setTimeout(() => {
        const alerts = document.querySelectorAll('.alert');
        if (alerts.length > 0) {
            alerts[0].style.display = 'none';
        }
    }, 5000);
}

// Close modal when clicking outside
window.onclick = function(event) {
    const modal = document.getElementById('placeModal');
    if (event.target === modal) {
        modal.style.display = 'none';
    }
}
