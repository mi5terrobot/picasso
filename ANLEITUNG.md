# piCASso – Anleitung

## Aufbau

```
index.html                        Startseite: Inhaltsverzeichnis + Suche
assets/                           style.css, script.js, Schrift, Titelbild, favicon/
themen/
  _vorlage.html                   Vorlage zum Kopieren (erscheint nicht auf der Seite)
  01-funktion-definieren-funktionswert.html   ein Thema = eine Datei
  02-nullstellen-bestimmen.html
  …
  images/                         alle Bilder der Themen
```

Die Startseite lädt ein Thema erst, wenn es angeklickt wird. Die Suche
durchsucht Titel und Tags; ✕ oder Esc leert sie.

## Neues Thema

1. `themen/_vorlage.html` kopieren und umbenennen, z. B. `themen/05-integral-bestimmen.html`
   (nur a–z, 0–9 und `-`, keine Umlaute oder Leerzeichen).
2. Inhalt schreiben, Bilder in `themen/images/` legen und einbinden:
   `<img src="images/05-integral-bestimmen-1.webp" alt="">`
3. In `index.html` eine Zeile ins Inhaltsverzeichnis eintragen:
   ```html
   <li data-tags="integral, fläche"><a href="#integral-bestimmen" data-datei="05-integral-bestimmen">Integral bestimmen</a></li>
   ```
   - `data-tags` – Suchbegriffe, durch Komma getrennt
   - `href` – Adresse des Themas (`…/#integral-bestimmen`), frei wählbar
   - `data-datei` – Dateiname in `themen/` **ohne** `.html`
   - Linktext – Titel im Inhaltsverzeichnis und Überschrift des Themas
4. Mit Live Server prüfen (siehe unten), dann hochladen.

- Reihenfolge ändern = Zeilen in `index.html` verschieben.
- Datei umbenennen = `data-datei` in der `index.html` mit ändern.
  Lass `href` gleich, dann funktionieren verteilte Links/QR-Codes weiter.
- Steht beim Antippen „Das Thema konnte nicht geladen werden“, passt
  `data-datei` nicht zum Dateinamen.

## Schreibweisen in den Themen

| Eingabe                                  | Ergebnis                                |
|------------------------------------------|-----------------------------------------|
| `$f(x) = x^2$`                           | Formel im Text                          |
| `$$f(x) = x^2$$`                         | Formel zentriert in eigener Zeile       |
| `<span class="lsg">$x=2$</span>`         | grüner Lösungs-Kasten                   |
| `<ol class="loesung-liste">`             | Lösungen a), b), … mit „Lösung:“ davor  |
| `<p class="loesung">`                    | einzelne Lösung mit „Lösung:“ davor     |
| `<kbd>solve(</kbd>`                      | Eingabe-Taste                           |
| `<kbd class="cas">b 3 1</kbd>`           | Taste in TI-Nspire-Schrift              |
| `60&nbsp;cm²`                            | Zahl und Einheit bleiben in einer Zeile |
| `0{,}5` (in einer Formel)                | Dezimalkomma ohne Lücke dahinter        |
| `\$`                                     | normales Dollarzeichen                  |

Jedes `<div class="schritt">` ist eine Wisch-Seite.

## Auf dem eigenen Rechner prüfen: Live Server

Doppelklick auf `index.html` zeigt nur das Inhaltsverzeichnis – Themen darf der
Browser so aus Sicherheitsgründen nicht nachladen. Stattdessen:

1. Einmalig in VS Code die Erweiterung **„Live Server“** (von Ritwick Dey) installieren.
2. Den Projektordner in VS Code öffnen (Datei → Ordner öffnen).
3. Unten rechts auf **„Go Live“** klicken – die Seite öffnet sich im Browser.

Ab dann lädt der Browser bei jedem Speichern automatisch neu.

## Nach Änderungen an style.css oder script.js

In `index.html` bei beiden Zeilen die Nummer erhöhen (`?v=8` → `?v=9`),
sonst zeigen Handys eventuell noch die alte Fassung. Bei Themen ist das
nicht nötig, die werden immer frisch geladen.

## Bilder: JPG/PNG in WebP umwandeln

WebP-Bilder sind deutlich kleiner und laden auf dem Handy schneller.
Screenshots einfach als JPG/PNG in `themen/images/` legen, im Thema mit `.jpg`
einbinden und vor dem Hochladen einmal starten:

```
python3 assets/bilder-umwandeln.py
```

(oder im Terminal `python3 ` tippen und die Datei ins Fenster ziehen)

Das Skript macht aus jedem JPG/PNG ein WebP (höchstens 900 px breit), ändert
die Endung in den Themen auf `.webp` und legt die Originale in `originale/`
ab – diesen Ordner nicht hochladen. JPGs funktionieren aber auch ohne Umwandeln.

Einmalig nötig: `python3 -m pip install pillow`
