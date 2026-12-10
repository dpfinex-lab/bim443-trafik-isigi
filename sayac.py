#!/usr/bin/env python3
# Uzak makine: Pi'den gelen buton basislarini sayar
# Kullanim: python sayac.py COM3      (Windows)
#           python3 sayac.py /dev/ttyUSB0   (Linux)
import sys
import serial

port = sys.argv[1] if len(sys.argv) > 1 else "COM3"
s = serial.Serial(port, 115200)
sayac = 0
print("Dinleniyor:", port)
while True:
    satir = s.readline().decode(errors="ignore").strip()
    if satir.startswith("PRESS"):
        sayac += 1
        print(f"Basis #{sayac}: {satir}")
