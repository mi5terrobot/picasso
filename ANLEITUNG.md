# piCASso – Anleitung

## Aufbau

```
index.html                 Startseite: Inhaltsverzeichnis mit Tags und Suche
assets/                    style.css, script.js, Schrift, Titelbild, favicon/
themen/
  _vorlage/thema.html      Vorlage zum Kopieren
  nullstellen-bestimmen/
    thema.html             Inhalt des Themas (Aufgabe + Schritte)
    nullstellen-1.webp     Bilder des Themas
  …
bilder-umwandeln.py        Hilfe: JPG/PNG -> WebP
originale/                 entsteht beim Umwandeln – NICHT hochladen
```

Die Startseite lädt ein Thema erst, wenn es angeklickt wird.

## Neues Thema

1. Ordner `themen/_vorlage` kopieren und umbenennen, z. B. `themen/ableitung-bestimmen`
   (nur a–z, 0–9 und `-`, keine Umlaute oder Leerzeichen).
2. `thema.html` darin ausfüllen, Screenshots in denselben Ordner legen und nur mit
   Dateinamen einbinden: `<img src="ableitung-1.jpg" alt="">`
3. In `index.html` eine Zeile ins Inhaltsverzeichnis eintragen:
   ```html
   <li data-tags="ableitung, steigung"><a href="#ableitung-bestimmen">Ableitung bestimmen</a></li>
   ```
   - `#ableitung-bestimmen` = Name des Ordners
   - `data-tags` = Suchbegriffe, durch Komma getrennt
   - Linktext = Titel (erscheint auch als Überschrift des Themas)
4. Falls JPG/PNG dabei sind: `python3 bilder-umwandeln.py` (Windows: `py bilder-umwandeln.py`)
5. Hochladen: den neuen Themen-Ordner und die `index.html`.

Reihenfolge ändern = Zeilen in `index.html` verschieben.
Ein Thema umbenennen = Ordner und `href` gleich ändern (alte Links gehen dann nicht mehr).

## Schreibweisen in thema.html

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

In `index.html` bei beiden Zeilen die Nummer erhöhen (`?v=6` → `?v=7`),
sonst zeigen Handys eventuell noch die alte Fassung.
Bei Themen ist das nicht nötig, die werden immer frisch geladen.
