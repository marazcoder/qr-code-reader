#!/usr/bin/env python3
"""QR Code Reader - QR Kod Okuyucu"""
import sys

try:
    from pyzbar import pyzbar
    from PIL import Image
    HAS_LIBS = True
except ImportError:
    HAS_LIBS = False

class QRReader:
    def read(self, image_path):
        if not HAS_LIBS:
            print("  pip install pyzbar pillow")
            return []
        img = Image.open(image_path)
        decoded = pyzbar.decode(img)
        return [d.data.decode('utf-8') for d in decoded]

def main():
    if not HAS_LIBS:
        print("  \033[93mGerekli: pip install pyzbar pillow\033[0m")
        return
    if len(sys.argv) < 2:
        print("  Kullanım: python reader.py <görsel_dosyası>")
        return
    reader = QRReader()
    results = reader.read(sys.argv[1])
    if results:
        for r in results:
            print(f"  \033[96m{r}\033[0m")
    else:
        print("  QR kod bulunamadı")

if __name__ == '__main__': main()
