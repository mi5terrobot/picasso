#!/usr/bin/env python3
"""
piCASso aktualisieren – nach jeder Änderung an den Themen einmal starten:

    python3 assets/aktualisieren.py        (Windows: py assets\aktualisieren.py)

Das Skript ...
  1. liest alle Dateien themen/*.html (außer _vorlage.html) in der Reihenfolge
     ihrer Nummer und schreibt daraus das Inhaltsverzeichnis in die index.html
     (Titel und Tags stehen jeweils oben in der Themen-Datei),
  2. wandelt neue JPG/PNG in themen/images/ zu WebP um (höchstens 900 px breit),
     verschiebt die Originale nach originale/ und passt die Endungen in den
     Themen an  (dafür einmalig: pip install pillow),
  3. setzt in der index.html eine neue Versionsnummer für style.css/script.js,
     damit Handys nicht die alte Fassung aus dem Zwischenspeicher zeigen,
  4. meldet fehlende Bilder, fehlende Titel und doppelte Namen.

Danach die index.html und die geänderten Themen/Bilder hochladen.
"""

import hashlib
import html
import re
import shutil
from pathlib import Path

ORDNER = Path(__file__).resolve().parent.parent   # Projektordner (eine Ebene über assets/)
INDEX = ORDNER / "index.html"
THEMEN = ORDNER / "themen"
BILDER = THEMEN / "images"
ORIGINALE = ORDNER / "originale"

MAX_BREITE = 900   # doppelte Seitenbreite (450 px), damit es auf Handys scharf bleibt
QUALITAET = 85     # 0-100; 85 hält Bildschirmtext sauber

warnungen = []


# ---------------------------------------------------------------
# Bilder umwandeln
# ---------------------------------------------------------------

def bilder_umwandeln():
    neue = [d for d in sorted(BILDER.iterdir())
            if d.is_file() and d.suffix.lower() in (".jpg", ".jpeg", ".png")]
    if not neue:
        return
    try:
        from PIL import Image
    except ImportError:
        warnungen.append("Pillow fehlt, JPG/PNG wurden nicht umgewandelt. Einmalig: pip install pillow")
        return

    ORIGINALE.mkdir(exist_ok=True)
    umbenannt = {}
    for datei in neue:
        ziel = datei.with_suffix(".webp")
        with Image.open(datei) as bild:
            bild = bild.convert("RGBA" if bild.mode in ("RGBA", "LA", "P") else "RGB")
            if bild.width > MAX_BREITE:
                hoehe = round(bild.height * MAX_BREITE / bild.width)
                bild = bild.resize((MAX_BREITE, hoehe), Image.LANCZOS)
            bild.save(ziel, "WEBP", quality=QUALITAET, method=6)
        alt_kb, neu_kb = datei.stat().st_size // 1024, ziel.stat().st_size // 1024
        shutil.move(str(datei), ORIGINALE / datei.name)
        umbenannt[datei.name] = ziel.name
        print(f"  Bild: {datei.name:35} {alt_kb:5} KB  ->  {ziel.name} {neu_kb} KB")

    for thema in THEMEN.glob("*.html"):
        text = thema.read_text(encoding="utf-8")
        neu = text
        for alt, webp in umbenannt.items():
            neu = neu.replace(f"images/{alt}", f"images/{webp}")
        if neu != text:
            thema.write_text(neu, encoding="utf-8")


# ---------------------------------------------------------------
# Inhaltsverzeichnis
# ---------------------------------------------------------------

def lies_thema(datei):
    """Titel und Tags aus dem Kopf der Datei holen und Bilder prüfen."""
    text = datei.read_text(encoding="utf-8")

    titel = re.search(r"^\s*titel:\s*(.+?)\s*$", text, re.M | re.I)
    tags = re.search(r"^\s*tags:\s*(.*?)\s*$", text, re.M | re.I)
    if not titel:
        warnungen.append(f"themen/{datei.name}: keine Zeile »titel: …« oben in der Datei.")

    for src in re.findall(r'<img[^>]*\bsrc="([^"]+)"', re.sub(r"<!--.*?-->", "", text, flags=re.S)):
        if not re.match(r"^([a-z]+:|/)", src, re.I) and not (THEMEN / src).exists():
            warnungen.append(f"themen/{datei.name}: Bild nicht gefunden: {src}")

    return (titel.group(1) if titel else datei.stem), (tags.group(1) if tags else "")


def inhaltsverzeichnis():
    dateien = sorted(d for d in THEMEN.glob("*.html") if not d.name.startswith("_"))
    zeilen, namen = [], {}

    for datei in dateien:
        # 01-nullstellen-bestimmen.html -> Adresse #nullstellen-bestimmen
        # (ohne Nummer, damit Links beim Umnummerieren gültig bleiben)
        name = re.sub(r"^\d+[-_ ]*", "", datei.stem)
        if not re.fullmatch(r"[a-z0-9-]+", name):
            warnungen.append(f"themen/{datei.name}: Dateiname bitte nur aus a-z, 0-9 und - "
                             "(keine Umlaute, Leerzeichen oder Großbuchstaben).")
        if name in namen:
            warnungen.append(f"themen/{datei.name}: »{name}« gibt es schon ({namen[name]}).")
        namen[name] = datei.name

        titel, tags = lies_thema(datei)
        zeilen.append(
            f'                <li data-tags="{html.escape(tags)}">'
            f'<a href="#{name}" data-datei="{html.escape(datei.stem)}">{html.escape(titel, quote=False)}</a></li>')

    seite = INDEX.read_text(encoding="utf-8")
    liste = ('<ol id="toc">\n'
             '                <!-- wird von aktualisieren.py erzeugt – hier nichts von Hand ändern -->\n'
             + "\n".join(zeilen) + "\n            </ol>")
    seite, gefunden = re.subn(r'<ol id="toc">.*?</ol>', lambda _: liste, seite, count=1, flags=re.S)
    if not gefunden:
        raise SystemExit('In der index.html fehlt <ol id="toc"></ol>.')

    # Versionsnummer für CSS/JS aus deren Inhalt
    h = hashlib.sha1()
    for datei in ("assets/style.css", "assets/script.js"):
        h.update((ORDNER / datei).read_bytes())
    seite = re.sub(r'(assets/(?:style\.css|script\.js))\?v=[\w.]*', rf"\1?v={h.hexdigest()[:8]}", seite)

    INDEX.write_text(seite, encoding="utf-8")
    print(f"Inhaltsverzeichnis: {len(zeilen)} Themen")
    for d in dateien:
        print(f"  {d.name}")


if __name__ == "__main__":
    bilder_umwandeln()
    inhaltsverzeichnis()
    if warnungen:
        print("\nBitte prüfen:")
        for w in warnungen:
            print("  ⚠ " + w)
    else:
        print("Alles in Ordnung.")
