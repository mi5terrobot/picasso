#!/usr/bin/env python3
"""
Bilder umwandeln: JPG/PNG in themen/images/ -> WebP

Ablauf:
  1. Screenshots als JPG (oder PNG) in themen/images/ legen,
     z. B. themen/images/ableitung-bestimmen-1.jpg
  2. Im Thema ganz normal  <img src="images/ableitung-bestimmen-1.jpg" alt="">  schreiben.
  3. Dieses Skript starten:   python3 bilder-umwandeln.py
     (unter Windows ggf.:      py bilder-umwandeln.py)

Das Skript ...
  - wandelt jedes JPG/PNG in themen/images/ in ein WebP um,
  - verkleinert zu große Bilder auf höchstens 900 px Breite,
  - verschiebt die Originale nach originale/ (die musst du nicht hochladen),
  - ändert in den Themen .jpg/.png auf .webp.

Einmalig nötig:  pip install pillow
Du kannst das Skript beliebig oft laufen lassen, bereits Erledigtes wird übersprungen.
"""

import shutil
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    sys.exit("Pillow fehlt. Einmalig installieren mit:  pip install pillow")

ORDNER = Path(__file__).resolve().parent
THEMEN = ORDNER / "themen"
BILDER = THEMEN / "images"
ORIGINALE = ORDNER / "originale"

MAX_BREITE = 900   # doppelte Seitenbreite (450 px), damit es auf Handys scharf bleibt
QUALITAET = 85     # 0-100; 85 hält Bildschirmtext sauber


def umwandeln(datei):
    ziel = datei.with_suffix(".webp")
    with Image.open(datei) as bild:
        bild = bild.convert("RGBA" if bild.mode in ("RGBA", "LA", "P") else "RGB")
        if bild.width > MAX_BREITE:
            hoehe = round(bild.height * MAX_BREITE / bild.width)
            bild = bild.resize((MAX_BREITE, hoehe), Image.LANCZOS)
        bild.save(ziel, "WEBP", quality=QUALITAET, method=6)
    alt_kb, neu_kb = datei.stat().st_size // 1024, ziel.stat().st_size // 1024
    ORIGINALE.mkdir(exist_ok=True)
    shutil.move(str(datei), ORIGINALE / datei.name)
    print(f"  {datei.name:35} {alt_kb:5} KB  ->  {ziel.name} {neu_kb} KB")
    return ziel


def main():
    umbenannt = {}
    for datei in sorted(BILDER.iterdir()):
        if datei.suffix.lower() in (".jpg", ".jpeg", ".png"):
            umbenannt[datei.name] = umwandeln(datei).name

    # images/xyz.jpg -> images/xyz.webp in allen Themen
    for html in sorted(THEMEN.glob("*.html")):
        text = html.read_text(encoding="utf-8")
        neu = text
        for alt, webp in umbenannt.items():
            neu = neu.replace(f"images/{alt}", f"images/{webp}")
        if neu != text:
            html.write_text(neu, encoding="utf-8")
            print(f"  themen/{html.name} angepasst.")

    print(f"{len(umbenannt)} Bild(er) umgewandelt." if umbenannt else "Keine neuen Bilder gefunden.")


if __name__ == "__main__":
    main()
