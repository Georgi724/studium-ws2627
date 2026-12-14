<!-- EiP – Einführung in die Programmierung (Prof. Schömer), WS 26/27.
Quelle: Moodle-Kurs 184459 (Vorlesungen 01–08 als Notebooks, Take-Home 01–08, In-Class 01–06).
Format: "## id | Titel | tag" startet einen Abschnitt. tag ∈ {start, neu, wichtig, ueberfliegen, aufgaben}.
Lösungen in <details class="sol" markdown="1"><summary>Lösung</summary> … </details>. -->

## start | Zwischenklausur: das Wichtigste vorab | start

<div class="eip-facts" markdown="1">

| | |
|---|---|
| **Wann** | Di 15.12., **14:00–16:00 s.t.**, S1 (Vorlesungszeit) |
| **Dauer / Punkte** | 100 Minuten, bis zu **100 Punkte** für den Punktepool |
| **Hilfsmittel** | **ein DIN-A4-Blatt, beidseitig handschriftlich** (Cheat Sheet). Sonst nichts. |
| **Form** | Programmieren auf Papier, wie die In-Class-Blätter |
| **Angemeldet** | ja |

</div>

**Warum die Zwischenklausur für dich wichtig ist:** Für die Klausurzulassung brauchst du **75 Punkte** im Punktepool. Du hast im Moment **14** (In-Class 2: 7,5/10, In-Class 6: 6,5/20; In-Class 4 fehlt). Übrig sind die Zwischenklausur (100) und zwei In-Class-Tests im Januar (je 30). Mit **etwa 60 Punkten morgen** bist du praktisch durch.

**Was drankommt:** Alles aus Vorlesung 01–08: Grundlagen, Schleifen, Listen, binäre Suche, 2D-Felder, Graphen/Breitensuche, Funktionen, Rekursion, Mergesort, Backtracking.

**So ist diese Seite gebaut:**

- **Neu für dich** markiert die Theorie: Graphen, Breitensuche, Rekursion, Backtracking, Laufzeitanalyse. Diese Abschnitte sind ausführlich erklärt, mit durchgerechneten Beispielen.
- **Klausurwichtig** sind Algorithmen und Beweise, die genau in Schömers Form abgefragt werden, z. B. Bubblesort mit Invariante oder die binäre Suche.
- **Kurz überfliegen** ist Python-Grundwissen. Du kennst Python, dort stehen nur die Details, die auf Papier gern schiefgehen.
- Am Ende stehen die **Aufgabentypen** aus den In-Class-Blättern, **16 Übungsaufgaben** mit Lösungen und ein **Cheat-Sheet-Vorschlag**.

**Neu: Abschnitt 14 ist Schömers echte Zwischenklausur von 2023/24 mit Lösungen.** Das ist die wichtigste Übung, mach sie unbedingt einmal mit Uhr auf Papier.

**Plan für heute (etwa 5 Stunden):**

1. Abschnitte 1–3 (Python-Details, Programmablaufpläne, Referenzen) zügig, **30 min**
2. Abschnitte 6–12 gründlich, Schritt für Schritt: Binäre Suche, Matrizen, Graphen, Breitensuche, Rekursion, Hanoi/Mergesort, Backtracking. Bei jedem durchgerechneten Beispiel selbst mitrechnen und den Code einmal **ohne Hinschauen auf Papier** schreiben. Am Ende jedes Abschnitts steht eine Checkliste. **2,5–3 Stunden**
3. Aufgabentypen + Übungsaufgaben auf Papier, **75 min**
4. Cheat Sheet schreiben, **30 min**. Das Schreiben ist schon die halbe Wiederholung.

## python | 1. Python-Details, die in der Klausur zählen | ueberfliegen

Du kennst Python. Hier stehen nur die Stellen, die beim Programmieren **auf Papier** (ohne Interpreter) gern schiefgehen. Wenn dir alles bekannt vorkommt: weiter zu Abschnitt 2.

**Syntax**

- Blöcke durch **Einrückung** und **Doppelpunkt**, keine Klammern: `if x > 0:`, `while b > 0:`, `for i in range(n):`, `def f(x):`. Auf Papier sauber einrücken, das ist Teil der Syntax.
- `elif` statt `else if`. Kein `switch`, kein `do-while`.
- **Kein `++`/`--`**: `x += 1`.
- Logik mit Wörtern: `and`, `or`, `not`. `True`/`False` groß geschrieben. `^` ist XOR (in der Vorlesung für `bool` benutzt).
- Vergleichsketten gehen: `0 <= x < n`.
- Keine Deklarationen, keine Typen: Eine Variable entsteht bei der ersten Zuweisung.

**Zahlen (Klausurfalle!)**

| Ausdruck | Ergebnis | Achtung |
|---|---|---|
| `7 / 2` | `3.5` | `/` ist **immer** float, auch `21 / 7` ergibt `3.0` |
| `7 // 2` | `3` | ganzzahlige Division |
| `-7 // 2` | `-4` | `//` rundet **ab** (floor), nicht Richtung 0 |
| `-7 % 2` | `1` | Rest hat das Vorzeichen des **Divisors** |
| `2 ** 10` | `1024` | `**` ist Potenz (`^` ist XOR!) |
| `int(3.9)`, `int(-3.9)` | `3`, `-3` | `int()` schneidet ab |
| `10**85 + 1` | exakt | `int` ist **beliebig groß**, kein Überlauf |
| `3*0.1 - 0.3` | `5.55e-17` | float hat Rundungsfehler (wie `double`) |

Merke: Für ganzzahlige Algorithmen (Euklid, binäre Suche `mitte = (links+rechts)//2`, Ziffern) **immer `//`**. Ein `/` macht aus dem Index einen float, und `L[2.0]` ist ein Fehler.

**Ein- und Ausgabe**

- `input('n = ')` liefert **immer einen String**. Also `n = int(input('n = '))` bzw. `float(...)`.
- `print(a, b)` trennt mit Leerzeichen. `print(x, end='')` ohne Zeilenumbruch.
- Formatierung wie in der Vorlesung: `print('%.2f' % x)`, `'%10.2f'`: 10 Zeichen breit, 2 Nachkommastellen. Oder `'Kapital = ' + str(K)`.

**Mehrfachzuweisung (kommt oft vor)**

```python
a, b = b, a + b      # rechte Seite wird ZUERST komplett ausgewertet
```

Das ist **nicht** dasselbe wie `a = b` gefolgt von `b = a + b`. Mit der Mehrfachzuweisung tauscht man ohne Hilfsvariable: `x, y = y, x`. In der Vorlesung wird trotzdem oft mit `hilf` getauscht. Beides ist richtig.

**Strings**

- `'...'` oder `"..."`, **unveränderlich**: `s[0] = 'X'` ist ein Fehler.
- `len(s)`, `s[i]`, `s[-1]` (letztes Zeichen), `s + t`, `3 * 'ab'` ergibt `'ababab'`.
- Vergleich `<` ist **lexikographisch** nach Zeichencode: `'Zebra' < 'apfel'` ist `True` (Großbuchstaben vor Kleinbuchstaben), `'10' < '9'` ist `True`.
- `zeile.split()` zerlegt an Leerraum, `split('\t')` bzw. `split(',')` an Trennzeichen. `zeile.rstrip()` entfernt `'\n'` am Ende.

## schleifen | 2. Kontrollfluss: Schleifen, else, Programmablaufpläne | wichtig

**`range` genau kennen**

| Aufruf | Werte |
|---|---|
| `range(5)` | 0, 1, 2, 3, 4 |
| `range(2, 6)` | 2, 3, 4, 5 (Ende **exklusiv**) |
| `range(10, -1, -1)` | 10, 9, …, 0 |
| `range(10, 0, -3)` | 10, 7, 4, 1 |
| `range(1, n)` | 1, …, n−1 (z. B. Bubblesort-Phasen) |

`for x in L:` läuft direkt über die **Elemente** einer Liste (oder die Zeichen eines Strings, oder die Zeilen einer Datei).

**`break`, `continue` und das `else` bei Schleifen (neu, sehr klausurrelevant)**

Eine `while`- oder `for`-Schleife darf einen `else`-Teil haben. Er wird ausgeführt, **wenn die Schleife normal endet, also nicht per `break`**. Schömer benutzt das ständig, zum Beispiel beim Primtest:

```python
n = int(input('n = '))
x = 2
while x * x <= n:
    if n % x == 0:
        print('ist nicht prim.')
        break
    x = x + 1
else:
    print('ist prim.')        # nur, wenn KEIN Teiler gefunden wurde
```

Typisches Muster „Suche, sonst …“: `for … : if gefunden: …; break` und `else: nicht gefunden`. So auch bei der binären Suche (`gefunden = False` im `else`) und bei der Graphfärbung.

`continue` springt sofort zum nächsten Schleifendurchlauf (beim Sudoku: das eigene Feld überspringen).

**Programmablaufpläne (PAP) – kommen in den In-Class-Blättern dran**

| Symbol | Bedeutung |
|---|---|
| Oval (abgerundet) | Start / Ende |
| Parallelogramm | Ein- oder Ausgabe (`input`, `print`) |
| Rechteck | Anweisung / Zuweisung |
| Raute | Bedingung mit Ausgängen „ja“/„nein“ |
| Pfeil zurück nach oben | Schleife |

**PAP in Python übersetzen:** Ein Pfeil, der **vor** eine Raute zurückführt, ist eine `while`-Schleife. Achte darauf, ob die Raute die **Abbruch**- oder die **Weiterlauf**-Bedingung ist. Steht in der Raute `n == 0 ?` mit „ja“ → Ende, dann heißt die Schleife `while n != 0:`. Eine Raute mit einem Zweig, der wieder zusammenläuft, ist ein `if` ohne `else`.

**Wertetabelle (Schreibtischtest):** Eine Spalte pro Variable und eine Zeile pro Schleifendurchlauf, eingetragen wird der Zustand **am Ende** des Durchlaufs. Die erste Zeile ist der Startzustand. Saubere Tabellen bringen hier sichere Punkte.

## daten | 3. Listen, 2D-Felder, Dateien, Funktionen und Referenzen | wichtig

**Listen (= „Felder“ in der Vorlesung)**

| Operation | Bedeutung | Laufzeit |
|---|---|---|
| `L = []`, `L = [1, 2, 3]` | neue Liste | |
| `L.append(x)` | hinten anhängen | O(1) |
| `L.pop()` | letztes Element entfernen und zurückgeben | O(1) |
| `L.pop(0)` | erstes Element entfernen (Warteschlange bei BFS) | O(n) |
| `len(L)`, `L[i]`, `L[-1]` | Länge, Zugriff, letztes Element | O(1) |
| `L.index(x)` | erste Position von x (Fehler, falls nicht drin) | O(n) |
| `x in L` | enthalten? | O(n) |
| `L[a:b]` | **neue** Liste mit den Elementen a…b−1 (Kopie!) | O(b−a) |
| `L[:]` | flache Kopie | O(n) |
| `L + M` | neue, zusammengefügte Liste | |
| `L.sort()` | sortiert **in place** | O(n log n) |

**Achtung:** In den In-Class-Aufgaben steht oft „Verwenden Sie keinen Ausdruck der Form `(x in A)`“ oder „sortieren Sie nicht“. Dann muss alles mit eigenen Schleifen und Vergleichen einzelner Elemente gehen.

**Zweidimensionale Felder – die große Falle**

```python
M = [[0 for j in range(m)] for i in range(n)]   # RICHTIG: n Zeilen, m Spalten
M = [[0] * m] * n                               # FALSCH: n-mal DIESELBE Zeile!
```

Bei der falschen Version ändert `M[0][0] = 1` alle Zeilen gleichzeitig. Zugriff mit `M[i][j]` (Zeile i, Spalte j). `len(M)` ist die Zeilenzahl, `len(M[0])` die Spaltenzahl.

**Dateien (Vorlesung 04/05)**

```python
datei = open('data/Staedte.txt', 'r', encoding='utf-8')
for zeile in datei:                  # zeilenweise lesen
    daten = zeile.rstrip().split('\t')
    ...
datei.close()

datei = open('out.txt', 'w')
datei.write(wort + '\n')
datei.close()
```

`datei.readline()` liest eine einzelne Zeile, z. B. die Kopfzeile mit Knoten- und Kantenzahl beim Graphen.

**Funktionen**

```python
def abstand(a, b):
    d = 0.0
    for i in range(len(a)):
        d += (a[i] - b[i]) * (a[i] - b[i])
    return math.sqrt(d)
```

- Ohne `return` liefert eine Funktion `None`.
- Mehrere Rückgabewerte als Tupel: `return (i, j)` und beim Aufruf `z, s = freiesFeld(S)`.
- **Globale Variablen** darf man in Funktionen lesen (wie `n` beim n-Damen-Problem). Eine **Zuweisung** an einen Namen in der Funktion erzeugt dagegen eine lokale Variable (außer mit `global n`).
- Funktionen dürfen verschachtelt sein (`swap` in `allePermutationen`).

**Parameterübergabe und Referenzen (Vorlesung 06, sehr klausurrelevant)**

In Python ist jede Variable ein **Name, der auf ein Objekt zeigt**. Bei der Übergabe an eine Funktion wird die Referenz kopiert („call by object reference“). Daraus folgen genau zwei Fälle:

1. **Das Objekt verändern** (`L.append(…)`, `L[i] = …`, `L.pop()`): Das sieht der Aufrufer, weil beide Namen auf dasselbe Objekt zeigen.
2. **Den Namen neu zuweisen** (`L = [0]`, `x = x + 1`): Das betrifft nur den lokalen Namen. Der Aufrufer merkt nichts.

`int`, `float`, `str` und Tupel sind **unveränderlich**. Eine Funktion kann sie beim Aufrufer also nie ändern.

```python
a = [1, 2, 3]
b = a          # b zeigt auf DIESELBE Liste
c = a[:]       # c ist eine Kopie
b.append(4)
c[0] = 9
print(a, b, c) # [1, 2, 3, 4] [1, 2, 3, 4] [9, 2, 3]
```

Beispiel aus der Vorlesung: `shift(a)` baut eine **neue** Liste und gibt sie zurück, `a` bleibt unverändert. `shift_in_place(a)` verschiebt die Elemente **in** `a`, ohne `return`.

**Flache Kopie (Take-Home 6):** `copy(A)` für eine 2D-Liste kopiert nur die äußere Liste. Die Zeilen sind weiterhin dieselben Objekte, also ändert `A[1][1] = 42` auch die Kopie. Für eine echte Kopie muss jede Zeile kopiert werden: `[zeile[:] for zeile in A]`.

## grundalgos | 4. Erste Algorithmen: Zinsen, Euklid, Primtest | wichtig

**Euklidischer Algorithmus (V02)**

```python
while b > 0:
    r = a % b
    a = b
    b = r
print(a)        # ggT
```

**Satz:** Ist a = q·b + r mit 0 ≤ r < b, dann gilt ggT(a, b) = ggT(b, r).
**Beweis:** Man zeigt, dass a, b und b, r dieselben gemeinsamen Teiler haben.
- Teilt x die Zahlen b und r, so ist b = βx, r = ρx und a = qb + r = (qβ + ρ)x.
- Umgekehrt: Teilt x die Zahlen a und b, so ist r = a − qb = (α − qβ)x.

Beispiel: ggT(504, 154): (504,154) → (154,42) → (42,28) → (28,14) → (14,0), also 14.

**Primtest bis √n (V03)**

Es genügt, Teiler x mit **x·x ≤ n** zu testen.
**Beweis:** Sei n = x·y mit x, y > 1. Wären beide > √n, dann wäre x·y > √n·√n = n, ein Widerspruch.
Im Code schreibt man `x * x <= n` statt `x <= math.sqrt(n)`, ohne float.

**Zinseszins (V01/V02):** K = K + K·p in einer Schleife über die Jahre. Startkapital K₀ und n Jahre ergeben K₀·(1+p)ⁿ. In Take-Home 2 war die Umkehrung gefragt: n bzw. p aus K₀ und K ausrechnen, mit `math.log`.

**Datentypen (V02):** `float`, `int`, `str`, `bool`; `type(x)` zeigt den Typ. Ein float hat 1 Bit Vorzeichen, 52 Bit Mantisse und 11 Bit Exponent.

## sortieren | 5. Laufzeit verstehen; Bubblesort, Maximumsuche | neu

**Was „Laufzeit“ in dieser Vorlesung heißt.** Man misst nicht Sekunden, sondern **zählt die wichtigste Grundoperation** (meist Vergleiche) in Abhängigkeit von der Eingabegröße n. Diese Zahl heißt T(n). Konstante Faktoren interessieren nicht, nur wie T(n) **wächst**:

| Wachstum | typischer Algorithmus | n = 1000 | n verdoppeln → |
|---|---|---|---|
| log₂ n | binäre Suche | ≈ 10 | +1 Schritt |
| n | einmal durch die Liste (Maximum, BFS) | 1000 | doppelt so lang |
| n · log₂ n | Mergesort | ≈ 10.000 | etwas mehr als doppelt |
| n² | Bubblesort, zwei verschachtelte Schleifen | 1.000.000 | **4-mal** so lang |
| 2ⁿ | Hanoi, naives Fibonacci, alle Teilmengen | astronomisch | quadriert sich |

**So zählt man Schleifen:**

- Eine Schleife über n Elemente: n.
- Zwei verschachtelte Schleifen, beide über n: n · n = n².
- Innere Schleife hängt von der äußeren ab (`for j in range(n - i)`): Summe (n−1) + (n−2) + … + 1. Mit dem **Gauß-Trick** ist das n(n−1)/2. Die Summe vorwärts und rückwärts untereinanderschreiben: Jede Spalte ergibt n, es gibt n−1 Spalten, also 2·T = n(n−1).
- Eine Schleife, die n jedes Mal halbiert: log₂ n, weil n/2ᵏ ≤ 1 ⇔ k ≥ log₂ n.

**Experiment statt Formel (so prüft Schömer es in der Vorlesung):** Wenn T(n) ≈ c·n², dann ist T(2n) ≈ c·4n² = 4·T(n). Verdoppelt man n und die Zeit vervierfacht sich, ist der Algorithmus quadratisch.


**Bubblesort, genau in Schömers Form**

```python
for i in range(1, n):            # Phase i = 1 … n-1
    for j in range(0, n - i):    # n-i Vergleiche in Phase i
        if a[j] > a[j + 1]:
            hilf = a[j]
            a[j] = a[j + 1]
            a[j + 1] = hilf
```

**Invariante (Korrektheit):** Nach der i-ten Phase steht das i-t größte Element an Position n − i. Die i größten Elemente sind also schon an ihrem endgültigen Platz.

**Laufzeit:** T(n) = (n−1) + (n−2) + … + 1 = **n(n−1)/2** ≈ c·n². Folge: **Doppelte Eingabe, vierfache Zeit** (T(2n) ≈ 4·T(n)). Die Messung in der Vorlesung: 1000 → 0,12 s, 2000 → 0,47 s, 4000 → 1,9 s.

**Sortieren durch Maximumsuche:** Für n = len(L), …, 2 sucht man den Index imax des größten Elements in L[0..n−1] und tauscht es mit L[n−1]. Das sind ebenfalls n(n−1)/2 Vergleiche, aber nur n−1 Tausche.

**Selbsttest „ist sortiert?“** (kommt oft als Teilaufgabe):

```python
def istSortiert(L):
    for i in range(len(L) - 1):
        if L[i] > L[i + 1]:
            return False
    return True
```

## suche | 6. Binäre Suche | wichtig

### Worum geht es?

Du suchst ein Wort in einem Wörterbuch mit 2 Millionen Einträgen. Von vorne nach hinten durchzugehen (**lineare Suche**) dauert im schlimmsten Fall 2 Millionen Vergleiche. Im echten Wörterbuch schlägst du aber die Mitte auf und schaust, ob dein Wort davor oder danach kommt. Dann machst du mit der passenden Hälfte weiter. Genau das ist die **binäre Suche**. Nach etwa 21 Schritten bist du fertig.

**Wichtigste Voraussetzung:** Die Liste muss **sortiert** sein. Sonst kann man aus „das Element in der Mitte ist kleiner“ nichts schließen.

### Die Idee in Bildern

Man merkt sich einen Suchbereich mit zwei Grenzen: `links` und `rechts` (Indizes). Am Anfang ist das die ganze Liste. In jedem Schritt:

1. Mitte berechnen: `mitte = (links + rechts) // 2`.
2. Suchwert mit `L[mitte]` vergleichen:
    - kleiner → er kann nur **links** von der Mitte liegen → `rechts = mitte - 1`
    - größer → nur **rechts** davon → `links = mitte + 1`
    - gleich → **gefunden**, fertig.
3. Wird der Bereich leer (`links > rechts`), ist der Wert nicht in der Liste.

### Durchgerechnet

L = `[2, 5, 8, 12, 16, 23, 38, 56, 72, 91]` (Indizes 0 bis 9). Gesucht: **23**.

| Schritt | links | rechts | mitte | L[mitte] | Vergleich | Folge |
|---|---|---|---|---|---|---|
| 1 | 0 | 9 | 4 | 16 | 23 > 16 | links = 5 |
| 2 | 5 | 9 | 7 | 56 | 23 < 56 | rechts = 6 |
| 3 | 5 | 6 | 5 | 23 | gleich | **gefunden an Index 5** |

Gesucht: **24** (nicht vorhanden). Die ersten drei Schritte sind gleich, bis auf das Ende von Schritt 3:

| Schritt | links | rechts | mitte | L[mitte] | Folge |
|---|---|---|---|---|---|
| 3 | 5 | 6 | 5 | 23 | 24 > 23 → links = 6 |
| 4 | 6 | 6 | 6 | 38 | 24 < 38 → rechts = 5 |
| – | 6 | 5 | | | links > rechts → **nicht gefunden** |

### Der Code (so wie in der Vorlesung)

```python
links = 0
rechts = len(L) - 1
while links <= rechts:
    mitte = (links + rechts) // 2
    if suchwert < L[mitte]:
        rechts = mitte - 1
    elif suchwert > L[mitte]:
        links = mitte + 1
    else:
        gefunden = True
        break
else:                  # Schleife ohne break beendet → Bereich leer
    gefunden = False
```

Zeile für Zeile:
- `//` statt `/`, weil ein Index eine ganze Zahl sein muss.
- `<=` in der Bedingung, denn auch ein Bereich aus **einem** Element (links = rechts) muss noch geprüft werden.
- `mitte - 1` bzw. `mitte + 1`: Die Mitte ist schon geprüft und muss raus. Sonst kann die Schleife hängen bleiben.
- `else` der while-Schleife: läuft nur, wenn kein `break` kam, also nichts gefunden.

### Warum so schnell? (Laufzeit)

Jeder Schritt halbiert den Bereich: n → n/2 → n/4 → … Nach k Schritten sind noch n/2ᵏ Elemente übrig. Schluss ist spätestens, wenn n/2ᵏ ≤ 1, also bei **k = ⌈log₂ n⌉**.

| n | lineare Suche (schlimmster Fall) | binäre Suche |
|---|---|---|
| 10 | 10 | 4 |
| 1.000 | 1.000 | 10 |
| 1.000.000 | 1.000.000 | 20 |
| 2.000.000 | 2.000.000 | 21 |

Merke: 2¹⁰ = 1024 ≈ 1000, also ist log₂ 1000 ≈ 10 und log₂ 10⁶ ≈ 20.

### Was du für den Test können musst

- ☐ Den Code aus dem Kopf schreiben, mit `<=`, `//` und `±1`.
- ☐ Eine Wertetabelle wie oben ausfüllen (links, rechts, mitte).
- ☐ Sagen, wie viele Schritte höchstens nötig sind (⌈log₂ n⌉).
- ☐ Erklären, warum die Liste sortiert sein muss.

## matrizen | 7. Zweidimensionale Felder und Matrizen | neu

### Worum geht es?

Eine **Matrix** ist einfach eine **Tabelle aus Zahlen** mit Zeilen und Spalten. Eine Matrix mit n Zeilen und m Spalten heißt **n×m-Matrix**. Beispiele aus der Vorlesung:

- eine **Entfernungstabelle**: Zeile = Startstadt, Spalte = Zielstadt, Eintrag = Kilometer,
- ein **Sudoku**: 9×9 Felder,
- später die **Adjazenzmatrix** eines Graphen (Abschnitt 8).

### Wie speichert man eine Tabelle in Python?

Als **Liste von Zeilen**, wobei jede Zeile selbst eine Liste ist (eine „Liste von Listen“):

```python
A = [[1, 2, 3],      # Zeile 0
     [4, 5, 6]]      # Zeile 1
```

- `A[0]` ist die ganze Zeile 0, also `[1, 2, 3]`.
- `A[1][2]` ist **Zeile 1, Spalte 2**, also 6. Immer erst Zeile, dann Spalte.
- Anzahl der Zeilen: `len(A)` = 2. Anzahl der Spalten: `len(A[0])` = 3.

**Alle Einträge durchgehen**, Zeile für Zeile, mit zwei verschachtelten Schleifen:

```python
for i in range(len(A)):          # i = Zeilennummer
    for j in range(len(A[0])):   # j = Spaltennummer
        print(A[i][j], end=' ')
    print()                      # Zeilenumbruch nach jeder Zeile
```

**Eine leere n×m-Tabelle anlegen** (gefüllt mit 0):

```python
M = [[0 for j in range(m)] for i in range(n)]
```

Lies das von außen nach innen: „Baue n Zeilen. Jede Zeile besteht aus m Nullen.“ **Nicht** `[[0] * m] * n` schreiben: Damit hast du n-mal **dieselbe** Zeile, und eine Änderung erscheint in allen Zeilen.

### Beispiel 1: Entfernungstabelle (Vorlesung 04)

```python
stadt = ['MZ', 'KO', 'TR', 'SP', 'WO', 'KL', 'LU']
dist = [[  0,  61, 119,  77,  41,  71,  61],
        [ 61,   0,  95, 129,  97, 101, 116],
        ...]
A = input('Von ?')               # z. B. 'MZ'
B = input('Nach ?')              # z. B. 'KL'
print(dist[stadt.index(A)][stadt.index(B)])   # 71
```

`stadt.index('MZ')` liefert die Position 0, `stadt.index('KL')` die Position 5. `dist[0][5]` ist dann die Entfernung Mainz → Kaiserslautern. Die Tabelle ist **symmetrisch**, `dist[i][j] == dist[j][i]`, denn der Weg hin ist so lang wie zurück.

### Beispiel 2: Matrixmultiplikation (Vorlesung 05)

**Die Regel:** Für C = A · B ist der Eintrag `C[i][j]` gleich **Zeile i von A „mal“ Spalte j von B**. Dazu multipliziert man die Einträge paarweise und addiert alles:

```text
C[i][j] = A[i][0]·B[0][j] + A[i][1]·B[1][j] + … + A[i][d-1]·B[d-1][j]
```

Damit das geht, muss eine Zeile von A genauso lang sein wie eine Spalte von B. Ist A eine **n×d**-Matrix, muss B also eine **d×m**-Matrix sein. Das Ergebnis C ist dann **n×m**.

**Durchgerechnet** (Beispiel aus der Vorlesung):

```text
A = | 1 2 |      B = | -1 1 |
    | 3 4 |          |  1 1 |
    | 5 6 |
   (3×2)            (2×2)        → C ist 3×2
```

| Eintrag | Zeile von A · Spalte von B | Wert |
|---|---|---|
| C[0][0] | (1, 2) · (−1, 1) = 1·(−1) + 2·1 | 1 |
| C[0][1] | (1, 2) · (1, 1) = 1·1 + 2·1 | 3 |
| C[1][0] | (3, 4) · (−1, 1) = −3 + 4 | 1 |
| C[1][1] | (3, 4) · (1, 1) = 3 + 4 | 7 |
| C[2][0] | (5, 6) · (−1, 1) = −5 + 6 | 1 |
| C[2][1] | (5, 6) · (1, 1) = 5 + 6 | 11 |

Ergebnis: `C = [[1, 3], [1, 7], [1, 11]]`.

**Der Code**, und warum er drei Schleifen hat:

```python
n = len(A)        # Zeilen von A
d = len(A[0])     # Spalten von A = Zeilen von B
m = len(B[0])     # Spalten von B
C = [[0 for j in range(m)] for i in range(n)]
for i in range(n):              # für jede Zeile von C
    for j in range(m):          # für jede Spalte von C
        for k in range(d):      # Summe über die d Produkte
            C[i][j] += A[i][k] * B[k][j]
```

Die beiden äußeren Schleifen laufen über alle Einträge von C. Die innerste berechnet die Summe für einen Eintrag. **Laufzeit:** n · m · d Multiplikationen, bei quadratischen n×n-Matrizen also n³.

### Beispiel 3: Zeilen und Spalten prüfen (In-Class 5, Sudoku)

Typische Klausuraufgabe: „Prüfe, ob in jeder Zeile alle Ziffern 1–9 vorkommen.“ Der Trick ist eine **Merkliste** `gesehen`, in der man abhakt, welche Ziffern schon vorkamen:

```python
ok = True
for i in range(9):                         # jede Zeile
    gesehen = [False for d in range(10)]   # Index 1..9 benutzt
    for j in range(9):                     # jedes Feld der Zeile
        z = A[i][j]
        if gesehen[z]:
            ok = False                     # Ziffer doppelt
        gesehen[z] = True
print(ok)
```

**Für die Spalten** vertauschst du nur die Rolle der Schleifen: außen die Spalte `j`, innen die Zeile `i`, und weiterhin `A[i][j]`.

### Was du für den Test können musst

- ☐ `A[i][j]` richtig lesen (Zeile, Spalte) und `len(A)`, `len(A[0])` benutzen.
- ☐ Eine n×m-Tabelle korrekt anlegen.
- ☐ Zwei verschachtelte Schleifen über alle Einträge schreiben, zeilenweise **und** spaltenweise.
- ☐ Eine Matrixmultiplikation von Hand ausrechnen und den Code mit drei Schleifen schreiben.

## graphen | 8. Graphen: was sie sind und wie man sie speichert | neu

### Worum geht es?

Ein **Graph** beschreibt **Dinge und Verbindungen zwischen ihnen**. Beispiele:

| Dinge (Knoten) | Verbindungen (Kanten) |
|---|---|
| U-Bahn-Stationen | direkte Fahrt zwischen zwei Stationen (London Tube, V06) |
| Städte | Straßen |
| Personen | „ist befreundet mit“ |
| Webseiten | Links |
| Länder auf einer Karte | „haben eine gemeinsame Grenze“ (Färbung, V08) |

Die Dinge heißen **Knoten**, die Verbindungen **Kanten**. Man schreibt G = (V, E): V ist die Menge der Knoten, E die Menge der Kanten.

### Begriffe, die du brauchst

- **gerichtet / ungerichtet:** In einem **gerichteten** Graphen ist eine Kante eine Einbahnstraße u → v. Links auf Webseiten sind so. In einem **ungerichteten** Graphen geht jede Kante in beide Richtungen, wie bei U-Bahn-Strecken.
- **Nachbarn** von u: alle Knoten, zu denen eine Kante von u führt.
- **Grad:** Zahl der Kanten an einem Knoten. Gerichtet unterscheidet man den **Ausgangsgrad** (Kanten, die von u weggehen) und den **Eingangsgrad** (Kanten, die bei u ankommen).
- **Weg:** eine Folge von Knoten, bei der jeweils eine Kante zum nächsten führt. Die **Länge** des Weges ist die Zahl der Kanten.
- **Abstand** von s nach v: die Länge eines **kürzesten** Weges, also die kleinste Zahl von „Umsteigen“.

### Unser Beispielgraph

Sechs Knoten 0 bis 5, ungerichtet. Die Kanten sind 0–1, 0–2, 1–3, 2–3, 2–4, 3–5, 4–5:

```text
    0 ─── 1
    │     │
    2 ─── 3
    │     │
    4 ─── 5
```

Weg von 0 nach 5 zum Beispiel: 0 → 1 → 3 → 5 (Länge 3). Ein anderer: 0 → 2 → 4 → 5 (auch Länge 3). Der Abstand von 0 zu 5 ist 3.

### Wie speichert man einen Graphen in Python?

Die Knoten sind durchnummeriert (0 bis n−1). Für die Kanten gibt es zwei übliche Arten.

**1. Adjazenzliste** (die nimmt Schömer meistens): Für jeden Knoten u eine Liste seiner Nachbarn. `G[u]` = Liste der Nachbarn von u.

```python
G = [[1, 2],       # Nachbarn von 0
     [0, 3],       # Nachbarn von 1
     [0, 3, 4],    # Nachbarn von 2
     [1, 2, 5],    # Nachbarn von 3
     [2, 5],       # Nachbarn von 4
     [3, 4]]       # Nachbarn von 5
```

Weil der Graph ungerichtet ist, steht jede Kante **zweimal** drin: 0–1 als „1 in G[0]“ **und** als „0 in G[1]“.

**2. Adjazenzmatrix:** eine n×n-Tabelle (Abschnitt 7) mit `A[u][v] = 1`, wenn es eine Kante u → v gibt, sonst 0.

```text
      0 1 2 3 4 5
  0 | 0 1 1 0 0 0
  1 | 1 0 0 1 0 0
  2 | 1 0 0 1 1 0
  3 | 0 1 1 0 0 1
  4 | 0 0 1 0 0 1
  5 | 0 0 0 1 1 0
```

**Vergleich:**

| | Adjazenzliste | Adjazenzmatrix |
|---|---|---|
| Speicher | n + Zahl der Kanten | n² (auch für fehlende Kanten) |
| Nachbarn von u durchgehen | `for v in G[u]:` (nur die echten) | `for v in range(n): if A[u][v] == 1:` |
| „Gibt es Kante u → v?“ | `v in G[u]` (Liste durchsuchen) | `A[u][v] == 1` (sofort) |

### Typische Operationen in Python

**Grad bestimmen:**

```python
ausgangsgrad = len(G[u])            # Länge der Nachbarliste

eingangsgrad = 0                    # wie oft kommt v in den Listen vor?
for u in range(len(G)):
    for w in G[u]:
        if w == v:
            eingangsgrad += 1
```

**Liste → Matrix umwandeln** (In-Class 6):

```python
def AdjListsToMatrix(G):
    n = len(G)
    A = [[0 for v in range(n)] for u in range(n)]
    for u in range(n):
        for v in G[u]:          # jede Kante u -> v
            A[u][v] = 1
    return A
```

**Graph aus einer Datei lesen** (Vorlesung 05): In der ersten Zeile stehen die Knotenzahl n und die Kantenzahl, danach pro Zeile eine Kante `u v`.

```python
datei = open('graph.txt', 'r')
nve = datei.readline().split()      # erste Zeile, z. B. "6 7"
n = int(nve[0])
G = [[] for i in range(n)]          # n leere Nachbarlisten
for zeile in datei:                 # restliche Zeilen: Kanten
    kante = zeile.split()
    u = int(kante[0]); v = int(kante[1])
    G[u].append(v)                  # gerichtet: nur u -> v
    # ungerichtet zusätzlich: G[v].append(u)
datei.close()
```

### Was du für den Test können musst

- ☐ Aus einer Zeichnung die Adjazenzliste und die Adjazenzmatrix aufschreiben, und umgekehrt.
- ☐ Gerichtet und ungerichtet unterscheiden (ungerichtet: Kante zweimal eintragen).
- ☐ Aus- und Eingangsgrad im Code bestimmen, und den Knoten mit maximalem Grad finden.
- ☐ Die Funktion Liste → Matrix schreiben.

## bfs | 9. Breitensuche: kürzeste Wege in Graphen | neu

### Worum geht es?

Du stehst an Station s im U-Bahn-Netz und willst wissen, wie du **mit möglichst wenigen Stationen** zu jeder anderen Station kommst. Die **Breitensuche** (engl. Breadth-First Search, BFS) löst genau das. Sie findet von einem Startknoten aus die kürzesten Wege zu allen erreichbaren Knoten. „Kürzest“ heißt hier: mit den wenigsten Kanten.

### Die Idee: eine Welle

Stell dir vor, du wirfst einen Stein ins Wasser bei s:
1. Zuerst erreicht die Welle alle **Nachbarn** von s (Abstand 1).
2. Dann deren Nachbarn, die noch nicht erreicht waren (Abstand 2).
3. Dann deren Nachbarn (Abstand 3) und so weiter.

Damit die Knoten wirklich in dieser Reihenfolge bearbeitet werden, benutzt man eine **Warteschlange** Q (wie an der Supermarktkasse): Neue Knoten stellen sich **hinten** an (`Q.append(v)`). Bearbeitet wird immer der **vorderste** (`Q.pop(0)`). Wer zuerst kommt, wird zuerst bearbeitet („first in, first out“).

Dazu kommen zwei Hilfslisten:
- `besucht[v]`: Wurde v schon entdeckt? So kommt kein Knoten zweimal in die Schlange.
- `pred[v]` („predecessor“, Vorgänger): Von welchem Knoten aus wurde v entdeckt? Damit rekonstruiert man am Ende den Weg.

### Der Code (Vorlesung 05/06), Zeile für Zeile

```python
besucht = [False for i in range(n)]
pred = [0 for i in range(n)]

Q = [start]                   # Warteschlange enthält zuerst nur den Start
besucht[start] = True         # Start gilt als besucht

while len(Q) > 0:             # solange noch jemand in der Schlange steht
    u = Q.pop(0)              # den vordersten herausnehmen
    for v in G[u]:            # alle Nachbarn von u anschauen
        if not besucht[v]:    # neu entdeckt?
            Q.append(v)       #   hinten anstellen
            besucht[v] = True #   sofort als besucht markieren
            pred[v] = u       #   merken: v wurde von u aus entdeckt
```

### Durchgerechnet am Beispielgraphen

Graph aus Abschnitt 8: `G = [[1,2], [0,3], [0,3,4], [1,2,5], [2,5], [3,4]]`, Start = 0.

| Schritt | u = Q.pop(0) | Nachbarn G[u] | neu entdeckt (pred = u) | Q danach |
|---|---|---|---|---|
| Start | – | – | 0 (besucht) | [0] |
| 1 | 0 | 1, 2 | 1, 2 | [1, 2] |
| 2 | 1 | 0, 3 | 3 (0 schon besucht) | [2, 3] |
| 3 | 2 | 0, 3, 4 | 4 (0 und 3 schon besucht) | [3, 4] |
| 4 | 3 | 1, 2, 5 | 5 | [4, 5] |
| 5 | 4 | 2, 5 | – (beide schon besucht) | [5] |
| 6 | 5 | 3, 4 | – | [] → Ende |

Am Ende: `pred = [0, 0, 0, 1, 2, 3]`, also pred[1] = 0, pred[2] = 0, pred[3] = 1, pred[4] = 2, pred[5] = 3.

Die Knoten wurden in der Reihenfolge 0, 1, 2, 3, 4, 5 bearbeitet, das heißt erst Abstand 0, dann 1 (1, 2), dann 2 (3, 4), dann 3 (5). Genau die Welle.

### Den kürzesten Weg ablesen

Man läuft vom **Ziel rückwärts** über die Vorgänger bis zum Start:

5 → pred[5] = 3 → pred[3] = 1 → pred[1] = 0 = Start.

Rückwärts gelesen ist der kürzeste Weg also **0 → 1 → 3 → 5**. Im Code:

```python
u = ziel
print(u, end='')
while u != start:
    u = pred[u]
    print(' <- ', u, end='')
# Ausgabe: 5 <- 3 <- 1 <- 0
```

### Erweiterung: Abstände mitzählen

Die Vorlesung speichert nur `pred`. Eine Klausuraufgabe kann aber nach dem **Abstand** fragen. Dann gibt man jedem neu entdeckten Knoten den Abstand seines Entdeckers + 1:

```python
abstand = [-1 for i in range(n)]     # -1 = noch nicht erreicht
abstand[start] = 0
...
        if not besucht[v]:
            ...
            abstand[v] = abstand[u] + 1
```

Im Beispiel: abstand = [0, 1, 1, 2, 2, 3]. Bleibt am Ende ein Knoten bei −1, ist er vom Start aus **nicht erreichbar**.

### Warum funktioniert das?

- Jeder Knoten wird **genau einmal** in Q gestellt, weil er sofort als besucht markiert wird.
- Die Schlange enthält immer erst alle Knoten mit Abstand k, dahinter welche mit Abstand k+1. Ein Knoten wird also zum ersten Mal über einen kürzesten Weg entdeckt.
- **Laufzeit:** Jeder Knoten wird einmal entnommen, und jede Kante wird einmal angeschaut. Das ergibt proportional zu Knoten + Kanten.

### Typische Fehler

1. **Start nicht als besucht markieren:** Der Start landet später nochmal in Q.
2. **Erst beim Entnehmen markieren statt beim Einfügen:** Knoten kommen doppelt in Q.
3. **`Q.pop()` statt `Q.pop(0)`:** Das nimmt das **letzte** Element (Stapel statt Schlange). Dann ist es keine Breitensuche mehr, und die Wege sind nicht unbedingt kürzest.
4. **Den Weg vorwärts ablesen wollen:** pred zeigt rückwärts, also vom Ziel aus starten.

### Was du für den Test können musst

- ☐ Die Idee in zwei Sätzen erklären (Welle, Warteschlange).
- ☐ Den Code aus dem Kopf schreiben: `besucht`, `pred`, `Q`, `pop(0)`, `append`.
- ☐ Eine Tabelle wie oben ausfüllen (Q nach jedem Schritt, pred).
- ☐ Den kürzesten Weg aus pred rückwärts ablesen.
- ☐ Die Abstände mitzählen können.

## rekursion | 10. Rekursion | neu

### Worum geht es?

Eine Funktion ist **rekursiv**, wenn sie **sich selbst aufruft**, mit einem kleineren Problem. Das klingt nach Endlosschleife, funktioniert aber, solange das Problem jedes Mal kleiner wird und es einen kleinsten Fall gibt, den man direkt lösen kann.

**Alltagsbeispiel:** „Wie viele Leute stehen vor mir in der Schlange?“ Du fragst die Person vor dir. Die fragt die Person vor sich, und so weiter. Die erste Person sagt „0“. Jede Antwort wird nach hinten +1 weitergegeben.

### Die zwei Bausteine jeder rekursiven Funktion

1. **Rekursionsanker (Basisfall):** Der kleinste Fall, den man ohne Selbstaufruf beantwortet. Zum Beispiel 0! = 1.
2. **Rekursionsschritt:** Man führt das Problem auf ein **kleineres** zurück und ruft sich damit selbst auf. Zum Beispiel n! = n · (n−1)!.

```python
def f(n):                  # Fakultät n! = 1·2·…·n
    if n == 0:             # Anker
        return 1
    return n * f(n - 1)    # Schritt: kleineres Problem n-1
```

### Was der Computer dabei tut

Jeder Aufruf „wartet“, bis der innere fertig ist. Die wartenden Aufrufe stapeln sich (**Aufrufstapel**):

```text
f(3) = 3 * f(2)                    ← wartet auf f(2)
           f(2) = 2 * f(1)         ← wartet auf f(1)
                      f(1) = 1 * f(0)   ← wartet auf f(0)
                                 f(0) = 1      ← Anker, gibt 1 zurück
                      f(1) = 1 * 1 = 1
           f(2) = 2 * 1 = 2
f(3) = 3 * 2 = 6
```

Erst geht es „hinunter“ bis zum Anker, dann werden die Ergebnisse „hinauf“ zusammengesetzt. Jeder Aufruf hat sein **eigenes** n.

### Rezept: Wie schreibe ich selbst eine rekursive Funktion?

1. **Was ist der kleinste Fall?** (leere Liste, n = 0, n < 10, …) Was ist dort die Antwort?
2. **Angenommen, die Funktion funktioniert schon für das kleinere Problem.** Wie baue ich daraus die Antwort für das große? Das ist dasselbe Denken wie bei einer Induktion.
3. Prüfen: Wird das Problem **wirklich kleiner** und erreicht es den Anker?

**Beispiel Quersumme:** Kleinster Fall: eine einstellige Zahl ist ihre eigene Quersumme. Schritt: letzte Ziffer `n % 10` plus Quersumme vom Rest `n // 10`.

```python
def qs(n):
    if n < 10:
        return n
    return n % 10 + qs(n // 10)
# qs(4711) = 1 + qs(471) = 1 + 1 + qs(47) = 1 + 1 + 7 + qs(4) = 13
```

**Beispiel Summe einer Liste:**

```python
def summe(L):
    if len(L) == 0:
        return 0
    return L[0] + summe(L[1:])      # erstes Element + Summe vom Rest
```

### Fibonacci: wenn Rekursion teuer wird

Fibonacci-Zahlen: 0, 1, 1, 2, 3, 5, 8, 13, … Jede ist die Summe der beiden davor.

```python
def fib(n):
    if n == 0: return 0
    if n == 1: return 1
    return fib(n - 1) + fib(n - 2)    # ZWEI Selbstaufrufe
```

Der **Aufrufbaum** für fib(4):

```text
                fib(4)
             /          \
        fib(3)          fib(2)
        /    \          /    \
    fib(2)  fib(1)  fib(1)  fib(0)
    /    \
fib(1) fib(0)
```

fib(2) wird zweimal berechnet, bei größeren n wird es immer schlimmer: fib(5) braucht 15 Aufrufe, fib(30) über eine Million. Die Zahl der Aufrufe wächst **exponentiell**.

**Lösung 1, Memoisierung:** Ergebnisse speichern und nicht neu berechnen.

```python
G = [0, 1]                    # schon bekannte Werte fib(0), fib(1)
def f(n):
    if n < len(G):            # schon berechnet?
        return G[n]
    G.append(f(n - 1) + f(n - 2))
    return G[n]
```

**Lösung 2, iterativ:** `a, b = b, a + b` in einer Schleife (Vorlesung 06).

### Was du für den Test können musst

- ☐ Anker und Schritt in einer gegebenen Funktion erkennen.
- ☐ Einen Aufruf von Hand verfolgen (Aufrufstapel wie bei f(3)) und den Rückgabewert angeben.
- ☐ Den Aufrufbaum von fib zeichnen und erklären, warum er so groß wird.
- ☐ Einfache rekursive Funktionen selbst schreiben (Quersumme, Summe, Potenz, Fakultät).

## hanoi | 11. Türme von Hanoi und Mergesort | neu

### Türme von Hanoi: worum geht es?

Drei Stäbe (1, 2, 3). Auf Stab 1 liegen n Scheiben, unten die größte, oben die kleinste. **Ziel:** alle Scheiben auf Stab 2 bringen. **Regeln:** Es wird immer nur eine Scheibe bewegt, und nie liegt eine größere auf einer kleineren.

**Die rekursive Idee** (für n Scheiben von start nach ziel):

1. Die oberen n−1 Scheiben von start auf den **Hilfsstab** bringen, und zwar rekursiv.
2. Die größte Scheibe von start nach ziel legen.
3. Die n−1 Scheiben vom Hilfsstab auf ziel bringen, wieder rekursiv.

Man muss sich also nur überlegen, wie man die größte Scheibe bewegt. Den Rest erledigt die Rekursion.

```python
def hanoi(n, start, ziel, hilf):
    if n == 0:                       # nichts zu tun
        return
    hanoi(n - 1, start, hilf, ziel)  # 1. n-1 Scheiben auf den Hilfsstab
    print(start, ' -> ', ziel)       # 2. größte Scheibe bewegen
    hanoi(n - 1, hilf, ziel, start)  # 3. n-1 Scheiben auf das Ziel
```

**Durchgespielt** für `hanoi(3, 1, 2, 3)`, die Ausgabe:

| Zug | Bewegung | was passiert |
|---|---|---|
| 1 | 1 → 2 | kleinste Scheibe |
| 2 | 1 → 3 | mittlere auf den Hilfsstab |
| 3 | 2 → 3 | kleinste darauf. Jetzt liegen 2 Scheiben auf Stab 3. |
| 4 | 1 → 2 | **größte Scheibe ans Ziel** |
| 5 | 3 → 1 | kleinste zurück |
| 6 | 3 → 2 | mittlere ans Ziel |
| 7 | 1 → 2 | kleinste ans Ziel, fertig |

**Wie viele Züge?** Für n Scheiben: zweimal so viele wie für n−1, plus 1 für die größte Scheibe. Also T(n) = 2·T(n−1) + 1 mit T(0) = 0. Werte: T(1) = 1, T(2) = 3, T(3) = 7, T(4) = 15. Allgemein **T(n) = 2ⁿ − 1**. Bei 64 Scheiben sind das über 18 Trillionen Züge.

### Mergesort: worum geht es?

Bubblesort braucht etwa n²/2 Vergleiche, bei einer Million Zahlen also 500 Milliarden. **Mergesort** schafft das mit etwa n · log₂ n, also rund 20 Millionen. Die Idee heißt **Teile und herrsche** (Divide and Conquer):

1. **Teilen:** Liste in eine linke und eine rechte Hälfte teilen.
2. **Herrschen:** Beide Hälften getrennt sortieren, und zwar rekursiv mit Mergesort.
3. **Zusammenfügen:** Die zwei sortierten Hälften zu einer sortierten Liste **mischen** (merge).

Der Anker: Eine Liste mit einem Element ist schon sortiert.

### Der Kern: merge

Zwei **schon sortierte** Listen zusammenfügen ist einfach: Man vergleicht immer die beiden vordersten Elemente und nimmt das kleinere. Wie beim Zusammenlegen zweier sortierter Kartenstapel.

Beispiel: A = [2, 5, 8], B = [1, 3, 9, 10]

| i (in A) | j (in B) | Vergleich | kommt nach C | C |
|---|---|---|---|---|
| 0 | 0 | 2 vs 1 | 1 (aus B) | [1] |
| 0 | 1 | 2 vs 3 | 2 (aus A) | [1, 2] |
| 1 | 1 | 5 vs 3 | 3 (aus B) | [1, 2, 3] |
| 1 | 2 | 5 vs 9 | 5 (aus A) | [1, 2, 3, 5] |
| 2 | 2 | 8 vs 9 | 8 (aus A) | [1, 2, 3, 5, 8] |
| 3 | 2 | A ist leer | Rest von B: 9, 10 | [1, 2, 3, 5, 8, 9, 10] |

```python
def merge(A, B):
    C = []
    i = j = 0
    while i < len(A) and j < len(B):    # beide haben noch Elemente
        if A[i] < B[j]:
            C.append(A[i]); i += 1
        else:
            C.append(B[j]); j += 1
    while i < len(A):                   # Rest von A
        C.append(A[i]); i += 1
    while j < len(B):                   # Rest von B
        C.append(B[j]); j += 1
    return C

def sort(L):
    n = len(L)
    if n == 1:                          # Anker
        return L
    mitte = n // 2
    A = sort(L[0:mitte])                # linke Hälfte sortieren
    B = sort(L[mitte:n])                # rechte Hälfte sortieren
    return merge(A, B)                  # zusammenfügen
```

### Mergesort durchgespielt: [5, 2, 8, 1, 9, 3]

```text
             [5, 2, 8, 1, 9, 3]
            /                  \
      [5, 2, 8]              [1, 9, 3]
      /       \              /       \
   [5]      [2, 8]        [1]      [9, 3]
            /    \                 /    \
          [2]    [8]             [9]    [3]
            \    /                 \    /
            [2, 8]                 [3, 9]
      \       /                \       /
      [2, 5, 8]                [1, 3, 9]
            \                  /
             [1, 2, 3, 5, 8, 9]
```

### Warum n · log₂ n?

- Man kann n nur etwa **log₂ n**-mal halbieren, bis die Stücke Größe 1 haben. Das ist die Zahl der Ebenen im Bild oben.
- Auf jeder Ebene wird insgesamt jedes Element einmal gemischt, das sind etwa **n** Vergleiche pro Ebene.
- Zusammen: n · log₂ n. Formal: T(n) = 2·T(n/2) + n, T(1) = 0, also T(n) = n · log₂ n.

### Was du für den Test können musst

- ☐ Hanoi: die drei Schritte erklären, den Code schreiben, die Ausgabe für n = 2 oder 3 angeben, Zugzahl 2ⁿ − 1.
- ☐ merge von Hand (Tabelle wie oben) und als Code.
- ☐ Mergesort-Baum für eine kleine Liste zeichnen.
- ☐ Laufzeiten vergleichen: Bubblesort n², Mergesort n · log₂ n.

## backtracking | 12. Backtracking: n-Damen, Sudoku, Färbung | neu

### Worum geht es?

**Backtracking** ist systematisches **Ausprobieren mit Zurückgehen**. Wie in einem Labyrinth: An jeder Kreuzung nimmst du einen Gang. Landest du in einer Sackgasse, gehst du bis zur letzten Kreuzung **zurück** und probierst den nächsten Gang.

Man baut eine Lösung **Schritt für Schritt** auf, zum Beispiel Dame für Dame oder Ziffer für Ziffer:
- Passt der neue Schritt (ist er **zulässig**), macht man mit dem nächsten weiter.
- Passt er nicht, oder führt er später in eine Sackgasse, wird er **rückgängig gemacht**, und man probiert die nächste Möglichkeit.
- Gibt es für einen Schritt gar keine Möglichkeit, meldet man „Sackgasse“ an den vorherigen Schritt zurück. Der probiert dann seine nächste Option.

Der Vorteil gegenüber „alle Kombinationen ausprobieren“: Sobald eine Teillösung unzulässig ist, werden **alle** ihre Fortsetzungen übersprungen.

### Das allgemeine Schema (Vorlesung 08), auswendig lernen

```python
def vervollstaendige(K):          # K = bisherige Teillösung
    if ist_vollstaendig(K):
        return True               # fertig, Lösung gefunden
    for E in moegliche_Schritte:
        erweitere(K, E)           # Schritt ausprobieren
        if zulaessig(K):
            if vervollstaendige(K):   # rekursiv weitermachen
                return True           # Erfolg nach oben melden
        mache_rueckgaengig(K, E)  # Schritt zurücknehmen
    return False                  # nichts hat geklappt: Sackgasse
```

Jede Backtracking-Aufgabe in der Vorlesung ist genau dieses Schema. Man muss nur festlegen: Was ist K? Was sind die möglichen Schritte? Was heißt zulässig?

### Das n-Damen-Problem

**Aufgabe:** n Damen so auf ein n×n-Schachbrett stellen, dass keine eine andere schlagen kann. Damen schlagen in derselben Zeile, derselben Spalte und auf den Diagonalen.

**Geschickte Darstellung:** In jeder Spalte steht genau eine Dame. Man speichert nur, in **welcher Zeile** sie steht: `S[i]` = Zeile der Dame in Spalte i. Zum Beispiel heißt `S = [1, 3, 0, 2]`: Spalte 0 → Zeile 1, Spalte 1 → Zeile 3 usw. Damit sind Spaltenkonflikte automatisch ausgeschlossen.

**Zulässig?** Man prüft nur die **zuletzt gesetzte** Dame (Spalte k) gegen alle vorherigen (Spalte i < k):
- **gleiche Zeile:** `S[i] == S[k]`
- **gleiche Diagonale:** Der Zeilenabstand ist so groß wie der Spaltenabstand, also `abs(S[k] - S[i]) == k - i`.

```python
def zulaessig(S):
    k = len(S) - 1                         # Spalte der neuen Dame
    for i in range(k):
        if S[i] == S[k]:                   # gleiche Zeile
            return False
        if abs(S[k] - S[i]) == k - i:      # gleiche Diagonale
            return False
    return True

def vervollstaendige(S):
    if len(S) == n:                        # n Damen gesetzt
        return True
    for zeile in range(n):                 # nächste Dame in jede Zeile probieren
        S.append(zeile)                    # erweitern
        if zulaessig(S):
            if vervollstaendige(S):
                return True
        S.pop()                            # rückgängig
    return False

n = 4
S = []
print(vervollstaendige(S), S)             # True [1, 3, 0, 2]
```

**Durchgespielt für n = 4** (✗ = unzulässig, wird sofort wieder entfernt):

| Schritt | Stellung S | Ergebnis |
|---|---|---|
| 1 | [0] | ok |
| 2 | [0,0], [0,1] | ✗ gleiche Zeile, ✗ Diagonale |
| 3 | [0,2] | ok |
| 4 | [0,2,0] … [0,2,3] | alle ✗ → **Sackgasse**: 2 entfernen |
| 5 | [0,3] | ok |
| 6 | [0,3,1] | ok |
| 7 | [0,3,1,0] … [0,3,1,3] | alle ✗ → Sackgasse |
| 8 | [0,3,2], [0,3,3] | ✗ → zurück bis ganz nach oben, 0 entfernen |
| 9 | [1], [1,3], [1,3,0] | ok, ok, ok |
| 10 | [1,3,0,2] | ok, len(S) = 4 → **Lösung** |

Geprüft werden nur 26 Stellungen statt aller 4⁴ = 256.

### Sudoku

- **K** ist das 9×9-Feld, 0 heißt leer.
- **Schritt:** Das erste leere Feld (z, s) suchen und die Ziffern 1 bis 9 probieren.
- **Zulässig:** Die Ziffer steht nicht schon in Zeile z, nicht in Spalte s und nicht im 3×3-Block. Der Block beginnt bei `(3*(z//3), 3*(s//3))`.
- **Rückgängig:** `S[z][s] = 0`.
- **Fertig:** kein leeres Feld mehr.

```python
def vervollstaendige(S):
    z, s = freiesFeld(S)            # (-1, -1), wenn keins mehr frei
    if z == -1:
        return True
    for ziffer in range(1, 10):
        S[z][s] = ziffer
        if zulaessig(S, z, s):
            if vervollstaendige(S):
                return True
        S[z][s] = 0
    return False
```

### Graphfärbung (Vier-Farben-Problem)

Länder auf einer Karte so färben, dass Nachbarländer verschiedene Farben haben. Die Länder sind die Knoten eines Graphen (Abschnitt 8), die gemeinsamen Grenzen sind Kanten. Man färbt Knoten 0, 1, 2, … der Reihe nach mit einer der Farben 1–4. Eine Farbe ist zulässig, wenn kein Nachbar sie schon hat.

### Was du für den Test können musst

- ☐ Das allgemeine Schema aus dem Kopf schreiben.
- ☐ n-Damen: Darstellung `S[i]`, beide Bedingungen in `zulaessig`, den Code.
- ☐ Einen Backtracking-Ablauf ein paar Schritte weit von Hand verfolgen (Tabelle wie oben).
- ☐ Für ein neues Problem sagen: Was ist K, was sind die Schritte, was heißt zulässig?

## typen | 13. Aufgabentypen aus den In-Class-Blättern | wichtig

Die In-Class-Blätter sind laut Moodle „klausurähnlich“. Diese Aufgabentypen kamen bisher vor:

| Blatt | Aufgabe | Typ |
|---|---|---|
| 1 | Intervallschnitt [a₁,b₁] ∩ [a₂,b₂] = ∅? | kleines Programm mit if |
| 2 | Potenzieren durch sukzessives Quadrieren | PAP verfolgen, Wertetabelle, PAP → Python, Schleifendurchläufe zählen |
| 3 | Zyklische Verschiebung eines sortierten Feldes | Programm mit Einschränkungen (eine Schleife, kein zweites Feld, kein `in`) |
| 4 | Mustererkennung: ist v Teilwort von w? | Strings nur über Einzelzeichen-Vergleiche |
| 5 | Sudoku: enthält jede Zeile/Spalte 1–9? | 2D-Feld, verschachtelte Schleifen |
| 6 | Adjazenzlisten → Adjazenzmatrix, max. Aus-/Eingangsgrad | Funktionen auf Graphen |

**Rezept für „Schreiben Sie ein Programm, das …“**

1. Ein- und Ausgabe festlegen: Was wird eingelesen (`int(input())`, Liste als Parameter)? Was wird ausgegeben bzw. zurückgegeben?
2. Die Idee in einem Satz hinschreiben, zum Beispiel „zähle die Stellen mit A[i] > A[i+1]“. Das bringt Teilpunkte, auch wenn der Code Fehler hat.
3. **Einschränkungen der Aufgabe einhalten:** keine `in`-Ausdrücke, nicht sortieren, keine zweite Liste, genau eine Schleife. Das wird streng kontrolliert.
4. Randfälle prüfen: leere Liste, ein Element, alle gleich, Treffer ganz am Anfang oder Ende.
5. Den Code mit **einem Beispiel aus der Aufgabe** im Kopf durchspielen.

**Rezept für „Spielen Sie den Programmablauf durch“**

1. Spalten = Variablen, plus ggf. eine Spalte für die Ausgabe.
2. Erste Zeile = Werte vor der Schleife.
3. Pro Durchlauf eine Zeile mit den Werten **nach** dem Durchlauf.
4. Bei `n // 2` bzw. `n % 2` sauber rechnen. Bei 9 // 2 = 4 kommen viele durcheinander.

**Rezept für „Wie viele Schleifendurchläufe / Vergleiche?“**

- Halbieren pro Durchlauf (binäre Suche, Quadrieren mit `n //= 2`): ⌊log₂ n⌋ + 1 Durchläufe bis n = 0, also etwa 20 bei n = 10⁶ ≈ 2²⁰.
- Zwei verschachtelte Schleifen mit `j < n - i`: n(n−1)/2.
- Rekursion mit zwei Aufrufen auf n−1: etwa 2ⁿ. Zwei Aufrufe auf n/2 plus linearer Aufwand: n·log₂ n.

## altklausur | 14. Alte Zwischenklausur 2023/24 mit Lösungen | wichtig

Das ist Schömers Zwischenklausur von 2023/24: **7 Aufgaben, 100 Punkte**. Damals hatte man dafür nur **60 Minuten**, ihr habt morgen 100. Das ist die beste Vorlage, die es gibt. Löse sie **auf Papier** mit Uhr und klappe erst danach die Lösungen auf. Alle Lösungen sind ausgeführt und getestet.

**Was man daraus über den Stil lernt:**

- Fast alles ist „**Schreiben Sie eine Funktion …**“, oft mehrere kleine Funktionen, die aufeinander aufbauen (erst `zeilensumme`, dann `istMagisch`).
- Es gibt **Mathe-Teile**: eine Summenformel beweisen, eine Laufzeit begründen, eine Rekursion erkennen (Treppe → Fibonacci).
- Die Vorlesungsalgorithmen werden **abgewandelt**: Breitensuche zum Zweifärben, Backtracking für magische Quadrate.

| Aufgabe | Thema | Punkte |
|---|---|---|
| 1 | iterativ / rekursiv / konstante Laufzeit (Halbieren, log₂) | 18 |
| 2 | Periode eines Feldes | 12 |
| 3 | Matrix: Zeilen-/Spaltensummen, magisches Quadrat, Backtracking, Beweis | 25 |
| 4 | 3D-Feld erzeugen, Summe, Beweis der Summenformel | 16 |
| 5 | Adjazenzmatrix → Liste, Zweifärbbarkeit mit Breitensuche | 14 |
| 6 | Pangramm | 8 |
| 7 | Treppensteigen (Fibonacci) | 7 |

**Aufgabe 1 (6 + 6 + 6 P).**
1. Schreiben Sie eine iterative Funktion `f(n)`, die eine positive reelle Zahl n solange halbiert, bis ihr Wert kleiner oder gleich 1 wird. Die Funktion soll die Anzahl von Teilungsschritten zurückgeben.
2. Schreiben Sie eine rekursive Funktion `r(n)`, so dass r(n) = f(n) für n ∈ ℝ⁺.
3. Schreiben Sie eine Funktion `c(n)` mit konstanter Laufzeit, so dass c(n) = f(n) für n ∈ ℝ⁺.

<details class="sol" markdown="1"><summary>Lösung Aufgabe 1</summary>

```python
import math

def f(n):                      # iterativ
    k = 0
    while n > 1:
        n = n / 2
        k += 1
    return k

def r(n):                      # rekursiv
    if n <= 1:                 # Anker: kein Schritt nötig
        return 0
    return 1 + r(n / 2)        # ein Schritt + Rest

def c(n):                      # konstante Laufzeit: Formel statt Schleife
    if n <= 1:
        return 0
    return math.ceil(math.log2(n))
```

**Warum die Formel:** Nach k Schritten ist der Wert n/2ᵏ. Man braucht das kleinste k mit n/2ᵏ ≤ 1, also 2ᵏ ≥ n, also k ≥ log₂ n. Das kleinste solche k ist ⌈log₂ n⌉ (aufrunden). Beispiele: f(8) = 3, f(5) = 3, f(1000) = 10.
**Rekursion denken:** Ist n ≤ 1, braucht man 0 Schritte. Sonst braucht man einen Schritt und danach so viele, wie für n/2 nötig sind.

</details>

**Aufgabe 2 (6 + 6 P).** Gegeben sei ein Feld a der Länge n mit ganzzahligen Einträgen. Wenn für alle Indizes 0 ≤ i < n − k gilt, dass aᵢ = aᵢ₊ₖ, nennen wir die Folge periodisch mit einer Periode der Länge k, d. h. die ersten k Zeichen wiederholen sich.
1. Schreiben Sie eine Funktion `hatPeriode(a, k)`, die entscheidet, ob die Feldeinträge eine Periode der Länge k aufweisen.
2. Schreiben Sie eine Funktion `kleinstePeriode(a)`, die den kleinsten Wert k berechnet, sodass das Feld periodisch ist.

Beispiel: `a = [2,3,1,2,2,3,1,2,2,3,1,2,2,3]`: `hatPeriode(a,3)` → False, `hatPeriode(a,8)` → True, `kleinstePeriode(a)` → 4.

<details class="sol" markdown="1"><summary>Lösung Aufgabe 2</summary>

```python
def hatPeriode(a, k):
    for i in range(len(a) - k):     # i = 0 … n-k-1
        if a[i] != a[i + k]:
            return False            # ein Gegenbeispiel reicht
    return True

def kleinstePeriode(a):
    for k in range(1, len(a) + 1):  # kleinstes k zuerst testen
        if hatPeriode(a, k):
            return k
```

Idee: „für alle i gilt …“ heißt im Code: eine Schleife, die beim ersten Verstoß `False` zurückgibt, und `True` erst nach der Schleife. Bei `kleinstePeriode` von klein nach groß testen, dann ist der erste Treffer der kleinste. k = n ist immer eine Periode (die Schleife läuft dann gar nicht), es gibt also immer ein Ergebnis. Mit k = 0 anzufangen wäre falsch, denn aᵢ = aᵢ gilt trivialerweise.

</details>

**Aufgabe 3 (5 + 5 + 5 + 6 + 4 P).** Gegeben sei eine n×n-Matrix M mit natürlichen Zahlen.
1. Schreiben Sie eine Funktion `zeilensumme(M, i)`, die die Summe der i-ten Zeile berechnet.
2. Schreiben Sie eine Funktion `spaltensumme(M, j)`, die die Summe der j-ten Spalte berechnet.
3. Schreiben Sie eine Funktion `istMagisch(M)`, die prüft, ob M ein magisches Quadrat ist: Alle Spaltensummen, alle Zeilensummen und die Summen der beiden Diagonalen stimmen überein.
4. Schreiben Sie ein Programm, das ein magisches Quadrat der Größe n×n mit Hilfe von Backtracking finden kann. Als Einträge sollen die Zahlen 1 bis n² jeweils einmal verwendet werden.
5. Zeigen Sie, dass die Zeilen- und Spaltensummen in Teilaufgabe 4 den Wert n(n² + 1)/2 annehmen.

Beispiel: M = [[2,7,6],[9,5,1],[4,3,8]].

<details class="sol" markdown="1"><summary>Lösung Aufgabe 3.1–3.3</summary>

```python
def zeilensumme(M, i):
    s = 0
    for j in range(len(M)):
        s += M[i][j]          # Zeile i fest, Spalte läuft
    return s

def spaltensumme(M, j):
    s = 0
    for i in range(len(M)):
        s += M[i][j]          # Spalte j fest, Zeile läuft
    return s

def istMagisch(M):
    n = len(M)
    S = zeilensumme(M, 0)                 # Vergleichswert
    for i in range(n):
        if zeilensumme(M, i) != S or spaltensumme(M, i) != S:
            return False
    d1 = 0                                # Hauptdiagonale M[i][i]
    d2 = 0                                # Nebendiagonale M[i][n-1-i]
    for i in range(n):
        d1 += M[i][i]
        d2 += M[i][n - 1 - i]
    return d1 == S and d2 == S
```

Merke die Diagonalen: **Hauptdiagonale `M[i][i]`**, **Nebendiagonale `M[i][n-1-i]`**.

</details>

<details class="sol" markdown="1"><summary>Lösung Aufgabe 3.4 (Backtracking)</summary>

Die Felder werden der Reihe nach gefüllt, Position p = 0 … n²−1, also Zeile `p // n` und Spalte `p % n`. Für jedes Feld werden alle noch unbenutzten Zahlen probiert. Das ist das Schema aus Abschnitt 12.

```python
def zulaessig(M, i, j):
    n = len(M)
    S = n * (n * n + 1) // 2                  # Zielsumme (Teil 5)
    if zeilensumme(M, i) > S or spaltensumme(M, j) > S:
        return False                          # schon zu groß
    if j == n - 1 and zeilensumme(M, i) != S:
        return False                          # Zeile fertig, aber falsch
    if i == n - 1 and spaltensumme(M, j) != S:
        return False                          # Spalte fertig, aber falsch
    return True

def vervollstaendige(M, p, benutzt):
    n = len(M)
    if p == n * n:                            # alle Felder belegt
        return istMagisch(M)                  # Diagonalen prüfen
    i = p // n
    j = p % n
    for z in range(1, n * n + 1):
        if not benutzt[z]:
            M[i][j] = z                       # erweitern
            benutzt[z] = True
            if zulaessig(M, i, j):
                if vervollstaendige(M, p + 1, benutzt):
                    return True
            M[i][j] = 0                       # rückgängig
            benutzt[z] = False
    return False

n = 3
M = [[0 for j in range(n)] for i in range(n)]
benutzt = [False for z in range(n * n + 1)]
print(vervollstaendige(M, 0, benutzt))        # True
print(M)                                      # [[2,7,6],[9,5,1],[4,3,8]]
```

Leere Felder sind 0 und tragen nichts zur Summe bei. Darum funktioniert der Test „Summe > S“ schon für halb gefüllte Zeilen.

</details>

<details class="sol" markdown="1"><summary>Lösung Aufgabe 3.5 (Beweis)</summary>

Alle Einträge zusammen sind die Zahlen 1, 2, …, n². Ihre Summe ist nach Gauß 1 + 2 + … + n² = n²(n² + 1)/2.
Die n Zeilen zerlegen das Quadrat, jede Zahl liegt in genau einer Zeile. Alle n Zeilensummen sind gleich (= S). Also gilt n · S = n²(n² + 1)/2 und damit **S = n(n² + 1)/2**. Für die Spalten genauso.
Kontrolle: n = 3 ergibt 3·10/2 = 15, und 2 + 7 + 6 = 15.

</details>

**Aufgabe 4 (6 + 6 + 4 P).**
1. Schreiben Sie eine Funktion `erzeuge3DFeld(n)`, die ein dreidimensionales Feld F der Dimension n×n×n erzeugt und alle Elemente F[i][j][k] (0 ≤ i, j, k < n) mit dem Wert i + j + k initialisiert. Rückgabewert ist F.
2. Schreiben Sie ein Programm, das mit `erzeuge3DFeld` ein Feld für n = 4 erzeugt, die Summe s aller Feldelemente berechnet und mit `print` ausgibt.
3. Beweisen Sie: s = (3/2) · n³ · (n − 1).

<details class="sol" markdown="1"><summary>Lösung Aufgabe 4</summary>

```python
def erzeuge3DFeld(n):
    F = [[[i + j + k for k in range(n)] for j in range(n)] for i in range(n)]
    return F

n = 4
F = erzeuge3DFeld(n)
s = 0
for i in range(n):
    for j in range(n):
        for k in range(n):
            s += F[i][j][k]
print(s)            # 288
```

**3D-Feld lesen:** eine Liste von n „Ebenen“, jede Ebene eine n×n-Matrix. `F[i][j][k]`: Ebene i, Zeile j, Spalte k. Die **äußerste** Klammer gehört zu i, die **innerste** zu k.

Langform ohne Kurzschreibweise (genauso richtig):

```python
F = []
for i in range(n):
    ebene = []
    for j in range(n):
        zeile = []
        for k in range(n):
            zeile.append(i + j + k)
        ebene.append(zeile)
    F.append(ebene)
```

**Beweis:** s = Σᵢ Σⱼ Σₖ (i + j + k) = Σ i + Σ j + Σ k, jeweils über alle n³ Kombinationen.
Im Teil Σᵢ Σⱼ Σₖ i hängt der Summand nicht von j und k ab. Jeder Wert i kommt also n²-mal vor: n² · (0 + 1 + … + (n−1)) = n² · n(n−1)/2.
Für j und k gilt dasselbe. Also s = 3 · n² · n(n−1)/2 = **(3/2) n³ (n−1)**. Für n = 4: 1,5 · 64 · 3 = 288.

</details>

**Aufgabe 5 (8 + 6 P).** Gegeben sei die Adjazenzmatrix A eines ungerichteten Graphen G = (V, E) mit V = {0, 1, …, n−1}, als zweidimensionales Feld von booleschen Werten. Eine Kante (u, v) existiert genau dann, wenn `A[u][v]` den Wert True hat.
1. Schreiben Sie eine Funktion `konvertiere(A, G)`, die aus A eine Adjazenzliste G erstellt: G ist ein Feld von Feldern, `G[u]` enthält alle v mit `A[u][v] == True`.
2. Ein ungerichteter Graph heißt **zweifärbbar**, wenn man jedem Knoten eine von zwei Farben geben kann, so dass jede Kante Knoten mit unterschiedlichen Farben verbindet. Schreiben Sie eine Funktion `istZweiFaerbbar(G)` für einen ungerichteten, zusammenhängenden Graphen. Verwenden Sie eine modifizierte Breitensuche.

<details class="sol" markdown="1"><summary>Lösung Aufgabe 5</summary>

```python
def konvertiere(A, G):
    n = len(A)
    for u in range(n):
        G.append([])                 # Nachbarliste für u anlegen
        for v in range(n):
            if A[u][v]:              # == True
                G[u].append(v)
```

Achtung: G wird als **Parameter übergeben** (anfangs `[]`) und in der Funktion **verändert** (`append`). Das ist sichtbar beim Aufrufer, siehe Abschnitt 3 (Referenzen). Ein `return` ist nicht nötig. `G = [...]` in der Funktion wäre dagegen falsch, denn der Aufrufer sähe nichts davon.

```python
def istZweiFaerbbar(G):
    n = len(G)
    farbe = [-1 for v in range(n)]   # -1 = noch nicht gefärbt (statt besucht)
    farbe[0] = 0
    Q = [0]
    while len(Q) > 0:
        u = Q.pop(0)
        for v in G[u]:
            if farbe[v] == -1:            # neu entdeckt:
                farbe[v] = 1 - farbe[u]   #   Gegenfarbe geben
                Q.append(v)
            elif farbe[v] == farbe[u]:    # Nachbar hat gleiche Farbe
                return False
    return True
```

**Was ist modifiziert?** Statt `besucht` gibt es `farbe` (−1 heißt unbesucht). Jeder neu entdeckte Knoten bekommt die Gegenfarbe seines Entdeckers. Trifft man auf einen schon gefärbten Nachbarn **mit derselben Farbe**, ist der Graph nicht zweifärbbar.
Beispiele: Ein Viereck 0–1–2–3–0 ist zweifärbbar, ein Dreieck nicht. Allgemein ist ein Graph genau dann nicht zweifärbbar, wenn er einen Kreis ungerader Länge hat.

</details>

**Aufgabe 6 (8 P).** Gegeben sei eine Folge von kleinen Buchstaben, z. B. `"franz jagt im komplett verwahrlosten taxi quer durch bayern"`. Schreiben Sie eine Funktion `pangramm(satz)`, die prüft, ob jeder Buchstabe des Alphabets (ohne Umlaute) vorkommt.

<details class="sol" markdown="1"><summary>Lösung Aufgabe 6</summary>

```python
def pangramm(satz):
    gesehen = [False for i in range(26)]      # a … z
    for c in satz:
        if 'a' <= c <= 'z':                   # Leerzeichen, Umlaute ignorieren
            gesehen[ord(c) - ord('a')] = True # 'a' → 0, 'b' → 1, …
    for i in range(26):
        if not gesehen[i]:
            return False
    return True
```

Der Trick ist `ord(c) - ord('a')`: Das macht aus einem Buchstaben einen Index 0–25. Dasselbe Muster („Merkliste abhaken“) wie beim Sudoku-Test. Das Beispiel ergibt True.

</details>

**Aufgabe 7 (7 P).** Eine Treppe hat n Stufen. Man kann pro Schritt eine oder zwei Stufen nehmen. Schreiben Sie eine Funktion `zahlDerSchrittfolgen(n)`, die die Zahl der verschiedenen Schrittfolgen berechnet. Hinweis: Fibonacci-Folge.

<details class="sol" markdown="1"><summary>Lösung Aufgabe 7</summary>

**Überlegung:** Der **letzte** Schritt war entweder 1 Stufe (davor stand man auf Stufe n−1) oder 2 Stufen (davor auf n−2). Also gilt z(n) = z(n−1) + z(n−2) mit z(0) = 1 (nichts tun ist eine Möglichkeit) und z(1) = 1. Werte: 1, 1, 2, 3, 5, 8, 13, … Das ist die Fibonacci-Folge, um eins verschoben: z(n) = fib(n+1).

```python
def zahlDerSchrittfolgen(n):
    a, b = 1, 1              # z(0), z(1)
    for i in range(n):
        a, b = b, a + b
    return a
# z(3) = 3: 1+1+1, 1+2, 2+1;  z(4) = 5
```

Die rekursive Version `if n <= 1: return 1` / `return z(n-1) + z(n-2)` ist auch richtig, aber exponentiell langsam (Abschnitt 10).

</details>

## aufgaben | 15. Übungsaufgaben (auf Papier lösen!) | aufgaben

Löse jede Aufgabe zuerst auf Papier und klappe erst dann die Lösung auf. Die mit ★ sind auf Klausurniveau.

**A1 – Wertetabelle.** Spiele den Algorithmus „Potenzieren durch sukzessives Quadrieren“ für x = 3, n = 13 durch und gib nach jedem Durchlauf x, n, p an:

```python
p = 1
while n != 0:
    if n % 2 == 1:
        p = p * x
    x = x * x
    n = n // 2
print(p)
```

<details class="sol" markdown="1"><summary>Lösung A1</summary>

| Durchlauf | x | n | p |
|---|---|---|---|
| Start | 3 | 13 | 1 |
| 1 | 9 | 6 | 3 |
| 2 | 81 | 3 | 3 |
| 3 | 6561 | 1 | 243 |
| 4 | 43046721 | 0 | 1594323 |

Ausgabe: 1594323 = 3¹³. Die Bits von 13 = 1101₂ entscheiden, wann p mit x multipliziert wird. Bei n = 1.000.000 ≈ 2²⁰ braucht man 20 Durchläufe.

</details>

**A2 – Referenzen.** Was wird ausgegeben?

```python
a = [1, 2, 3]
b = a
c = a[:]
b.append(4)
c[0] = 9
print(a, b, c)
```

<details class="sol" markdown="1"><summary>Lösung A2</summary>

`[1, 2, 3, 4] [1, 2, 3, 4] [9, 2, 3]`. b ist dieselbe Liste wie a, c ist eine Kopie.

</details>

**A3 – Parameterübergabe ★.** Was wird ausgegeben?

```python
def f(L):
    L.append(1)
    L = [0]
    L.append(2)
    return L

A = [5]
B = f(A)
print(A, B)
```

<details class="sol" markdown="1"><summary>Lösung A3</summary>

`[5, 1] [0, 2]`. `L.append(1)` verändert das Objekt, auf das auch A zeigt. Ab `L = [0]` zeigt der lokale Name auf eine neue Liste, A bleibt `[5, 1]`.

</details>

**A4 – 2D-Falle.** Was wird ausgegeben?

```python
M = [[0] * 3] * 2
M[0][0] = 1
print(M)
```

<details class="sol" markdown="1"><summary>Lösung A4</summary>

`[[1, 0, 0], [1, 0, 0]]`. Beide Zeilen sind dasselbe Objekt. Richtig wäre `[[0 for j in range(3)] for i in range(2)]`.

</details>

**A5 – Ausdrücke und else.** Gib jeweils das Ergebnis an: `list(range(10, 0, -3))`, `-7 // 2`, `-7 % 2`, `21 / 7`, `'Zebra' < 'apfel'`. Was gibt dieser Code aus?

```python
for i in range(2, 10):
    if i * i > 30:
        print('break bei', i)
        break
else:
    print('kein break')
```

<details class="sol" markdown="1"><summary>Lösung A5</summary>

`[10, 7, 4, 1]`, `-4`, `1`, `3.0`, `True`. Ausgabe: `break bei 6`, und das `else` wird **nicht** ausgeführt.

</details>

**A6 – Intervallschnitt (In-Class 1).** Lies ganze Zahlen a1, b1, a2, b2 ein (mit a1 ≤ b1, a2 ≤ b2) und gib aus, ob sich die abgeschlossenen Intervalle [a1, b1] und [a2, b2] schneiden.

<details class="sol" markdown="1"><summary>Lösung A6</summary>

```python
a1 = int(input('a1 = ')); b1 = int(input('b1 = '))
a2 = int(input('a2 = ')); b2 = int(input('b2 = '))
if b1 < a2 or b2 < a1:
    print('Schnitt ist leer')
else:
    print('Die Intervalle schneiden sich')
```

Idee: Leer ist der Schnitt genau dann, wenn eines der Intervalle ganz links vom anderen liegt. Achtung, abgeschlossen: [1, 3] und [3, 5] schneiden sich in 3.

</details>

**A7 – Zyklisch verschobenes sortiertes Feld ★ (In-Class 3).** Gegeben ist eine Liste A mit n ≥ 1 ganzen Zahlen. Gib genau dann `True` aus, wenn A selbst **nicht** sortiert ist, aber eine zyklische Verschiebung A[k], …, A[n−1], A[0], …, A[k−1] mit k > 0 nichtfallend sortiert ist. Benutze genau eine Schleife, keine zweite Liste, kein Sortieren und kein `in`.

<details class="sol" markdown="1"><summary>Lösung A7</summary>

```python
n = len(A)
abstiege = 0
for i in range(n - 1):
    if A[i] > A[i + 1]:
        abstiege += 1
print(abstiege == 1 and A[n - 1] <= A[0])
```

Idee: Eine zyklisch verschobene sortierte Folge hat genau **eine** Abstiegsstelle (beim Übergang vom größten zum kleinsten Element). Danach muss das letzte Element ≤ dem ersten sein, damit der „Umlauf“ passt. Ein schon sortiertes Feld hat 0 Abstiege, also `False`.
Tests: [4,5,5,1,2,3] → True, [1,2,3,4,5] → False, [1,1,1] → False, [3,1,2,0] → False, [2,1] → True.

</details>

**A8 – Teilwort ohne `in` ★ (In-Class 4).** Schreibe eine Funktion `teilwort(w, v)`, die `True` liefert, wenn v ein Teilwort von w ist. Erlaubt sind nur Vergleiche einzelner Zeichen.

<details class="sol" markdown="1"><summary>Lösung A8</summary>

```python
def teilwort(w, v):
    n = len(w); m = len(v)
    for k in range(n - m + 1):          # mögliche Startpositionen
        j = 0
        while j < m and w[k + j] == v[j]:
            j += 1
        if j == m:                      # alle m Zeichen passen
            return True
    return False
```

Laufzeit im schlimmsten Fall (n−m+1)·m. Beispiel: `teilwort('freibetrag', 'reibe')` → True, mit `'reise'` → False.

</details>

**A9 – Sudoku-Zeilen (In-Class 5).** A ist ein 9×9-Feld mit Einträgen aus 1…9. Prüfe, ob jede Zeile alle Ziffern 1 bis 9 enthält. Danach dasselbe für die Spalten.

<details class="sol" markdown="1"><summary>Lösung A9</summary>

```python
ok = True
for z in range(9):
    gesehen = [False for d in range(10)]
    for s in range(9):
        d = A[z][s]
        if gesehen[d]:          # Ziffer doppelt → dann fehlt eine andere
            ok = False
        gesehen[d] = True
print(ok)
```

Spalten: Die Rollen tauschen, also außen `for s in range(9)` und innen `d = A[z][s]` mit `for z in range(9)`. Weil es 9 Einträge aus 9 möglichen Ziffern sind, gilt: keine doppelt ⇔ alle da.

</details>

**A10 – Graphen ★ (In-Class 6).** Schreibe `AdjListsToMatrix(G)`, `maxOutDegree(G)` und `maxInDegree(G)`. Teste mit `G = [[1],[2,3],[0,1,3,4],[2,4],[]]`.

<details class="sol" markdown="1"><summary>Lösung A10</summary>

```python
def AdjListsToMatrix(G):
    n = len(G)
    A = [[0 for v in range(n)] for u in range(n)]
    for u in range(n):
        for v in G[u]:
            A[u][v] = 1
    return A

def maxOutDegree(G):
    best = 0
    for u in range(len(G)):
        if len(G[u]) > len(G[best]):
            best = u
    return best

def maxInDegree(G):
    n = len(G)
    deg = [0 for v in range(n)]
    for u in range(n):
        for v in G[u]:
            deg[v] += 1
    best = 0
    for v in range(n):
        if deg[v] > deg[best]:
            best = v
    return best
```

Für das Beispiel ergibt sich: Matrix wie auf dem Blatt, `maxOutDegree` = 2 (vier Kanten), `maxInDegree` = 1 (Eingangsgrad 2, die Knoten 1 bis 4 haben alle 2, der erste gewinnt).

</details>

**A11 – Rekursion.** Schreibe eine rekursive Funktion `qs(n)`, die die Quersumme einer natürlichen Zahl berechnet.

<details class="sol" markdown="1"><summary>Lösung A11</summary>

```python
def qs(n):
    if n < 10:
        return n
    return n % 10 + qs(n // 10)
```

`qs(4711)` = 1 + qs(471) = 1 + 1 + qs(47) = 1 + 1 + 7 + 4 = 13.

</details>

**A12 – Hanoi.** Wie viele Züge macht `hanoi(3, 1, 2, 3)`? Wie lauten die ersten vier Ausgaben? Begründe die Formel für die Zugzahl.

<details class="sol" markdown="1"><summary>Lösung A12</summary>

7 Züge. Die ersten vier: 1→2, 1→3, 2→3, 1→2.
Formel: T(n) = 2·T(n−1) + 1, T(0) = 0, also T(n) = 2ⁿ − 1, hier 2³ − 1 = 7.

</details>

**A13 – Backtracking ★.** Gegeben eine Liste A positiver Zahlen und ein Ziel s. Finde mit Backtracking eine Teilliste, deren Summe genau s ist (Teilsummenproblem).

<details class="sol" markdown="1"><summary>Lösung A13</summary>

```python
def vervollstaendige(K, i, rest):
    # K: bisher gewählte Zahlen, i: nächster Index in A, rest: noch fehlende Summe
    if rest == 0:
        return True
    if i == len(A) or rest < 0:
        return False
    K.append(A[i])                       # A[i] nehmen
    if vervollstaendige(K, i + 1, rest - A[i]):
        return True
    K.pop()                              # rückgängig machen
    return vervollstaendige(K, i + 1, rest)   # A[i] nicht nehmen

A = [8, 6, 7, 5, 3]
K = []
print(vervollstaendige(K, 0, 15), K)     # True [8, 7]
```

`rest < 0` schneidet aussichtslose Äste ab. Das funktioniert, weil alle Zahlen positiv sind.

</details>

**A14 – Laufzeiten.** (a) Wie viele Vergleiche macht Bubblesort bei n = 10? (b) Wie viele Schritte braucht die binäre Suche höchstens bei 1000 Elementen? (c) Wie viele Vergleiche macht Mergesort etwa bei n = 1024? (d) Ein Bubblesort braucht für 4000 Zahlen 2 Sekunden. Wie lange ungefähr für 16000?

<details class="sol" markdown="1"><summary>Lösung A14</summary>

(a) 10·9/2 = 45. (b) ⌈log₂ 1000⌉ = 10, weil 2¹⁰ = 1024. (c) n·log₂ n = 1024·10 = 10.240. (d) Vierfaches n heißt 16-fache Zeit, also etwa 32 Sekunden.

</details>

**A15 – Mergesort verfolgen.** Sortiere [5, 2, 8, 1, 9, 3] mit `sort`. Gib alle Ergebnisse von `merge` in der Reihenfolge an, in der sie entstehen.

<details class="sol" markdown="1"><summary>Lösung A15</summary>

Teilung: [5,2,8] | [1,9,3], dann [5] | [2,8] und [1] | [9,3].
Merges der Reihe nach: [2,8] → [2,5,8] → [3,9] → [1,3,9] → [1,2,3,5,8,9].

</details>

**A16 – Breitensuche verfolgen.** `G = [[], [2,3], [4], [4,5], [6], [6], []]`, Start 1. Gib die Reihenfolge an, in der die Knoten aus Q entnommen werden, das Feld `pred` am Ende und den kürzesten Weg von 1 nach 6.

<details class="sol" markdown="1"><summary>Lösung A16</summary>

Entnahme-Reihenfolge: 1, 2, 3, 4, 5, 6.
pred: pred[2] = 1, pred[3] = 1, pred[4] = 2 (4 wird zuerst von 2 aus entdeckt), pred[5] = 3, pred[6] = 4.
Kürzester Weg 1 → 6 (rückwärts: 6 ← 4 ← 2 ← 1): **1 → 2 → 4 → 6**, 3 Kanten.

</details>

## cheat | 16. Vorschlag für dein Cheat Sheet (A4, beidseitig) | start

Schreib das selbst mit der Hand, denn das Schreiben ist schon eine Wiederholung. Nimm nur auf, was du nicht sicher im Kopf hast.

**Vorderseite: Python-Syntax und Fallen**

- `/` ergibt float, `//` floor, `%` Rest, `**` Potenz. `-7 // 2 = -4`, `-7 % 2 = 1`.
- `input()` liefert str, also `int(...)`. `print(a, end='')`, `'%.2f' % x`.
- `range(a, b, s)`: b exklusiv. `range(n-1, -1, -1)` läuft rückwärts.
- `while/for … else`: else nur ohne break.
- Listen: `append`, `pop()`, `pop(0)`, `index`, `len`, `L[a:b]` (Kopie), `L[:]`.
- 2D: `[[0 for j in range(m)] for i in range(n)]`, nie `[[0]*m]*n`.
- Referenzen: Mutation sichtbar, Neuzuweisung nicht. Flache Kopie bei 2D.
- `a, b = b, a + b` (simultan). `return (i, j)` und `z, s = f()`.
- Dateien: `open`, `for zeile in datei`, `rstrip()`, `split()`, `close()`.

**Rückseite: Algorithmen-Gerüste und Laufzeiten**

- Euklid (3 Zeilen), Primtest `x*x <= n` mit while-else.
- Bubblesort-Doppelschleife + Invariante, n(n−1)/2.
- Binäre Suche (links/rechts/mitte, `<=`, ±1), ⌈log₂ n⌉.
- BFS (besucht, pred, Q, pop(0), sofort markieren), Weg rückwärts.
- merge (drei while-Schleifen), `sort` rekursiv, T(n) = n·log₂ n.
- Hanoi (3 Zeilen), 2ⁿ − 1.
- Backtracking-Schema + n-Damen-`zulaessig` (`abs(S[k]-S[i]) == k-i`).
