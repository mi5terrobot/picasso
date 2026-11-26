# piCASso – Anleitung

## Aufbau

```
rahmen.html      Gerüst der Seite (Kopf, Inhaltsverzeichnis, Footer) – selten anfassen
themen/          ein Thema = eine Datei; die Nummer vorne bestimmt die Reihenfolge
  _vorlage.html  Vorlage zum Kopieren (wird nicht mit gebaut)
images/          Bilder (JPG/PNG einfach reinlegen, werden zu WebP)
assets/          style.css, script.js, Schrift
bauen.py         baut alles zur fertigen Seite in _site/
_site/           ERGEBNIS – das ist die Seite, die hochgeladen wird
```

## Neues Thema

1. `themen/_vorlage.html` kopieren, z. B. als `themen/04-ableitung-bestimmen.html`
   - Dateiname: nur a–z, 0–9 und `-`
   - der Teil nach der Nummer wird die Adresse: `…/#ableitung-bestimmen`
2. Screenshots als JPG/PNG in `images/` legen und im Thema einbinden:
   `<img src="images/ableitung-1.jpg" alt="">`
3. Bauen:  `python3 bauen.py`   (Windows: `py bauen.py`)
4. `_site/index.html` im Browser öffnen und kontrollieren.
5. Veröffentlichen (siehe unten).

Reihenfolge ändern = Dateien umnummerieren. Die Adresse bleibt dabei gleich,
solange der Teil nach der Nummer gleich bleibt (wichtig für Links/QR-Codes).

## Schreibweisen in den Themen

| Eingabe                         | Ergebnis                                   |
|---------------------------------|--------------------------------------------|
| `$f(x) = x^2$`                  | Formel im Text                             |
| `$$f(x) = x^2$$`                | Formel zentriert in eigener Zeile          |
| `<span class="lsg">$x=2$</span>`| grüner Lösungs-Kasten                      |
| `<kbd>solve(</kbd>`             | Eingabe-Taste                              |
| `<kbd class="cas">b 3 1</kbd>`  | Taste in TI-Nspire-Schrift                 |
| `60&nbsp;cm²`                   | Zahl und Einheit bleiben in einer Zeile    |
| `\$`                            | normales Dollarzeichen                     |
| `0{,}5` (in einer Formel)       | Dezimalkomma ohne Lücke dahinter           |

Ein `<div class="schritt">` ist eine Wisch-Seite. `<ol>` in Aufgabe/Schritt wird
automatisch zu a), b), c); ein `<ol>` im Schritt bekommt die Überschrift „Lösung:“.

`bauen.py` meldet am Ende unter „Bitte prüfen“, wenn ein Bild fehlt oder ein `$`
nicht geschlossen ist.

## Veröffentlichen

- **Eigener Webspace/Schulserver:** den *Inhalt* von `_site/` hochladen
  (nicht den Ordner `_site` selbst, und nicht `themen/`, `bauen.py` usw.).
- **GitHub Pages:** einfach Änderungen hochladen (auch direkt auf github.com im
  Browser möglich). Die Seite wird automatisch gebaut, nach ca. 1 Minute ist sie online.
  Einmalig: Settings → Pages → Source: „GitHub Actions“.

Einmalig für die Bild-Umwandlung: `pip install pillow`
