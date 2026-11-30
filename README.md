# Studium WS 26/27

- `site/`: fertige Website (statisch). Wird bei jedem Push automatisch veröffentlicht.
- `tex/`: LaTeX-Quellen der Vorlesungsskripte.
- `build/`: Skripte, die aus `tex/` die Website-Daten erzeugen (`python3 build/build.py`).

## Wöchentlicher Ablauf
1. Tafelfotos sortieren, neue Skripte als `tex/ana1_MMDD.tex` / `tex/lag1_MMDD.tex` anlegen.
2. Wegweiser/Übungsleitern in `build/uebung.py`, Plan-Regeln in `build/plan.py`.
3. `npm i` (KaTeX), dann `python3 build/build.py` → aktualisiert `site/data/`.
4. Commit + Push → Vercel veröffentlicht automatisch.

Fortschritt-Sync: Supabase-Projekt `studium` (Tabelle `progress`, RLS pro Nutzer).
