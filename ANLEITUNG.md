# piCASso – Anleitung

## Aufbau

```
index.html                 Startseite: Inhaltsverzeichnis mit Tags und Suche
assets/                    style.css, script.js, Schrift, Titelbild, favicon/
themen/
  _vorlage.html            Vorlage zum Kopieren
  nullstellen-bestimmen.html   ein Thema = eine Datei (Aufgabe + Schritte)
  …
  images/                  alle Bilder der Themen
    nullstellen-bestimmen-1.webp
    nullstellen-bestimmen-2.webp
    …
bilder-umwandeln.py        Hilfe: JPG/PNG -> WebP
originale/                 entsteht beim Umwandeln – NICHT hochladen
```

Die Startseite lädt ein Thema erst, wenn es angeklickt wird.
Die Suche durchsucht Titel und Tags; ✕ oder Esc leert sie, beim Verlassen
eines Themas wird sie automatisch geleert.

## Neues Thema

1. `themen/_vorlage.html` kopieren und umbenennen, z. B. `themen/ableitung-bestimmen.html`
   (nur a–z, 0–9 und `-`, keine Umlaute oder Leerzeichen).
2. Screenshots in `themen/images/` legen. **Jedes Bild beginnt mit dem Namen des
   Themas:** `ableitung-bestimmen-1.jpg`, `ableitung-bestimmen-2.jpg`, …
   Dann stehen die Bilder eines Themas immer beieinander und können sich nie
   gegenseitig überschreiben. Einbinden: `<img src="images/ableitung-bestimmen-1.jpg" alt="">`
3. In `index.html` eine Zeile ins Inhaltsverzeichnis eintragen:
   ```html
   <li data-tags="ableitung, steigung"><a href="#ableitung-bestimmen">Ableitung bestimmen</a></li>
   ```
   - `#ableitung-bestimmen` = Dateiname ohne `.html`
   - `data-tags` = Suchbegriffe, durch Komma getrennt
   - Linktext = Titel (erscheint auch als Überschrift des Themas)
4. Falls JPG/PNG dabei sind: `python3 bilder-umwandeln.py` (Windows: `py bilder-umwandeln.py`)
5. Hochladen: die neue Themen-Datei, die neuen Bilder und die `index.html`.

Reihenfolge ändern = Zeilen in `index.html` verschieben.
Ein Thema umbenennen = Datei und `href` gleich ändern (alte Links gehen dann nicht mehr).
Ein Thema löschen = Datei, Zeile in `index.html` und die Bilder `thema-name-*.webp` löschen.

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

Doppelklick auf `index.html` zeigt nur das Inhaltsverzeichnis – Themen darf der Browser
so aus Sicherheitsgründen nicht nachladen. Stattdessen:

- **Terminal:** im Projektordner `python3 -m http.server` starten,
  dann im Browser `http://localhost:8000` öffnen (Beenden mit Strg+C), oder
- **VS Code:** Erweiterung „Live Server“ installieren, Rechtsklick auf
  `index.html` → „Open with Live Server“.

Auf dem Webserver ist nichts davon nötig.

## Nach Änderungen an style.css oder script.js

In `index.html` bei beiden Zeilen die Nummer erhöhen (`?v=7` → `?v=8`),
sonst zeigen Handys eventuell noch die alte Fassung.
Bei Themen ist das nicht nötig, die werden immer frisch geladen.
