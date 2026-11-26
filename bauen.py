#!/usr/bin/env python3
"""
piCASso bauen: Themen + Rahmen -> fertige Seite in _site/

Starten:   python3 bauen.py
(Windows:  py bauen.py)

Das Skript ...
  1. wandelt neue JPG/PNG in images/ zu WebP um (höchstens 900 px breit),
     verschiebt die Originale nach images/original/ und passt die
     Bild-Endungen in den Themen-Dateien an  (braucht: pip install pillow),
  2. setzt alle themen/*.html der Reihe nach in rahmen.html ein,
     - $…$ und $$…$$ werden zu Formeln,
     - loading="lazy" wird bei den Bildern ergänzt,
     - das Datum im Footer wird gesetzt,
     - CSS/JS bekommen eine neue Versionsnummer, damit Handys
       nicht die alte Fassung aus dem Zwischenspeicher zeigen,
  3. kopiert assets/ und images/ (ohne Originale) nach _site/.

Danach ist _site/ die komplette Seite: _site/index.html im Browser öffnen
zum Ansehen, den INHALT von _site/ hochladen zum Veröffentlichen.
"""

import hashlib
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

ORDNER = Path(__file__).resolve().parent
THEMEN = ORDNER / "themen"
BILDER = ORDNER / "images"
ORIGINALE = BILDER / "original"
RAHMEN = ORDNER / "rahmen.html"
AUSGABE = ORDNER / "_site"

MAX_BREITE = 900   # doppelte Seitenbreite (450 px), damit es auf Handys scharf bleibt
QUALITAET = 85     # 0-100; 85 hält Bildschirmtext sauber

warnungen = []


def warne(text):
    warnungen.append(text)


# ---------------------------------------------------------------
# 1. Bilder umwandeln
# ---------------------------------------------------------------

def bilder_umwandeln():
    neue = [d for d in sorted(BILDER.iterdir())
            if d.is_file() and d.suffix.lower() in (".jpg", ".jpeg", ".png")]
    if not neue:
        return
    try:
        from PIL import Image
    except ImportError:
        warne("Pillow fehlt, JPG/PNG bleiben unverändert. Einmalig: pip install pillow")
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
        umbenannt[f"images/{datei.name}"] = f"images/{ziel.name}"
        print(f"  Bild: {datei.name:35} {alt_kb:5} KB  ->  {ziel.name} {neu_kb} KB")

    # Endungen in den Themen-Dateien anpassen
    for datei in THEMEN.glob("*.html"):
        text = datei.read_text(encoding="utf-8")
        neu = text
        for alt, webp in umbenannt.items():
            neu = neu.replace(alt, webp)
        if neu != text:
            datei.write_text(neu, encoding="utf-8")
            print(f"  angepasst: themen/{datei.name}")


# ---------------------------------------------------------------
# 2. Themen einsetzen
# ---------------------------------------------------------------

def formeln(text):
    """$$…$$ -> zentrierte Formel, $…$ -> Formel im Text, \\$ -> $"""
    text = re.sub(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$",
                  r'<span class="eq"><span class="tex">\1</span></span>',
                  text, flags=re.S)
    text = re.sub(r"(?<!\\)\$([^$\n]+?)(?<!\\)\$",
                  r'<span class="tex">\1</span>', text)
    offen = re.search(r"(?<!\\)\$", text) is not None   # übrig gebliebenes $
    return text.replace(r"\$", "$"), offen


def thema_bauen(datei):
    # 01-nullstellen-bestimmen.html -> id "nullstellen-bestimmen"
    sid = re.sub(r"^\d+[-_ ]*", "", datei.stem)
    if not re.fullmatch(r"[a-z0-9-]+", sid):
        warne(f"themen/{datei.name}: Dateiname bitte nur aus a-z, 0-9 und - (keine Umlaute/Leerzeichen).")

    text = datei.read_text(encoding="utf-8")
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S).strip()   # Kommentare raus

    if "<h2" not in text:
        warne(f"themen/{datei.name}: keine Überschrift <h2> gefunden.")
    text, offen = formeln(text)
    if offen:
        warne(f"themen/{datei.name}: ein $ ist nicht geschlossen.")
    text = re.sub(r"<img(?![^>]*\bloading=)", '<img loading="lazy"', text)

    for src in re.findall(r'<img[^>]*\bsrc="([^"]+)"', text):
        if not (ORDNER / src).exists():
            warne(f"themen/{datei.name}: Bild fehlt: {src}")

    eingerueckt = "\n".join(("            " + z) if z.strip() else "" for z in text.splitlines())
    return sid, f'        <section id="{sid}">\n{eingerueckt}\n        </section>'


def stand():
    try:
        from zoneinfo import ZoneInfo
        jetzt = datetime.now(ZoneInfo("Europe/Berlin"))
    except Exception:          # z. B. Windows ohne Zeitzonen-Daten
        jetzt = datetime.now().astimezone()
    return jetzt.strftime("%d/%m/%Y, %H:%M"), jetzt.isoformat(timespec="minutes")


def version():
    h = hashlib.sha1()
    for datei in sorted((ORDNER / "assets").glob("*.*")):
        h.update(datei.read_bytes())
    return h.hexdigest()[:8]


def seite_bauen():
    dateien = sorted(d for d in THEMEN.glob("*.html") if not d.name.startswith("_"))
    if not dateien:
        sys.exit("Keine Themen in themen/ gefunden.")

    themen, ids = [], set()
    for datei in dateien:
        sid, html = thema_bauen(datei)
        if sid in ids:
            warne(f"themen/{datei.name}: Name \"{sid}\" gibt es doppelt.")
        ids.add(sid)
        themen.append(html)

    datum, datum_iso = stand()
    html = RAHMEN.read_text(encoding="utf-8")
    html = re.sub(r"\s*<!--.*?\{\{themen\}\}.*?-->", "", html, count=1, flags=re.S)
    for platzhalter, wert in {
        "{{themen}}": "\n\n".join(themen),
        "{{version}}": version(),
        "{{stand}}": datum,
        "{{stand_iso}}": datum_iso,
    }.items():
        html = html.replace(platzhalter, wert)

    # _site/ neu befüllen
    if AUSGABE.exists():
        shutil.rmtree(AUSGABE)
    AUSGABE.mkdir()
    (AUSGABE / "index.html").write_text(html, encoding="utf-8")
    shutil.copytree(ORDNER / "assets", AUSGABE / "assets",
                    ignore=shutil.ignore_patterns(".DS_Store"))
    shutil.copytree(BILDER, AUSGABE / "images",
                    ignore=shutil.ignore_patterns("original", ".DS_Store"))

    print(f"{len(themen)} Themen -> _site/index.html  (Stand {datum})")


if __name__ == "__main__":
    bilder_umwandeln()
    seite_bauen()
    if warnungen:
        print("\nBitte prüfen:")
        for w in warnungen:
            print("  ⚠ " + w)
