"""Ordnet die Blöcke aller Vorlesungen Kapiteln/Abschnitten zu (statt nach Vorlesungsterminen)."""
import re

# GLIEDERUNG – Regeln beim Einarbeiten neuer Vorlesungen:
# * Neue Abschnitte fortlaufend nummerieren (z. B. '3.8'), auch bei LAG.
# * LAG: eher wenige, größere Abschnitte (ca. 6–15 nummerierte Aussagen); kleinere
#   Tafel-Überschriften bleiben als Zwischenüberschriften im Abschnitt.
# * Die 'h'-Regel eines Abschnitts darf nicht in einer späteren Zwischenüberschrift
#   vorkommen (sonst wird diese ausgeblendet) – möglichst eindeutigen Text wählen.
# * Lange Abschnitte (> ca. 8 Aussagen) ohne Tafel-Zwischenüberschriften: in SUBS
#   Zwischenüberschriften ergänzen ('Nr': 'Titel', vor dem Block mit dieser Nummer).

# NACHBEREITEN-SEITE – zu JEDER neuen Vorlesung zusätzlich tex/nach/<fach>-<MMTT>.tex anlegen
# (z. B. tex/nach/lag-1207.tex; Vorlage: die vorhandenen Dateien dort). Nur der Inhalt, ohne Präambel.
# Aufbau: \section*{Der rote Faden} → pro Thema ein \section*{N. …} mit „Die Idee“ in einfachen Worten,
# anschaulichen Beispielen (\begin{beispiel}{}{Titel}), ggf. tikz-Bild, „Typischer Fehler“ (\begin{bemerkung}{}{…}),
# Verweis „Im Skript: Satz~3.17“, und Kurz-Checks als \begin{beweis}[Kurz-Check: Frage?] Antwort \end{beweis}
# → am Ende „So gehst du bei Aufgaben vor“ (falls passend) und \section*{Das Wichtigste in fünf Sätzen}.
# Nichts verraten, was eine Präsenz-/Abgabeaufgabe eines Blattes löst.

# BÜCHER – nur interne Quelle (build/books.py, Rohtexte build/books/*.txt: Bosch, Fischer, Jänich, Forster/Wessoly).
# KEINE Buch-Verweise im Skript, KEINE eigenen Buch-Bereiche auf der Website. Beim Erstellen der Lernpfade
# (uebung.py LADDERS, tests.py) neben/statt eigenen Aufgaben passende Buchaufgaben übernehmen – in eigenen Worten,
# ohne Quellenangabe, eigene Lösungen. Ziel: Wer die Leiter durcharbeitet, geht den GESAMTEN Stoff der Woche durch.
# Nachbereiten-Texte dürfen sich an Büchern orientieren. Aufgaben, die laufenden Abgaben ähneln → OVERLAP, nicht nutzen.

# (Kapitel-Nr, Kapitel-Titel, [(Abschnitt-Nr, Titel, Regeln)])
# Regeln: ('h', 'text')  -> Überschrift enthält text
#         ('n', (a, b))  -> nummerierter Block mit Nummer >= a.b
#         ('l', 'lec-id')-> Beginn dieser Vorlesung
TOPICS = {
 'ana': [
  ('1', 'Die natürlichen Zahlen', [
     ('1.1', 'Die Peano-Axiome', []),
     ('1.2', 'Vollständige Induktion', [('l', 'ana-1023'), ('n', (1, 4))]),
     ('1.3', 'Mächtigkeit', [('h', '1.3'), ('n', (1, 8))])]),
  ('2', 'Die reellen Zahlen', [
     ('2.1', 'Körperaxiome', [('h', 'Kapitel 2'), ('n', (2, 1))]),
     ('2.2', 'Das Archimedische Axiom', [('h', '2.2'), ('n', (2, 12))]),
     ('2.3', 'Der Dedekindsche Schnitt', [('h', '2.3'), ('n', (2, 14))]),
     ('2.4', 'Die reellen Zahlen', [('h', '2.4'), ('n', (2, 19))])]),
  ('3', 'Folgen', [
     ('3.1', 'Folgen und ihre Grenzwerte', [('h', 'Kapitel 3'), ('h', '3.1'), ('n', (3, 1))]),
     ('3.2', 'Der Satz von Bolzano-Weierstraß', [('h', '3.2'), ('n', (3, 15))]),
     ('3.3', 'Vollständigkeit der reellen Zahlen', [('h', '3.3'), ('n', (3, 22))])]),
  ('4', 'Die komplexen Zahlen', [
     ('4', 'Die komplexen Zahlen', [('h', 'Kapitel 4'), ('n', (4, 1))])]),
  ('5', 'Reihen', [
     ('5.1', 'Reihen', [('h', 'Kapitel 5'), ('n', (5, 1))]),
     ('5.2', 'Konvergenzkriterien', [('h', '5.2'), ('n', (5, 3))]),
     ('5.3', 'p-adische Entwicklung', [('h', '5.3'), ('n', (5, 11))]),
     ('5.4', 'Umordnungssätze', [('h', '5.4'), ('n', (5, 13))]),
     ('5.5', 'Doppelreihen', [('h', '5.5'), ('n', (5, 16))]),
     ('5.6', 'Cauchyprodukt', [('h', '5.6'), ('n', (5, 19))]),
     ('5.7', 'Potenzreihen', [('h', '5.7'), ('n', (5, 21))])]),
  ('6', 'Stetigkeit', [
     ('6.1', 'Stetige Funktionen', [('h', 'Kapitel 6'), ('n', (6, 1))]),
     ('6.2', 'Grenzwerte', [('h', '6.2'), ('n', (6, 7))]),
     ('6.3', 'Zwischenwertsatz', [('h', '6.3'), ('n', (6, 13))]),
     ('6.4', 'Die Exponentialfunktion', [('h', '6.4'), ('n', (6, 16))])]),
  ('7', 'Differenzierbare Funktionen', [('7.1', 'Ableitungen', [('h', 'Kapitel 7'), ('n', (7, 1))])]),
  ('8', 'Integration', [('8.1', 'Das Riemannintegral', [('h', 'Kapitel 8'), ('n', (8, 1))])]),
 ],
 'lag': [
  ('1', 'Mengentheoretische Grundbegriffe', [
     ('1.1', 'Mengen und Notationen', []),
     ('1.2', 'Abbildungen', [('h', 'Abbildungen'), ('n', (1, 5))]),
     ('1.3', 'Äquivalenzrelationen', [('h', 'Äquivalenzrelationen'), ('n', (1, 18))])]),
  ('2', 'Gruppen, Ringe, Körper', [
     ('2.1', 'Gruppen und Homomorphismen', [('h', 'Gruppen, Ringe'), ('n', (2, 1))]),
     ('2.2', 'Untergruppen, Kern und Bild', [('h', 'Untergruppen'), ('n', (2, 15))]),
     ('2.3', 'Ringe und Körper', [('h', 'Ringe und Körper'), ('n', (2, 26))]),
     ('2.4', 'Die komplexen Zahlen', [('h', 'komplexen Zahlen'), ('n', (2, 41))])]),
  ('3', 'Vektorräume und lineare Abbildungen', [
     ('3.1', 'Vektorräume und Unterräume', [('h', 'Vektorräume und lineare'), ('n', (3, 1))]),
     ('3.2', 'Lineare Abbildungen', [('h', 'Lineare Abbildungen'), ('n', (3, 9))]),
     ('3.3', 'Erzeugendensysteme, lineare Unabhängigkeit, Basen', [('h', 'Erzeugendensysteme'), ('n', (3, 19))]),
     ('3.4', 'Der freie Vektorraum', [('h', 'freie Vektorraum'), ('n', (3, 32))]),
     ('3.5', 'Austauschsatz und Dimension', [('h', 'Austauschsatz von Steinitz und'), ('n', (3, 38))]),
     ('3.6', 'Basen in beliebigen Vektorräumen', [('h', 'nicht endlich erzeugten'), ('n', (3, 52))]),
     ('3.7', 'Der Rangsatz', [('h', 'Dimensionsformeln'), ('n', (3, 61))]),
     ('3.8', 'Direkte Summen, Summen und Komplemente', [('h', 'Direkte Summen, Summen'), ('n', (3, 66))]),
     ('3.9', 'Quotientenvektorräume', [('h', 'Quotientenvektorräume'), ('n', (3, 74))]),
     ('3.10', 'Homomorphismenräume', [('h', 'Homomorphismenräume'), ('n', (3, 80))]),
     ('3.11', 'Der Dualraum', [('h', 'Dualraum'), ('n', (3, 85))])]),
  ('4', 'Matrizen und lineare Abbildungen', [
     ('4.1', 'Matrixdarstellungen und Basiswechsel', [('h', 'Matrixdarstellungen linearer'), ('n', (4, 18))])]),
 ],
}
# Zwischenüberschriften für lange Abschnitte ohne eigene Tafel-Überschriften (vor Block mit dieser Nummer)
SUBS = {
 'lag': {
  '1.5': 'Grundbegriffe', '1.12': 'Komposition und Umkehrabbildung', '1.17': 'Mächtigkeit',
  '1.18': 'Äquivalenzrelationen und Klassen', '1.21': 'Kongruenz modulo n',
  '3.1': 'Vektorräume', '3.7': 'Familien und Durchschnitte',
  '3.19': 'Erzeugendensysteme', '3.28': 'Lineare Unabhängigkeit und Basen',
  '3.38': 'Charakterisierung von Basen', '3.40': 'Austauschsatz von Steinitz', '3.46': 'Dimension',
  '3.52': 'Ordnungen und das Lemma von Zorn', '3.56': 'Existenz von Basen allgemein',
  '3.63': 'Rang und Folgerungen', '3.68': 'Summe von Unterräumen', '3.71': 'Komplemente', '3.76': 'Projektion und Komplement', '3.78': 'Universelle Eigenschaft und Homomorphiesatz',
  '4.21': 'Smith-Normalform', '4.23': 'Komposition und Isomorphismen',
 },
}
BOX = {'definition', 'satz', 'prop', 'lemma', 'korollar', 'notation', 'bemerkung', 'beispiel'}

def slug(s):
    s = s.lower().replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue').replace('ß', 'ss')
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

def plain(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).replace(' ', ' ')

def nr_tuple(nr):
    m = re.match(r'^(\d+)\.(\d+)$', nr or '')
    return (int(m.group(1)), int(m.group(2))) if m else None

def assign(course, lectures):
    secs = []
    for cnum, ctitle, lst in TOPICS[course]:
        for snum, stitle, rules in lst:
            sid = '%s-%s' % (course, slug((snum + '-' + stitle) if snum else (cnum + '-' + stitle)))
            secs.append({'id': sid, 'chap': cnum, 'chapTitle': ctitle, 'num': snum, 'title': stitle, 'rules': rules, 'parts': []})
    G = {'id': course + '-grossuebung', 'chap': 'G', 'chapTitle': 'Großübungen', 'num': '', 'title': 'Großübungen', 'rules': [], 'parts': []}

    def match(rule, lec, b, first):
        t, v = rule
        if t == 'l':
            return first and lec['id'] == v
        if t == 'h':
            return b['kind'] == 'heading' and v in plain(b['html'])
        if t == 'n':
            nt = nr_tuple(b.get('nr'))
            return b['kind'] in BOX and nt is not None and nt >= v and 'Wiederholung' not in (b.get('title') or '')
        return False

    cur = 0
    block_sec = {}
    for lec in lectures:
        saved = None
        part = None
        for k, b in enumerate(lec['blocks']):
            if b['kind'] == 'heading' and 'Großübung' in plain(b['html']):
                saved = cur if saved is None else saved
                target = G
                b['secHead'] = True
            elif saved is not None:
                target = G
            else:
                for j in range(cur + 1, min(cur + 8, len(secs))):
                    hit = [r for r in secs[j]['rules'] if match(r, lec, b, k == 0)]
                    if hit:
                        cur = j
                        if b['kind'] == 'heading' and any(r[0] == 'h' for r in hit):
                            b['secHead'] = True
                        break
                target = secs[cur]
                if b['kind'] == 'heading' and any(r[0] == 'h' and r[1] in plain(b['html']) for r in target['rules']):
                    b['secHead'] = True
            if part is None or part['sec'] is not target:
                part = {'sec': target, 'lec': lec['id'], 'ids': []}
                target['parts'].append(part)
            part['ids'].append(b['id'])
            block_sec[b['id']] = target['id']
    nb = {b['id']: b for lec in lectures for b in lec['blocks']}
    out = []
    for s in secs + [G]:
        if not s['parts']:
            continue
        nrs = [nr_tuple(nb.get(i, {}).get('nr')) for p in s['parts'] for i in p['ids'] if nb.get(i, {}).get('kind') in BOX]
        nrs = sorted(n for n in nrs if n)
        rng = ('%d.%d' % nrs[0] + ('–%d.%d' % nrs[-1] if nrs[-1] != nrs[0] else '')) if nrs and s['chap'] != 'G' else ''
        out.append({'id': s['id'], 'chap': s['chap'], 'chapTitle': s['chapTitle'], 'num': s['num'], 'title': s['title'], 'range': rng,
                    'parts': [{'lec': p['lec'], 'ids': p['ids']} for p in s['parts']]})
    return out, block_sec
