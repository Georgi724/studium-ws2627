# Studium-Dashboard WS 26/27

Statische Website, die keinen Server und keine Datenbank braucht.

- `index.html` direkt im Browser öffnen. Das funktioniert auch lokal aus OneDrive, ohne Internet.
- Die Inhalte liegen in `data/`: `core.js` (Stundenplan, Aufgaben, Übungen, Suchindex) und `data/lec/*.js` (je eine Datei pro Vorlesung, wird bei Bedarf nachgeladen).
- Der Fortschritt (abgehakte Aufgaben, gelöste Übungen, „nachgearbeitet“) wird im Browser gespeichert (localStorage). Über das Menü „…“ kannst du ihn exportieren und importieren.

## Online stellen (privat)

Die Seite enthält Tafelbilder-Abschriften, Inhalte aus dem Prof-Skript und Max' Mitschrift. Sie sollte deshalb **nicht offen im Netz** stehen.

Empfehlung: **Cloudflare Pages + Cloudflare Access** (beides kostenlos).
1. Auf dash.cloudflare.com: Workers & Pages → Create → Pages → „Upload assets“ → diesen Ordner hochladen. Du bekommst eine Adresse `…pages.dev`.
2. Zero Trust → Access → Application hinzufügen für diese Domain, Regel: nur deine E-Mail-Adresse. Danach fragt die Seite beim Öffnen nach einem Einmal-Code per Mail.

Einfacher, aber ohne Login: Netlify Drop (app.netlify.com/drop), Ordner reinziehen. Dann ist die Seite nur durch die unbekannte URL geschützt. Suchmaschinen sind per `noindex` ausgeschlossen.

## Aktualisierung

Neue Skripte, Blätter und Übungen erzeugt Claude jede Woche aus den LaTeX-Quellen (`src/build.py`). Danach einfach den Ordner `site/` neu hochladen.
