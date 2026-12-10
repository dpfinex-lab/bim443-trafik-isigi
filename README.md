# Raspberry Pi ile Yaya Butonlu Trafik Işığı Kavşağı

BIM443 Gömülü Sistemler dersi proje ödevi. Öğrenci: Seyfettin Arslan.

İki yönlü (A ve B) bir kavşağı iki Raspberry Pi 4 Model B ile modeller:

- **Pi 1 (`trafik.py`)**: 6 LED'i (her yön için kırmızı, sarı, yeşil) ve 2 yaya butonunu yönetir.
- **Pi 2 (`sayac.py`)**: Pi 1'den UART ile gelen her buton basışını sayar ve ekrana yazar.

## Çalışma kuralları

- A yönü: kırmızı 7 sn, sarı 2 sn, yeşil 15 sn. B yönü A'ya göre ayarlanır, iki yön aynı anda yeşil olmaz.
- Butona sarı veya yeşilde basılırsa normal döngü sürer.
- Butona kırmızıda basılır ve kalan süre 3 sn'den büyükse kırmızı 3 sn'ye indirilir; küçükse normal sıra sürer.
- Her basış `PRESS,<buton>,<renk>,<kalan>,<KISALTILDI|NORMAL>` satırı olarak UART ile gönderilir.

## Bağlantılar (BCM / fiziksel pin)

| Bileşen | GPIO | Pin |
|---|---|---|
| A kırmızı / sarı / yeşil LED | 17 / 27 / 22 | 11 / 13 / 15 |
| B kırmızı / sarı / yeşil LED | 5 / 6 / 13 | 29 / 31 / 33 |
| Buton 1 / Buton 2 (GND'ye) | 23 / 24 | 16 / 18 |
| UART TX (Pi 1) → RX (Pi 2) | 14 | 8 → Pi 2 pin 10 |
| Ortak GND | - | Pi 1 pin 39 → Pi 2 pin 14 |

Her LED bir akım sınırlama direnci üzerinden GND hattına bağlanır. Pi 1 pin 6 breadboard GND hattına gider.

![Kablo şeması](docs/kablo_semasi.png)

## Kurulum ve çalıştırma

Her iki Pi'de `raspi-config` > Interface Options > Serial Port: login shell **Hayır**, hardware **Evet**. Sonra yeniden başlat.

```bash
sudo apt install python3-serial   # gpiozero Raspberry Pi OS ile gelir
```

Pi 2:
```bash
python3 sayac.py /dev/serial0
```

Pi 1:
```bash
python3 trafik.py
```

Çıkmak için Ctrl+C. UART 115200 baud, 3,3 V mantık seviyesidir.
