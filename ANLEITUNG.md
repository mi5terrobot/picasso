# piCASso – Anleitung

## Aufbau

```
index.html                        Startseite: Inhaltsverzeichnis + Suche
assets/                           style.css, script.js, Schrift, Titelbild, favicon/,
                                  aktualisieren.py (Inhaltsverzeichnis + Bilder)
themen/
  _vorlage.html                   Vorlage zum Kopieren (erscheint nicht auf der Seite)
  01-nullstellen-bestimmen.html   ein Thema = eine Datei
  02-funktion-definieren.html
  …
  images/                         alle Bilder der Themen
    nullstellen-bestimmen-1.webp
    …
originale/                        entsteht beim Umwandeln – NICHT hochladen
```

Die Startseite lädt ein Thema erst, wenn es angeklickt wird. Die Suche
durchsucht Titel und Tags; ✕ oder Esc leert sie, beim Verlassen eines Themas
wird sie automatisch geleert.

## Neues Thema

1. `themen/_vorlage.html` kopieren und umbenennen, z. B. `themen/05-ableitung-bestimmen.html`
   - die **Nummer** bestimmt die Reihenfolge im Inhaltsverzeichnis
   - der Rest wird die Adresse: `…/#ableitung-bestimmen`
   - nur a–z, 0–9 und `-`, keine Umlaute, Leerzeichen oder Großbuchstaben
2. Ganz oben in der Datei Titel und Tags eintragen:
   ```html
   <!--
       titel: Ableitung bestimmen
       tags:  ableitung, steigung
   -->
   ```
3. Screenshots in `themen/images/` legen. **Jedes Bild beginnt mit dem Namen des
   Themas** (ohne Nummer): `ableitung-bestimmen-1.jpg`, `ableitung-bestimmen-2.jpg`, …
   Einbinden: `<img src="images/ableitung-bestimmen-1.jpg" alt="">`
4. **`python3 assets/aktualisieren.py`** starten (Windows: `py assets\aktualisieren.py`).
   Das trägt das Thema ins Inhaltsverzeichnis ein, wandelt JPG/PNG in WebP um
   und meldet unter „Bitte prüfen“ fehlende Bilder oder Titel.
5. Hochladen: `index.html`, die neue Themen-Datei und die neuen Bilder.

**Immer wenn sich Titel, Tags, Dateinamen oder Reihenfolge ändern:**
`python3 assets/aktualisieren.py` starten und die `index.html` neu hochladen.
Reine Textänderungen in einem Thema brauchen das nicht.

- Reihenfolge ändern = Dateien umnummerieren. Die Adressen bleiben gleich,
  weil die Nummer nicht dazugehört – verteilte Links/QR-Codes gehen weiter.
- Thema löschen = Datei und ihre Bilder löschen, `aktualisieren.py` starten.

Einmalig für die Bild-Umwandlung: `pip install pillow`

## Schreibweisen in den Themen

| Eingabe                          | Ergebnis                                  |
|----------------------------------|-------------------------------------------|
| `$f(x) = x^2$`                   | Formel im Text                            |
| `$$f(x) = x^2$$`                 | Formel zentriert in eigener Zeile         |
| `<span class="lsg">$x=2$</span>` | grüner Lösungs-Kasten                     |
| `<kbd>solve(</kbd>`              | Eingabe-Taste                             |
| `<kbd class="cas">b 3 1</kbd>`   | Taste in TI-Nspire-Schrift                |
| `60&nbsp;cm²`                    | Zahl und Einheit bleiben in einer Zeile   |
| `0{,}5` (in einer Formel)        | Dezimalkomma ohne Lücke dahinter          |
| `\$`                             | normales Dollarzeichen                    |

Jedes `<div class="schritt">` ist eine Wisch-Seite. `<ol>` wird zu a), b), c);
im Schritt bekommt es die Überschrift „Lösung:“.

## Auf dem eigenen Rechner ansehen

Doppelklick auf `index.html` zeigt nur das Inhaltsverzeichnis – Themen darf der
Browser so aus Sicherheitsgründen nicht nachladen. Stattdessen:

- **Terminal:** im Projektordner `python3 -m http.server` starten,
  dann im Browser `http://localhost:8000` öffnen (Beenden mit Strg+C), oder
- **VS Code:** Erweiterung „Live Server“ installieren, Rechtsklick auf
  `index.html` → „Open with Live Server“.

Auf dem Webserver ist nichts davon nötig.
