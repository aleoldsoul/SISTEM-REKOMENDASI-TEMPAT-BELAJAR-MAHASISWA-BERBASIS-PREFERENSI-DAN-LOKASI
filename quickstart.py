#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
QUICK START GUIDE
Sistem Rekomendasi Tempat Belajar Mahasiswa - Web Edition
"""

import subprocess
import sys
import os

def main():
    print("""
╔════════════════════════════════════════════════════════════════════════╗
║         SISTEM REKOMENDASI TEMPAT BELAJAR MAHASISWA                   ║
║                  WEB VERSION - QUICK START                            ║
╠════════════════════════════════════════════════════════════════════════╣
║                                                                        ║
║  🎯 Aplikasi siap digunakan!                                          ║
║                                                                        ║
║  Pilih opsi di bawah:                                                 ║
║                                                                        ║
║  1. Jalankan aplikasi web (direkomendasikan)                          ║
║  2. Jalankan mode CLI interaktif                                      ║
║  3. Jalankan unit tests                                               ║
║  4. Jalankan demo interaktif                                          ║
║  5. Baca dokumentasi                                                  ║
║  6. Keluar                                                            ║
║                                                                        ║
╚════════════════════════════════════════════════════════════════════════╝
    """)
    
    choice = input("Pilih opsi (1-6): ").strip()
    
    if choice == '1':
        print("\n⏳ Memulai aplikasi web...")
        print("📍 Akses: http://localhost:5000")
        print("🛑 Tekan Ctrl+C untuk menghentikan\n")
        try:
            subprocess.run([sys.executable, 'app.py'])
        except KeyboardInterrupt:
            print("\n✅ Aplikasi dihentikan")
    
    elif choice == '2':
        print("\n⏳ Memulai mode CLI...")
        try:
            subprocess.run([sys.executable, 'main.py'])
        except KeyboardInterrupt:
            print("\n✅ Program dihentikan")
    
    elif choice == '3':
        print("\n⏳ Menjalankan unit tests...")
        subprocess.run([sys.executable, 'test.py'])
    
    elif choice == '4':
        print("\n⏳ Memulai demo interaktif...")
        try:
            subprocess.run([sys.executable, 'demo.py'])
        except KeyboardInterrupt:
            print("\n✅ Demo dihentikan")
    
    elif choice == '5':
        print("\n📚 Dokumentasi tersedia:")
        print("   • COMPLETE_GUIDE.md      - Panduan lengkap")
        print("   • WEB_README.md          - Panduan web")
        print("   • MANUAL.md              - Panduan CLI")
        print("   • PROJECT_SUMMARY.md     - Ringkasan proyek")
        print("   • README.md              - Gambaran umum")
    
    elif choice == '6':
        print("\n👋 Terima kasih! Happy learning! 🎓")
        sys.exit(0)
    
    else:
        print("\n❌ Pilihan tidak valid")
        sys.exit(1)

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
