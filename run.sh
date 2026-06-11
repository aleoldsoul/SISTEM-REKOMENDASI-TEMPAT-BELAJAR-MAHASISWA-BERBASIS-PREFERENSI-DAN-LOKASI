#!/bin/bash
# Startup script untuk Sistem Rekomendasi Tempat Belajar Mahasiswa - Web Version

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}Sistem Rekomendasi Tempat Belajar${NC}"
echo -e "${BLUE}Mahasiswa - WEB VERSION${NC}"
echo -e "${BLUE}========================================${NC}"

# Check if Python is installed
if ! command -v python3 &> /dev/null
then
    echo "Python 3 tidak ditemukan. Silakan install Python 3."
    exit 1
fi

# Check if Flask is installed
python3 -c "import flask" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Menginstall Flask..."
    pip install Flask -q
fi

echo -e "${GREEN}✓ Environment siap${NC}"
echo ""
echo "Menjalankan aplikasi Flask..."
echo "Akses aplikasi di: http://localhost:5000"
echo ""
echo "Tekan Ctrl+C untuk menghentikan aplikasi"
echo ""

# Run the Flask app
python3 app.py
