@echo off
REM Startup script untuk Sistem Rekomendasi Tempat Belajar Mahasiswa - Web Version

echo ========================================
echo Sistem Rekomendasi Tempat Belajar
echo Mahasiswa - WEB VERSION
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python tidak ditemukan. Silakan install Python 3.
    exit /b 1
)

REM Check if Flask is installed
python -c "import flask" 2>nul
if errorlevel 1 (
    echo Menginstall Flask...
    pip install Flask -q
)

echo [OK] Environment siap
echo.
echo Menjalankan aplikasi Flask...
echo Akses aplikasi di: http://localhost:5000
echo.
echo Tekan Ctrl+C untuk menghentikan aplikasi
echo.

REM Run the Flask app
python app.py
