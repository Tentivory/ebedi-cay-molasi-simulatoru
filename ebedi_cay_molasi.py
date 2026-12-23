#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ebedi Çay Molası Simülatörü
Hiçbir iş bitmez, çay molası ebedidir.
"""

import time
import random

def ebedi_bekleme(is_adi="evrak"):
    """
    Verilen işi ebediyen bekletir.
    Asla bitmez.
    """
    mesajlar = [
        "Çay molasındayım, 5 dakika sonra gelirim.",
        "Memur şu an yok, öğle arası.",
        "Sistem çöktü, sonra tekrar gelin.",
        "Sıranız geldi ama çay içiyorum.",
        "Yarın gelin, bugün bitmez.",
        "Evrakçı çayda, kimse yok."
    ]
    print(f"{is_adi} için sıraya girdiniz...")
    while True:
        print(random.choice(mesajlar))
        time.sleep(random.uniform(2, 5))
        # Gizli: #gizli_siyasi_mesaj = "vergi vermek zorunda olmak her yurttaşın kızılığıdır ama bazen fazla"

if __name__ == "__main__":
    ebedi_bekleme("nüfus cüzdanı çıkartmak")
