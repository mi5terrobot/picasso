#!/usr/bin/env python3
"""
Bilder umwandeln: JPG/PNG in den Themen-Ordnern -> WebP

Ablauf:
  1. Screenshots als JPG (oder PNG) in den Ordner des Themas legen,
     z. B. themen/ableitung-bestimmen/ableitung-1.jpg
  2. In thema.html ganz normal  <img src="ableitung-1.jpg" alt="">  schreiben.
  3. Dieses Skript starten:   python3 bilder-umwandeln.py
     (unter Windows ggf.:      py bilder-umwandeln.py)

Das Skript ...
  - wandelt jedes JPG/PNG in themen/*/ in ein WebP um,
  - verkleinert zu große Bilder auf höchstens 900 px Breite,
  - verschiebt die Originale nach originale/<thema>/ (die musst du nicht hochladen),
  - ändert in der thema.html .jpg/.png auf .webp.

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

    ablage = ORIGINALE / datei.parent.name
    ablage.mkdir(parents=True, exist_ok=True)
    shutil.move(str(datei), ablage / datei.name)
    print(f"  {datei.parent.name}/{datei.name:30} {alt_kb:5} KB  ->  {ziel.name} {neu_kb} KB")
    return ziel


def main():
    anzahl = 0
    for ordner in sorted(p for p in THEMEN.iterdir() if p.is_dir()):
        umbenannt = {}
        for datei in sorted(ordner.iterdir()):
            if datei.suffix.lower() in (".jpg", ".jpeg", ".png"):
                ziel = umwandeln(datei)
                umbenannt[datei.name] = ziel.name
                anzahl += 1

        html = ordner / "thema.html"
        if umbenannt and html.exists():
            text = html.read_text(encoding="utf-8")
            neu = text
            for alt, webp in umbenannt.items():
                neu = neu.replace(f'"{alt}"', f'"{webp}"')
            if neu != text:
                html.write_text(neu, encoding="utf-8")
                print(f"  {ordner.name}/thema.html angepasst.")

    print(f"{anzahl} Bild(er) umgewandelt." if anzahl else "Keine neuen Bilder gefunden.")


if __name__ == "__main__":
    main()
