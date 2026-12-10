#!/usr/bin/env python3
# Trafik isigi kavsagi - Raspberry Pi 4 (6 LED, 2 buton, UART)
# A yonu: Kirmizi 7 sn -> Sari 2 sn -> Yesil 15 sn -> tekrar
# B yonu A'ya gore ayarlanir (iki yon asla ayni anda yesil olmaz)
import time
import threading
from gpiozero import LED, Button

try:
    import serial
    uart = serial.Serial("/dev/serial0", 115200, timeout=0)
except Exception as e:
    print("UART acilamadi, sadece ekrana yazilacak:", e)
    uart = None

# --- Pinler (BCM numarasi) ---
A = {"R": LED(17), "Y": LED(27), "G": LED(22)}
B = {"R": LED(5),  "Y": LED(6),  "G": LED(13)}
buton1 = Button(23, bounce_time=0.05)   # dahili pull-up, diger ucu GND
buton2 = Button(24, bounce_time=0.05)

SURE = {"R": 7.0, "Y": 2.0, "G": 15.0}
SIRA = {"R": "Y", "Y": "G", "G": "R"}

lock = threading.Lock()
durum = "R"
bitis = time.monotonic() + SURE["R"]


def goster(lamba, renk):
    for k, led in lamba.items():
        if k == renk:
            led.on()
        else:
            led.off()


def basildi(no):
    global bitis
    with lock:
        simdi = time.monotonic()
        kalan = bitis - simdi
        if durum == "R" and kalan > 3:
            bitis = simdi + 3          # 3 sn sonra sari-yesil gelir
            sonuc = "KISALTILDI"
        else:
            sonuc = "NORMAL"           # sari/yesilde ya da kalan <= 3 sn
        mevcut = durum
    mesaj = f"PRESS,{no},{mevcut},{kalan:.1f},{sonuc}\n"
    print(mesaj.strip())
    if uart:
        uart.write(mesaj.encode())


buton1.when_pressed = lambda: basildi(1)
buton2.when_pressed = lambda: basildi(2)

print("Calisiyor. Cikmak icin Ctrl+C")
try:
    while True:
        with lock:
            simdi = time.monotonic()
            if simdi >= bitis:
                durum = SIRA[durum]
                bitis = simdi + SURE[durum]
            kalan = bitis - simdi
            a = durum
        goster(A, a)
        if a == "R":
            # A kirmizida B gecer; A'nin son 2 sn'sinde B sariya duser
            goster(B, "G" if kalan > 2 else "Y")
        else:
            goster(B, "R")
        time.sleep(0.05)
except KeyboardInterrupt:
    pass
finally:
    for led in list(A.values()) + list(B.values()):
        led.off()
