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

**Plan für morgen (etwa 4 Stunden):**

1. Abschnitte 1–3 (Python-Details, Programmablaufpläne, Referenzen) zügig, **30 min**
2. Abschnitte 4–9 gründlich, vor allem Graphen, Rekursion und Backtracking. Jeden Algorithmus einmal **selbst auf Papier** schreiben, ohne hinzuschauen. **105 min**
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

## suche | 6. Binäre Suche und 2D-Felder | wichtig

**Binäre Suche (V04)**, Voraussetzung: Die Liste ist **sortiert**.

```python
links = 0
rechts = n - 1
while links <= rechts:
    mitte = (links + rechts) // 2
    if suchwort < lexikon[mitte]:
        rechts = mitte - 1
    elif suchwort > lexikon[mitte]:
        links = mitte + 1
    else:
        gefunden = True
        break
else:
    gefunden = False
```

- **Invariante:** Wenn das Suchwort vorkommt, dann im Bereich `lexikon[links..rechts]`.
- **Abbruch:** Gefunden, oder der Bereich ist leer (`links > rechts`).
- **Laufzeit:** Nach k Schritten ist der Bereich n/2ᵏ groß. Aus n/2ᵏ ≤ 1 folgt k ≥ log₂ n. Also reichen **⌈log₂ n⌉** Schritte. Beispiel: 2.000.000 ≈ 2²¹ Wörter, also höchstens 21 Schritte. Lineare Suche bräuchte bis zu 2 Millionen.
- **Typische Fehler:** `mitte = (links + rechts) / 2` (float!), `rechts = mitte` statt `mitte - 1` (Endlosschleife), `<` statt `<=` in der Schleifenbedingung (verfehlt das letzte Element).

**2D-Felder: Abstandstabelle (V04)**

```python
stadt = ['MZ', 'KO', 'TR', 'SP', 'WO', 'KL', 'LU']
dist = [[0, 61, 119, ...], ...]       # dist[i][j] = Entfernung Stadt i → Stadt j
print(dist[stadt.index('MZ')][stadt.index('KL')])
```

Die Tabelle ist symmetrisch: `dist[A][B] = dist[B][A]`. Darum läuft die innere Schleife beim Aufbau nur über `range(Aidx + 1, n)`.

**Matrixmultiplikation (V05):** C = A·B mit A als n×d- und B als d×m-Matrix:

```python
n = len(A); d = len(A[0]); m = len(B[0])
C = [[0 for j in range(m)] for i in range(n)]
for i in range(n):
    for j in range(m):
        for k in range(d):
            C[i][j] += A[i][k] * B[k][j]
```

Laufzeit n·m·d, also n³ für quadratische Matrizen.

## graphen | 7. Graphen und Breitensuche (BFS) | neu

**Grundbegriffe**

- Ein **Graph** G = (V, E) besteht aus **Knoten** V (engl. vertices) und **Kanten** E (edges). In der Vorlesung sind die Knoten durchnummeriert: 0, 1, …, n−1 (oder ab 1, dann ist `G[0]` leer).
- **Gerichtet:** Eine Kante u → v ist eine Einbahnstraße. **Ungerichtet:** Kanten gelten in beide Richtungen, wie bei der London Tube.
- **Nachbarn** von u: alle v mit einer Kante u → v.
- **Weg:** Eine Folge von Knoten, bei der jeweils eine Kante zum nächsten führt. Seine **Länge** ist die Zahl der Kanten.
- **Abstand** von s zu v: die Länge eines kürzesten Weges. Genau den berechnet die Breitensuche.

**Ein durchgerechnetes Beispiel.** G = `[[1], [2, 3], [0, 1, 3, 4], [2, 4], []]` hat 5 Knoten. Knoten 2 hat Kanten nach 0, 1, 3 und 4. Knoten 4 hat keine ausgehenden Kanten.

Breitensuche ab Knoten 0, Zustand von Q nach jedem Entnehmen:

| entnommen u | neu entdeckt (pred = u) | Q danach |
|---|---|---|
| – | Start: 0 besucht | [0] |
| 0 | 1 | [1] |
| 1 | 2, 3 | [2, 3] |
| 2 | 4 (0, 1, 3 schon besucht) | [3, 4] |
| 3 | – (2, 4 schon besucht) | [4] |
| 4 | – | [] |

Ergebnis: pred[1] = 0, pred[2] = 1, pred[3] = 1, pred[4] = 2. Kürzester Weg 0 → 4: rückwärts 4 ← 2 ← 1 ← 0, also **0 → 1 → 2 → 4**. Die Abstände sind 0: 0, 1: 1, 2: 2, 3: 2, 4: 3.

**Die Idee in einem Satz:** Die Breitensuche breitet sich wie eine Welle aus. Erst werden alle Knoten mit Abstand 1 gefunden, dann alle mit Abstand 2, und so weiter. Die Warteschlange (first in, first out) sorgt für diese Reihenfolge.

**Darstellung eines gerichteten Graphen G = (V, E) mit Knoten 0 … n−1:**

- **Adjazenzliste:** `G[u]` = Liste der Knoten v mit einer Kante u → v. Beispiel: `G = [[1], [2, 3], [0, 1, 3, 4], [2, 4], []]`.
- **Adjazenzmatrix:** `A[u][v] = 1` genau dann, wenn u → v eine Kante ist. Sie braucht n² Speicher, die Liste nur n + |E|.
- **Ausgangsgrad** von u = `len(G[u])` = Zeilensumme von A. **Eingangsgrad** von v = Anzahl der u mit v in `G[u]` = Spaltensumme von A.
- Ein **ungerichteter** Graph speichert jede Kante in beide Richtungen (LondonTube: `G[u].append(v)` und `G[v].append(u)`).

**Breitensuche (V05/V06)**, liefert kürzeste Wege (gemessen in der Zahl der Kanten) vom Startknoten aus.

```python
besucht = [False for i in range(n)]
pred = [0 for i in range(n)]          # Vorgänger auf dem kürzesten Weg
Q = [start]                           # Warteschlange
besucht[start] = True
while len(Q) > 0:
    u = Q.pop(0)                      # vorne entnehmen
    for v in G[u]:
        if not besucht[v]:
            Q.append(v)               # hinten anfügen
            besucht[v] = True         # SOFORT markieren, nicht erst beim Entnehmen
            pred[v] = u
# Weg rückwärts ausgeben: ziel -> pred[ziel] -> ... -> start
u = ziel
while u != start:
    print(u, '<-', end=' ')
    u = pred[u]
print(start)
```

**Warum kürzeste Wege?** Die Warteschlange arbeitet die Knoten in der Reihenfolge ihres Abstands ab: erst alle mit Abstand 1, dann alle mit Abstand 2 usw. Jeder Knoten wird genau einmal eingereiht. **Laufzeit:** O(|V| + |E|) (mit `pop(0)` streng genommen langsamer).

**Typische Fehler:**
- Den Startknoten nicht als besucht markieren.
- Erst beim Entnehmen markieren, dann landen Knoten doppelt in Q.
- `Q.pop()` statt `Q.pop(0)` nehmen: Das ergibt einen Stack und damit **Tiefensuche**, die keine kürzesten Wege liefert.

## rekursion | 8. Rekursion, Hanoi, Mergesort | neu

**Rekursive Funktion = Rekursionsanker + Selbstaufruf mit kleinerem Problem.**

**Wie man rekursiv denkt:** Man nimmt an, die Funktion löst das **kleinere** Problem schon richtig (wie bei einer Induktion), und überlegt nur: Wie baue ich daraus die Lösung für n? Dazu kommt ein Anker, der ohne Selbstaufruf auskommt.

**Was der Rechner dabei tut (Aufrufstapel):** Jeder Aufruf bekommt seine eigenen lokalen Variablen und wartet, bis der innere Aufruf zurückkommt. Für f(3) mit der Fakultät:

```text
f(3) = 3 * f(2)          wartet
       f(2) = 2 * f(1)   wartet
              f(1) = 1 * f(0)
                     f(0) = 1      ← Anker
              f(1) = 1
       f(2) = 2
f(3) = 6
```

Fehlt der Anker oder wird das Problem nicht kleiner, läuft die Rekursion endlos (in Python: `RecursionError`).

```python
def f(n):                  # Fakultät
    if n == 0:
        return 1
    return n * f(n - 1)

def fib(n):                # Fibonacci: 0, 1, 1, 2, 3, 5, 8, 13, …
    if n == 0: return 0
    if n == 1: return 1
    return fib(n - 1) + fib(n - 2)
```

**Aufrufbaum:** `fib(5)` erzeugt **15 Aufrufe**, weil dieselben Werte immer wieder berechnet werden. Die Zahl der Aufrufe wächst exponentiell, etwa wie fib(n) selbst. Die iterative Version mit `a, b = b, a + b` braucht nur n Schritte.

**Memoisierung:** Bereits berechnete Werte werden gespeichert, dann braucht man nur noch linear viele Aufrufe.

```python
G = [0, 1]
def f(n):
    if n < len(G):
        return G[n]
    G.append(f(n - 1) + f(n - 2))
    return G[n]
```

**Türme von Hanoi (V07)**

```python
def hanoi(n, start, ziel, hilf):
    if n == 0:
        return
    hanoi(n - 1, start, hilf, ziel)   # n-1 Scheiben aus dem Weg
    print(start, ' -> ', ziel)        # größte Scheibe bewegen
    hanoi(n - 1, hilf, ziel, start)   # n-1 Scheiben darauf
```

**Zahl der Züge:** T(n) = 2·T(n−1) + 1 mit T(0) = 0, also **T(n) = 2ⁿ − 1** (n = 3: 7 Züge, n = 64: astronomisch). Beweis per Induktion: 2·(2ⁿ⁻¹ − 1) + 1 = 2ⁿ − 1.
`hanoi(2, 1, 2, 3)` gibt aus: 1→3, 1→2, 3→2.

**Mergesort, Divide and Conquer (V07)**

1. **Teilen:** Liste in zwei Hälften.
2. **Herrschen:** Beide Hälften rekursiv sortieren.
3. **Kombinieren:** Die zwei sortierten Listen **mischen** (merge).

```python
def merge(A, B):
    C = []
    i = j = 0
    while i < len(A) and j < len(B):
        if A[i] < B[j]:
            C.append(A[i]); i += 1
        else:
            C.append(B[j]); j += 1
    while i < len(A):
        C.append(A[i]); i += 1
    while j < len(B):
        C.append(B[j]); j += 1
    return C

def sort(L):
    n = len(L)
    if n == 1:
        return L
    mitte = n // 2
    A = sort(L[0:mitte])
    B = sort(L[mitte:n])
    return merge(A, B)
```

**Laufzeit:** T(n) = 2·T(n/2) + n mit T(1) = 0, das ergibt **T(n) = n·log₂ n**. Für n = 1024 sind das 10.240 Vergleiche, bei Bubblesort etwa 523.000.
Warum? Es gibt log₂ n Rekursionsebenen, und auf jeder Ebene wird insgesamt n-mal gemischt.
Achtung: `sort([])` würde hier unendlich rekursieren, der Anker deckt nur n == 1 ab.

**Weitere Rekursionen aus den Take-Home-Blättern**

```python
def potenzmenge(n, A):                    # alle Teilmengen der ersten n Elemente
    if n == 0:
        return [[]]
    P = []
    for M in potenzmenge(n - 1, A):
        P.append(M)                       # ohne A[n-1]
        P.append(M + [A[n - 1]])          # mit A[n-1]
    return P                              # 2^n Teilmengen
```

Permutationen (Take-Home 7): Jedes Element einmal an die letzte Stelle tauschen, den Rest rekursiv permutieren und danach zurücktauschen. Das ergibt n! Permutationen.

## backtracking | 9. Backtracking: n-Damen, Sudoku, Färbung | neu

**Idee:** Eine Teillösung Schritt für Schritt erweitern. Ist die Erweiterung **zulässig**, wird rekursiv weitergemacht. Führt sie nicht zum Ziel, wird sie **rückgängig gemacht** (Backtracking) und die nächste Möglichkeit probiert.

**Das allgemeine Schema (Vorlesung 08), unbedingt auswendig:**

```python
def vervollstaendige(K):
    if ist_vollstaendig(K):
        return True
    for E in moegliche_Erweiterungen:
        erweitere(K, E)
        if zulaessig(K):
            if vervollstaendige(K):
                return True
        mache_rueckgaengig(K, E)
    return False
```

**n-Damen:** Die Stellung ist eine Liste `S`, wobei `S[i]` die Zeile der Dame in Spalte i ist. Damit gibt es automatisch nur eine Dame pro Spalte.

```python
def zulaessig(S):                 # prüft nur die zuletzt gesetzte Dame
    k = len(S) - 1
    for i in range(k):
        if S[i] == S[k]:                    # gleiche Zeile
            return False
        if abs(S[k] - S[i]) == k - i:       # gleiche Diagonale
            return False
    return True

def vervollstaendige(S):
    if len(S) == n:
        return True
    for i in range(n):
        S.append(i)
        if zulaessig(S):
            if vervollstaendige(S):
                return True
        S.pop()
    return False
```

Für n = 6 ist die erste gefundene Lösung `[1, 3, 5, 0, 2, 4]`.

**Durchgespielt für n = 4** (✗ = unzulässig, wird sofort wieder entfernt):

| Schritt | Stellung S | Ergebnis |
|---|---|---|
| 1 | [0] | ok |
| 2 | [0,0], [0,1] | ✗ gleiche Zeile, ✗ Diagonale |
| 3 | [0,2] | ok |
| 4 | [0,2,0] … [0,2,3] | alle ✗ → **Backtrack**: 2 entfernen |
| 5 | [0,3] | ok |
| 6 | [0,3,1] | ok |
| 7 | [0,3,1,0] … [0,3,1,3] | alle ✗ → Backtrack |
| 8 | [0,3,2], [0,3,3] | ✗ → Backtrack bis ganz nach oben: 0 entfernen |
| 9 | [1], [1,3], [1,3,0] | ok, ok, ok |
| 10 | [1,3,0,2] | ok, **len(S) = 4 → Lösung** |

Insgesamt werden nur 26 Stellungen geprüft statt aller 4⁴ = 256. **Diagonalbedingung:** Zwei Damen (i, S[i]) und (k, S[k]) stehen genau dann auf einer Diagonalen, wenn |S[k] − S[i]| = |k − i|.

**Sudoku:** Ein 9×9-Feld, 0 steht für leer.
- `freiesFeld(S)` liefert `(z, s)` des ersten leeren Felds oder `(-1, -1)`.
- Für jede Ziffer 1…9: `S[z][s] = ziffer` setzen. Ist das zulässig und klappt `vervollstaendige(S)`, gib `True` zurück. Sonst `S[z][s] = 0`.
- Zulässig heißt: Die Ziffer steht nicht schon in Zeile z, Spalte s oder im 3×3-Block ab `(3*(z//3), 3*(s//3))`.

**Graphfärbung (Vier-Farben-Problem):** Die Knoten werden der Reihe nach mit den Farben 1–4 gefärbt. Eine Farbe ist zulässig, wenn kein Nachbar sie schon hat. Schömer prüft das mit dem `for … else`-Muster:

```python
for v in G[u]:
    if farbe[v] == farbe[u]:
        break
else:
    if faerbeKnoten(u + 1, farbe):
        return True
```

**Warum Backtracking schneller ist als „alles ausprobieren“:** Eine unzulässige Teillösung wird sofort verworfen, und mit ihr alle ihre Vervollständigungen. Im schlimmsten Fall bleibt die Laufzeit aber exponentiell.

## typen | 10. Aufgabentypen aus den In-Class-Blättern | wichtig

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

## aufgaben | 11. Übungsaufgaben (auf Papier lösen!) | aufgaben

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

## cheat | 12. Vorschlag für dein Cheat Sheet (A4, beidseitig) | start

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
