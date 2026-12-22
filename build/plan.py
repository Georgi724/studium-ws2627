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
# Einmalige Termine (Tests etc.), erscheinen fest im Stundenplan
EVENTS = [
    {'date': '2026-12-15', 'start': '14:00', 'end': '16:00', 'course': 'eip', 'type': 'Zwischenklausur', 'room': 'S1', 'note': '14:00 s.t., 100 Min, 100 Punkte; erlaubt: 1 A4-Cheat-Sheet beidseitig handschriftlich'},
    {'date': '2027-01-08', 'start': '09:00', 'end': '10:00', 'course': 'ana', 'type': 'Test', 'room': 'N1', 'note': 'in der Vorlesung, 9:00, 60 Min; Stoff vermutlich Kap. 2–5'},
    {'date': '2026-12-11', 'start': '12:00', 'end': '12:15', 'course': 'lag', 'type': 'Zwischentest 2', 'room': 'N1', 'note': '12:00 s.t., 5 Min vorher da sein; Dauer unbekannt'},
]
TIMETABLE = [
    ('Mo', '08:15', '09:45', 'lag', 'Vorlesung', 'C01'),
    ('Mo', '10:15', '11:45', 'lag', 'Übung', ''),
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
    deadlines = [{'date': e['date'], 'time': e['start'], 'course': e['course'], 'text': ({'ana':'Ana ','lag':'LAG ','eip':'EiP '}[e['course']]) + e['type'], 'assumed': False} for e in EVENTS]
    weeks = []
    DUR = {'nacharbeiten': 60, 'praesenz': 30, 'hausaufgabe': 120, 'abgabe-prep': 90, 'abgabe': 15, 'leiter': 60, 'upload': 15}
    def add(d, course, text, kind, ref=None, when='', short=None, dur=None, at=None):
        key = d.isoformat()
        tid = '%s-%s-%s' % (key, course, sum(ord(ch) * (k + 1) for k, ch in enumerate(text)) % 10**6)
        tasks.setdefault(key, []).append({'id': tid, 'course': course, 'text': text, 'short': short or text, 'kind': kind, 'ref': ref or {},
                                          'when': when, 'dur': dur or DUR.get(kind, 60), 'at': at})

    def latest_ladder(course, w):
        cands = [L for L in ueb['ladders'] if L['course'] == course and L['week'] == w]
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
        # Nur noch Abgaben als Aufgaben; Üben/Nachbereiten läuft über den Lernpfad
        if w - 1 >= 1:
            add(day(2), 'lag', 'LAG Abgabe %d abgeben: nach dem Tutorium, Zettelkasten 4. OG Staudingerweg 9' % (w - 1), 'abgabe', {'sheet': 'lag-a%d' % (w - 1)}, '13:45', 'LAG Abgabe %d abgeben' % (w - 1), 15, '13:45')
            deadlines.append({'date': day(2).isoformat(), 'time': '13:45', 'course': 'lag', 'text': 'LAG Abgabeaufgaben %d' % (w - 1), 'assumed': False})
            add(day(4), 'ana', 'Ana Blatt %d: Abgabeaufgaben abgeben' % (w - 1), 'abgabe', {'sheet': 'ana-b%d' % (w - 1)}, '', 'Ana Blatt %d abgeben' % (w - 1))
            deadlines.append({'date': day(4).isoformat(), 'time': ANA_TIME, 'course': 'ana', 'text': 'Ana Blatt %d Abgabeaufgaben' % (w - 1), 'assumed': True})
        weeks.append({'w': w, 'mon': day(0).isoformat(), 'sun': day(6).isoformat(),
                      'items': [
                        {'course': 'lag', 'type': 'Abgabe', 'title': 'LAG Abgabeaufgaben %d' % (w - 1), 'sheet': 'lag-a%d' % (w - 1), 'due': day(2).isoformat(), 'dueTime': '13:45', 'where': 'nach dem Tutorium, Zettelkasten 4. OG Staudingerweg 9'},
                        {'course': 'ana', 'type': 'Abgabe', 'title': 'Ana Blatt %d · Abgabeaufgaben' % (w - 1), 'sheet': 'ana-b%d' % (w - 1), 'due': day(4).isoformat(), 'dueTime': ''},
                        {'course': 'lag', 'type': 'Präsenz', 'title': 'LAG Präsenzaufgaben %d' % (w - 1), 'sheet': 'lag-p%d' % (w - 1), 'due': day(0).isoformat(), 'dueTime': '10:15', 'where': 'Übung Mo'},
                        {'course': 'ana', 'type': 'Präsenz', 'title': 'Ana Blatt %d · Präsenzaufgaben' % (w - 1), 'sheet': 'ana-b%d' % (w - 1), 'due': day(1).isoformat(), 'dueTime': '10:15', 'where': 'Übung Di'},
                      ] if w > 1 else [],
                      'ladders': [x for x in (la, lf) if x]})
        monday += dt.timedelta(days=7)

    return {'weeks': weeks, 'timetable': [dict(zip(['day', 'start', 'end', 'course', 'type', 'room'], t)) for t in TIMETABLE],
            'semStart': SEM_START.isoformat(), 'semEnd': SEM_END.isoformat(),
            'breaks': [{'from': a.isoformat(), 'to': b.isoformat(), 'label': l} for a, b, l in BREAKS],
            'extraCourses': EXTRA_COURSES, 'events': EVENTS, 'tasks': tasks, 'deadlines': deadlines}
