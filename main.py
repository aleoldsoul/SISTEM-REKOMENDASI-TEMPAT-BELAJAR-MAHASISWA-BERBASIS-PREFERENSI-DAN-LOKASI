#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SISTEM REKOMENDASI TEMPAT BELAJAR MAHASISWA
BERBASIS PREFERENSI DAN LOKASI - AREA TEMBALANG

Program ini membantu mahasiswa menemukan tempat belajar yang sesuai dengan
preferensi dan kebutuhan mereka di area Tembalang, Semarang.

Author: Tim Pengembang
Version: 1.0.0
"""

import sys
from ui import UserInterface

def main():
    """Fungsi utama untuk menjalankan aplikasi"""
    try:
        app = UserInterface()
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 Program dihentikan oleh pengguna.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Terjadi error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
