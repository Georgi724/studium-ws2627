"""Stundenplan, Semesterdaten und automatisch erzeugter Tagesplan."""
import datetime as dt

D = dt.date
SEM_START = D(2026, 10, 19)          # Woche 1 beginnt
SEM_END = D(2027, 2, 12)             # Annahme: letzter Vorlesungstag
BREAKS = [(D(2026, 12, 21), D(2027, 1, 1), 'Weihnachtspause (Annahme)')]
PLAN_FROM = D(2026, 11, 30)          # ab hier Aufgaben erzeugen
ANA_TIME = '23:59'                   # Uhrzeit der Ana-Abgabe am Freitag (unbekannt)

EXTRA_COURSES = {'eip': {'name': 'Einführung in die Programmierung', 'short': 'EiP'}}

# Tag, Beginn, Ende, Fach, Art, Raum
TIMETABLE = [
    ('Mo', '08:15', '09:45', 'lag', 'Vorlesung', 'C01'),
    ('Mo', '12:15', '13:45', 'lag', 'Übung', ''),
    ('Di', '10:15', '11:45', 'ana', 'Übung', '04-512'),
    ('Di', '12:15', '13:45', 'ana', 'Vorlesung', 'C02'),
    ('Di', '14:15', '15:45', 'eip', 'Vorlesung', '00 212 S1'),
    ('Mi', '10:15', '11:45', 'eip', 'Übung', ''),
    ('Mi', '12:15', '13:45', 'lag', 'Tutorium', '03-428'),
    ('Fr', '08:15', '09:45', 'ana', 'Vorlesung', 'N1'),
    ('Fr', '10:15', '11:45', 'ana', 'Tutorium', 'N6'),
    ('Fr', '12:15', '13:45', 'lag', 'Vorlesung', 'N1'),
]

def in_break(d):
    return any(a <= d <= b for a, b, _ in BREAKS)

def lecture_week_index(monday):
    """Vorlesungswoche (1, 2, ...) ohne Pausenwochen."""
    k = 0
    m = SEM_START
    while m <= monday:
        if not in_break(m):
            k += 1
        m += dt.timedelta(days=7)
    return k

def build(lectures, ueb):
    tasks = {}
    deadlines = []
    weeks = []
    DUR = {'nacharbeiten': 60, 'praesenz': 30, 'hausaufgabe': 120, 'abgabe-prep': 90, 'abgabe': 15, 'leiter': 60, 'upload': 15}
    def add(d, course, text, kind, ref=None, when='', short=None, dur=None, at=None):
        key = d.isoformat()
        tid = '%s-%s-%s' % (key, course, sum(ord(ch) * (k + 1) for k, ch in enumerate(text)) % 10**6)
        tasks.setdefault(key, []).append({'id': tid, 'course': course, 'text': text, 'short': short or text, 'kind': kind, 'ref': ref or {},
                                          'when': when, 'dur': dur or DUR.get(kind, 60), 'at': at})

    def latest_ladder(course, w):
        cands = [L for L in ueb['ladders'] if L['course'] == course and L['week'] <= w]
        if not cands:
            return None
        return max(cands, key=lambda L: L['week'])['id']

    monday = PLAN_FROM - dt.timedelta(days=PLAN_FROM.weekday())
    while monday <= SEM_END + dt.timedelta(days=7):
        if in_break(monday):
            monday += dt.timedelta(days=7); continue
        w = lecture_week_index(monday)
        day = lambda k: monday + dt.timedelta(days=k)
        la, lf = latest_ladder('ana', w), latest_ladder('lag', w)
        # Montag
        add(day(0), 'lag', 'LAG-Vorlesung vom Mo nacharbeiten: Skript lesen, Beweise selbst nachvollziehen', 'nacharbeiten', {'course': 'lag', 'date': day(0).isoformat()}, 'abends', 'LAG-VL nacharbeiten')
        if w - 1 >= 1:
            add(day(0), 'ana', 'Ana Blatt %d: Präsenzaufgaben ansehen (Übung morgen)' % (w - 1), 'praesenz', {'sheet': 'ana-b%d' % (w - 1)}, '', 'Ana Präsenz %d ansehen' % (w - 1))
        # Dienstag
        add(day(1), 'ana', 'Ana-Vorlesung vom Di nacharbeiten', 'nacharbeiten', {'course': 'ana', 'date': day(1).isoformat()}, 'abends', 'Ana-VL nacharbeiten')
        if w - 1 >= 1:
            add(day(1), 'lag', 'LAG Abgabe %d: Lösungen sauber aufschreiben' % (w - 1), 'abgabe-prep', {'sheet': 'lag-a%d' % (w - 1)}, '', 'LAG Abgabe %d aufschreiben' % (w - 1))
        # Mittwoch
        if w - 1 >= 1:
            add(day(2), 'lag', 'LAG Abgabe %d abgeben: nach dem Tutorium, Zettelkasten 4. OG Staudingerweg 9' % (w - 1), 'abgabe', {'sheet': 'lag-a%d' % (w - 1)}, '13:45', 'LAG Abgabe %d abgeben' % (w - 1), 15, '13:45')
            deadlines.append({'date': day(2).isoformat(), 'time': '13:45', 'course': 'lag', 'text': 'LAG Abgabeaufgaben %d' % (w - 1), 'assumed': False})
            add(day(2), 'ana', 'Ana Blatt %d: Abgabeaufgaben lösen' % (w - 1), 'hausaufgabe', {'sheet': 'ana-b%d' % (w - 1)}, '', 'Ana Blatt %d lösen' % (w - 1))
        if la:
            add(day(2), 'ana', 'Üben Ana: Übungsleiter Level 1–2', 'leiter', {'ladder': la, 'levels': [1, 2]}, '', 'Üben Ana · L1–2')
        # Donnerstag
        if w - 1 >= 1:
            add(day(3), 'ana', 'Ana Blatt %d: Abgabeaufgaben fertig lösen und aufschreiben' % (w - 1), 'abgabe-prep', {'sheet': 'ana-b%d' % (w - 1)}, '', 'Ana Blatt %d aufschreiben' % (w - 1))
        if lf:
            add(day(3), 'lag', 'Üben LAG: Übungsleiter Level 1–3', 'leiter', {'ladder': lf, 'levels': [1, 2, 3]}, '', 'Üben LAG · L1–3', 75)
        # Freitag
        if w - 1 >= 1:
            add(day(4), 'ana', 'Ana Blatt %d: Abgabeaufgaben abgeben' % (w - 1), 'abgabe', {'sheet': 'ana-b%d' % (w - 1)}, '', 'Ana Blatt %d abgeben' % (w - 1))
            deadlines.append({'date': day(4).isoformat(), 'time': ANA_TIME, 'course': 'ana', 'text': 'Ana Blatt %d Abgabeaufgaben' % (w - 1), 'assumed': True})
        add(day(4), 'ana', 'Ana-Vorlesung vom Fr nacharbeiten', 'nacharbeiten', {'course': 'ana', 'date': day(4).isoformat()}, 'abends', 'Ana-VL nacharbeiten')
        add(day(4), 'lag', 'LAG-Vorlesung vom Fr nacharbeiten', 'nacharbeiten', {'course': 'lag', 'date': day(4).isoformat()}, 'abends', 'LAG-VL nacharbeiten')
        add(day(4), 'all', 'Tafelfotos der Woche in AlleTafelBilder hochladen', 'upload', {}, '', 'Tafelfotos hochladen')
        # Samstag
        add(day(5), 'lag', 'LAG Abgabe %d: Aufgaben lösen' % w, 'hausaufgabe', {'sheet': 'lag-a%d' % w}, '', 'LAG Abgabe %d lösen' % w)
        # Sonntag
        add(day(6), 'lag', 'LAG Präsenzaufgaben %d ansehen (Übung morgen)' % w, 'praesenz', {'sheet': 'lag-p%d' % w}, '', 'LAG Präsenz %d ansehen' % w)
        if la or lf:
            add(day(6), 'all', 'Üben: Übungsleiter Level 3–4 (Ana und LAG)', 'leiter', {'ladder': la or lf, 'ladder2': lf if la else None, 'levels': [3, 4]}, '', 'Üben · L3–4', 90)
        weeks.append({'w': w, 'mon': day(0).isoformat(), 'sun': day(6).isoformat(),
                      'items': [
                        {'course': 'lag', 'type': 'Abgabe', 'title': 'LAG Abgabeaufgaben %d' % (w - 1), 'sheet': 'lag-a%d' % (w - 1), 'due': day(2).isoformat(), 'dueTime': '13:45', 'where': 'nach dem Tutorium, Zettelkasten 4. OG Staudingerweg 9'},
                        {'course': 'ana', 'type': 'Abgabe', 'title': 'Ana Blatt %d · Abgabeaufgaben' % (w - 1), 'sheet': 'ana-b%d' % (w - 1), 'due': day(4).isoformat(), 'dueTime': ''},
                        {'course': 'lag', 'type': 'Präsenz', 'title': 'LAG Präsenzaufgaben %d' % (w - 1), 'sheet': 'lag-p%d' % (w - 1), 'due': day(0).isoformat(), 'dueTime': '12:15', 'where': 'Übung Mo'},
                        {'course': 'ana', 'type': 'Präsenz', 'title': 'Ana Blatt %d · Präsenzaufgaben' % (w - 1), 'sheet': 'ana-b%d' % (w - 1), 'due': day(1).isoformat(), 'dueTime': '10:15', 'where': 'Übung Di'},
                      ] if w > 1 else [],
                      'ladders': [x for x in (la, lf) if x]})
        monday += dt.timedelta(days=7)

    return {'weeks': weeks, 'timetable': [dict(zip(['day', 'start', 'end', 'course', 'type', 'room'], t)) for t in TIMETABLE],
            'semStart': SEM_START.isoformat(), 'semEnd': SEM_END.isoformat(),
            'breaks': [{'from': a.isoformat(), 'to': b.isoformat(), 'label': l} for a, b, l in BREAKS],
            'extraCourses': EXTRA_COURSES, 'tasks': tasks, 'deadlines': deadlines}
