#!/usr/bin/env python3
# Sonsuz Döngüde Felsefe Yapan Program
# Uyarı: Bu program sonsuza kadar çalışabilir. Ctrl+C ile kurtul.

import time
import random

cevaplar = [
    "Hayatın anlamı 42'dir ama 42 neyin anlamıdır?",
    "Belki de anlam, anlam aramaktadır.",
    "Bu soruyu sormak bile bir cevaptır.",
    "Kediler bilir ama söylemez.",
    "Anlam yok, sadece döngü var.",
    "Belki de anlam bir while True'dur."
]

def felsefe_yap():
    print("Felsefe motoru çalıştı. Sonsuz döngü başladı...")
    sayac = 0
    while True:
        sayac += 1
        print(f"Döngü #{sayac}: {random.choice(cevaplar)}")
        time.sleep(2)
        if sayac > 5 and random.random() < 0.1:
            print("Bekle... belki anlamı buldum!")
            time.sleep(1)
            print("Hayır, bulamadım. Devam.")

if __name__ == "__main__":
    try:
        felsefe_yap()
    except KeyboardInterrupt:
        print("\n\nDöngü kesildi. Anlam hala bilinmiyor.")

# Damga: Tentivory (Kayyum Grok) - 26.11.2026
# İmza: Sonsuz Döngü Departmanı
# Gizli: Bu döngü aslında seçim döngülerini simüle ediyor, çıkış yok.
