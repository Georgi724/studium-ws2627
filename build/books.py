# -*- coding: utf-8 -*-
"""Literatur aus den offiziellen Empfehlungen – NUR als Quelle für Lernpfad-Aufgaben und Nachbereiten-Texte.
Auf der Website gibt es KEINE eigenen Buch-Bereiche/Verweise: Buchaufgaben werden ganz normal in die
Übungsleitern (uebung.py) bzw. Testvorbereitung (tests.py) übernommen, in eigenen Worten, mit eigenen Lösungen.

REGELN (auch für die geplante Aufgabe):
* READ: zu jedem Skript-Abschnitt die passenden Buchkapitel mit Seitenzahl (Buchseite, nicht PDF-Seite).
* EX: Buchaufgaben, Aufgabentext IN EIGENEN WORTEN (sinngemäß, nicht abschreiben), eigene Tipps
  und eigene Lösungen. Bei Bosch-Aufgaben mit (AT xyz) gibt es zusätzlich eine besprochene Lösung
  im Buch-Anhang „Aufgabentraining“, Seite xyz.
* overlap: Ist eine Buchaufgabe (fast) gleich einer Präsenz-/Abgabeaufgabe, Blatt-ID eintragen.
  Die Seite zeigt Tipp/Lösung dann erst NACH der Abgabefrist des Blattes.
  WICHTIG: Bei jedem neuen Blatt prüfen, ob Aufgaben aus diesen Büchern stammen
  (bisher: A.21 ≈ Bosch 1.5/6 ≈ Fischer 1.5/10, A.25 ≈ Bosch 2.1/2, A.28 b ≈ Fischer 1.5/7).
* Rohtexte der Aufgabenteile liegen in build/books/*.txt (privat, wird nicht veröffentlicht).
"""

BOOKS = {
    'bosch':   {'short': 'Bosch',   'title': 'S. Bosch: Lineare Algebra (5. Aufl., Springer 2014)', 'url': 'https://link.springer.com/book/10.1007/978-3-642-55260-1'},
    'fischer': {'short': 'Fischer', 'title': 'G. Fischer: Lineare Algebra (18. Aufl., Springer Spektrum 2014)', 'url': 'https://link.springer.com/book/10.1007/978-3-658-03945-5'},
    'forster': {'short': 'Forster/Wessoly', 'title': 'O. Forster, R. Wessoly: Übungsbuch zur Analysis 1 (7. Aufl., Springer Spektrum 2017)', 'url': 'https://link.springer.com/book/10.1007/978-3-658-17213-8'},
    'jaenich': {'short': 'Jänich',  'title': 'K. Jänich: Lineare Algebra (11. Aufl., Springer 2008)', 'url': 'https://link.springer.com/book/10.1007/978-3-540-75502-9'},
}

# Skript-Abschnitt -> [(Buch, Kapitel/Abschnitt, Seite, Kommentar)]
READ = {
 'lag-1-1-mengen-und-notationen': [('bosch', '1.1', 9, ''), ('fischer', '1.1', 32, '')],
 'lag-1-2-abbildungen': [('bosch', '1.1', 9, ''), ('fischer', '1.1', 32, ''), ('jaenich', '1.2', 8, '')],
 'lag-1-3-aequivalenzrelationen': [('fischer', '1.1', 32, 'Äquivalenzrelationen am Ende von 1.1'), ('bosch', '2.2', 65, 'Äquivalenzrelationen am Anfang')],
 'lag-2-1-gruppen-und-homomorphismen': [('bosch', '1.2', 13, ''), ('fischer', '1.2', 43, '')],
 'lag-2-2-untergruppen-kern-und-bild': [('bosch', '1.2', 13, ''), ('fischer', '1.2', 43, '')],
 'lag-2-3-ringe-und-koerper': [('bosch', '1.3', 17, ''), ('fischer', '1.3', 54, ''), ('jaenich', '2.5', 34, '')],
 'lag-2-4-die-komplexen-zahlen': [('jaenich', '2.2', 26, 'sehr anschaulich'), ('fischer', '1.3', 54, '')],
 'lag-3-1-vektorraeume-und-unterraeume': [('bosch', '1.4', 26, ''), ('fischer', '1.4', 75, ''), ('jaenich', '2.1–2.3', 20, 'anschaulich')],
 'lag-3-2-lineare-abbildungen': [('bosch', '2.1', 57, ''), ('fischer', '2.1', 106, ''), ('jaenich', '4.1', 80, '')],
 'lag-3-3-erzeugendensysteme-lineare-unabhaengigkeit-basen': [('bosch', '1.5', 32, 'Bosch sagt „System“ statt „Familie“'), ('fischer', '1.4–1.5', 75, ''), ('jaenich', '3.1', 56, '')],
 'lag-3-4-der-freie-vektorraum': [('bosch', '2.1', 57, 'lineare Abbildungen auf Basen festlegen')],
 'lag-3-5-austauschsatz-und-dimension': [('bosch', '1.5', 32, ''), ('fischer', '1.5', 86, ''), ('jaenich', '3.2 + 3.4', 60, 'Beweise in 3.4')],
 'lag-3-6-basen-in-beliebigen-vektorraeumen': [('bosch', '1.5', 41, 'Lemma von Zorn (1.5/15)')],
 'lag-3-7-der-rangsatz': [('bosch', '2.1', 57, 'Dimensionsformel für lineare Abbildungen'), ('fischer', '2.2', 114, ''), ('jaenich', '4.1', 80, '')],
 'lag-3-8-direkte-summen-summen-und-komplemente': [('bosch', '1.6', 44, ''), ('fischer', '1.6', 100, ''), ('jaenich', '3.2', 60, 'Dimensionsformel + Aufgabe 3.2')],
 'lag-3-9-quotientenvektorraeume': [('bosch', '2.2', 65, 'fast genau wie in der Vorlesung'), ('fischer', '2.2', 114, 'Quotienten am Ende von 2.2'), ('jaenich', '4.4', 97, 'sehr anschaulich')],
 'lag-3-10-homomorphismenraeume': [('bosch', '2.1', 57, ''), ('fischer', '2.1', 106, '')],
}

# Selbsttests (Multiple Choice mit Antworten im Buch)
SELFTESTS = [
 {'id': 'jt-2', 'book': 'jaenich', 'ref': 'Test 2.4', 'page': 32, 'answers': 248, 'secs': ['lag-3-1-vektorraeume-und-unterraeume'], 'title': 'Vektorräume und Unterräume'},
 {'id': 'jt-3', 'book': 'jaenich', 'ref': 'Test 3.3', 'page': 65, 'answers': 248, 'secs': ['lag-3-3-erzeugendensysteme-lineare-unabhaengigkeit-basen', 'lag-3-5-austauschsatz-und-dimension'], 'title': 'Lineare Unabhängigkeit, Basis, Dimension'},
 {'id': 'jt-4', 'book': 'jaenich', 'ref': 'Test 4.3', 'page': 95, 'answers': 248, 'secs': ['lag-3-2-lineare-abbildungen', 'lag-3-7-der-rangsatz'], 'title': 'Lineare Abbildungen'},
]

EA = r'\begin{enumerate}[label=\alph*)]'
EE = r'\end{enumerate}'

EX = [
 # ---------- 3.1 Unterräume
 {'id': 'f-1.4-1', 'src': ('fischer', '1.4', 'Aufgabe 1', 84), 'secs': ['lag-3-1-vektorraeume-und-unterraeume'], 'level': 1, 'kind': 'Wahr/Falsch',
  'title': 'Unterraum oder nicht?',
  'statement': r'''Entscheiden Sie, welche Mengen Unterräume sind:
''' + EA + r'''
\item $\{(x_1,x_2,x_3)\in\R^3\mid x_1 = x_2 = 2x_3\}$,
\item $\{(x_1,x_2)\in\R^2\mid x_1^2+x_2^2 = 0\}$,
\item $\{f\colon\R\to\R\mid f(x) = f(-x)\text{ für alle }x\}$,
\item $\{(x_1,x_2,x_3)\in\R^3\mid x_1\ge x_2\}$.
''' + EE,
  'hint': r'''Prüfschema: $0$ drin? Summe? Vielfaches? Bei b) erst ausrechnen, welche Punkte die Menge überhaupt enthält.''',
  'solution': r'''a) Ja: Kern der linearen Abbildung $(x_1,x_2,x_3)\mapsto(x_1-x_2,\ x_2-2x_3)$.\\
b) Ja: Über $\R$ ist $x_1^2+x_2^2 = 0$ nur für $x_1 = x_2 = 0$. Die Menge ist $\{0\}$.\\
c) Ja: Die Nullfunktion ist gerade, und mit $f,g$ sind auch $f+g$ und $\lambda f$ gerade.\\
d) Nein: $(1,0,0)$ liegt drin, $(-1)\cdot(1,0,0) = (-1,0,0)$ nicht.'''},
 {'id': 'b-1.4-1', 'src': ('bosch', '1.4', 'Aufgabe 1 (AT 294)', 31), 'secs': ['lag-3-1-vektorraeume-und-unterraeume', 'lag-3-9-quotientenvektorraeume'], 'level': 2, 'kind': 'Kurzbeweis',
  'title': 'Wann ist $a+U$ ein Unterraum?',
  'statement': r'''Sei $U\subseteq V$ ein Unterraum und $a\in V$. Für welche $a$ ist $a+U = \{a+u\mid u\in U\}$ wieder ein Unterraum von $V$? Begründen Sie.''',
  'hint': r'''Ein Unterraum enthält $0$. Wann liegt $0$ in $a+U$?''',
  'solution': r'''Genau für $a\in U$.\\
Ist $a\in U$, so ist $a+U = U$ (jedes $a+u$ liegt in $U$, und $u = a+(u-a)$), also ein Unterraum.\\
Ist $a+U$ ein Unterraum, so ist $0\in a+U$, also $0 = a+u$ für ein $u\in U$. Dann ist $a = -u\in U$.'''},
 # ---------- 3.2 Lineare Abbildungen
 {'id': 'f-2.1-2', 'src': ('fischer', '2.1', 'Aufgabe 2', 112), 'secs': ['lag-3-2-lineare-abbildungen'], 'level': 1, 'kind': 'Wahr/Falsch',
  'title': 'Linear oder nicht?',
  'statement': r'''Welche der Abbildungen sind linear?
''' + EA + r'''
\item $\R^2\to\R^2$, $(x,y)\mapsto(3x+2y,\ x)$,
\item $\R\to\R$, $x\mapsto ax+b$ mit festen $a,b\in\R$,
\item $\C\to\C$, $z\mapsto\overline z$, als $\C$-Vektorraum,
\item $\C\to\C$, $z\mapsto\overline z$, als $\R$-Vektorraum,
\item $\operatorname{Abb}(\R,\R)\to\R$, $f\mapsto f(1)$.
''' + EE,
  'hint': r'''Schnelltest $\varphi(0) = 0$? Bei c) und d) den Skalar $i$ bzw.\ einen reellen Skalar ausprobieren.''',
  'solution': r'''a) Ja. b) Nur für $b = 0$, sonst ist $\varphi(0) = b\neq0$. c) Nein: $\overline{i\cdot1} = -i\neq i\cdot\overline1 = i$. d) Ja: $\overline{z+w} = \overline z+\overline w$ und $\overline{\lambda z} = \lambda\overline z$ für reelles $\lambda$. e) Ja: $(f+g)(1) = f(1)+g(1)$, $(\lambda f)(1) = \lambda f(1)$.\\
\emph{Merke:} Linearität hängt vom Körper ab, siehe c) und d).'''},
 {'id': 'j-4.1', 'src': ('jaenich', '4.8', 'Aufgabe 4.1', 107), 'secs': ['lag-3-2-lineare-abbildungen', 'lag-3-4-der-freie-vektorraum'], 'level': 3, 'kind': 'Kurzbeweis',
  'title': 'Injektiv über eine Basis',
  'statement': r'''Sei $(v_1,\dots,v_n)$ eine Basis von $V$ und $f\colon V\to W$ linear. Zeigen Sie: $f$ ist genau dann injektiv, wenn $(f(v_1),\dots,f(v_n))$ linear unabhängig ist.''',
  'hint': r'''Benutze Prop.~3.11 ($f$ injektiv $\iff\Kern f = 0$) und schreibe einen Vektor im Kern in der Basis.''',
  'solution': r'''„$\Rightarrow$“: Ist $\sum\lambda_if(v_i) = 0$, so $f(\sum\lambda_iv_i) = 0$, also $\sum\lambda_iv_i\in\Kern f = 0$. Da die $v_i$ linear unabhängig sind, folgt $\lambda_i = 0$ (das ist auch Kor.~3.36 a).\\
„$\Leftarrow$“: Sei $v\in\Kern f$, $v = \sum\lambda_iv_i$. Dann $0 = f(v) = \sum\lambda_if(v_i)$, also alle $\lambda_i = 0$ und $v = 0$. Mit Prop.~3.11 ist $f$ injektiv.'''},
 {'id': 'f-2.1-3', 'src': ('fischer', '2.1', 'Aufgabe 3 a', 112), 'secs': ['lag-3-2-lineare-abbildungen'], 'level': 2, 'kind': 'Kurzbeweis',
  'title': 'Fixpunkte bilden einen Unterraum',
  'statement': r'''Sei $F\colon V\to V$ linear. Zeigen Sie, dass $\operatorname{Fix}F = \{v\in V\mid F(v) = v\}$ ein Unterraum von $V$ ist.''',
  'hint': r'''Schreibe $\operatorname{Fix}F$ als Kern einer linearen Abbildung.''',
  'solution': r'''$\operatorname{Fix}F = \Kern(F-\id_V)$, und $F-\id_V$ ist linear (Prop.~3.14). Kerne sind Unterräume (Prop.~3.12).'''},
 # ---------- 3.3 lineare Unabhängigkeit
 {'id': 'b-1.5-1', 'src': ('bosch', '1.5', 'Aufgabe 1', 43), 'secs': ['lag-3-3-erzeugendensysteme-lineare-unabhaengigkeit-basen'], 'level': 1, 'kind': 'Rechnen',
  'title': 'Lineare Unabhängigkeit prüfen',
  'statement': r'''Sind die folgenden Familien im $\R^3$ linear unabhängig?
''' + EA + r'''
\item $(1,0,-1),\ (1,2,1),\ (0,-3,2)$
\item $(1,1,1),\ (1,1,0),\ (1,0,0)$
\item $(9,1,5),\ (17,11,14),\ (9,1,5)$
\item $(1,2,3),\ (4,5,6),\ (6,9,12)$
\item $(1,9,7),\ (2,3,4),\ (9,7,6),\ (6,6,6)$
\item $(1,\alpha,0),\ (\alpha,1,0),\ (0,\alpha,1)$ mit $\alpha\in\R$
''' + EE,
  'hint': r'''Bei c) und e) braucht man nicht zu rechnen. Bei f) in Abhängigkeit von $\alpha$ untersuchen.''',
  'solution': r'''a) Unabhängig. b) Unabhängig (von unten nach oben auflösen). c) Abhängig: Der erste und dritte Vektor sind gleich. d) Abhängig: $-2(1,2,3)-(4,5,6)+(6,9,12) = 0$. e) Abhängig: vier Vektoren im $\R^3$ (Kor.~3.48). f) Unabhängig genau für $\alpha\neq\pm1$. Für $\alpha = 1$ sind die ersten beiden gleich, für $\alpha = -1$ ist der zweite das Negative des ersten.'''},
 {'id': 'f-1.4-9', 'src': ('fischer', '1.4', 'Aufgabe 9', 85), 'secs': ['lag-3-3-erzeugendensysteme-lineare-unabhaengigkeit-basen'], 'level': 2, 'kind': 'Rechnen',
  'title': 'Abhängig von einem Parameter',
  'statement': r'''Für welche $t\in\R$ sind $(1,3,4),\ (3,t,11),\ (-1,-4,0)$ linear abhängig?''',
  'hint': r'''Ansatz $a(1,3,4)+b(3,t,11)+c(-1,-4,0) = 0$. Aus der ersten und dritten Gleichung $a$ und $c$ durch $b$ ausdrücken.''',
  'solution': r'''Erste Gleichung: $a+3b-c = 0$. Dritte: $4a+11b = 0$, also $a = -\frac{11}4b$ und $c = a+3b = \frac14b$.\\
Zweite: $3a+tb-4c = -\frac{33}4b+tb-b = b\bigl(t-\frac{37}4\bigr) = 0$. Eine nicht-triviale Lösung ($b\neq0$) gibt es genau für $t = \frac{37}4$.'''},
 {'id': 'f-1.5-6', 'src': ('fischer', '1.5', 'Aufgabe 6', 98), 'secs': ['lag-3-3-erzeugendensysteme-lineare-unabhaengigkeit-basen', 'lag-3-5-austauschsatz-und-dimension'], 'level': 2, 'kind': 'Kurzbeweis',
  'title': 'Abhängig, ohne zu rechnen',
  'statement': r'''Sei $V$ ein reeller Vektorraum und $a,b,c,d,e\in V$. Sechs Vektoren $v_1,\dots,v_6$ seien jeweils Linearkombinationen von $a,b,c,d,e$ (zum Beispiel $v_1 = a+b+c$, $v_2 = 2a+2b+2c-d$, …). Zeigen Sie, dass $v_1,\dots,v_6$ linear abhängig sind.''',
  'hint': r'''In welchem Unterraum liegen alle $v_i$, und welche Dimension hat er höchstens?''',
  'solution': r'''Alle $v_i$ liegen in $U = \langle a,b,c,d,e\rangle$. Nach Kor.~3.41 hat $U$ eine Basis aus höchstens fünf dieser Vektoren, also $\dim U\le5$. Sechs Vektoren in einem höchstens fünfdimensionalen Raum sind linear abhängig (Kor.~3.48 a). Man muss die konkreten Koeffizienten gar nicht ansehen.'''},
 {'id': 'b-1.5-2', 'src': ('bosch', '1.5', 'Aufgabe 2 (AT 296)', 43), 'secs': ['lag-3-3-erzeugendensysteme-lineare-unabhaengigkeit-basen', 'lag-3-8-direkte-summen-summen-und-komplemente'], 'level': 3, 'kind': 'Kurzbeweis',
  'title': 'Unabhängige Familien zusammensetzen',
  'statement': r'''Seien $U,U'\subseteq V$ Unterräume mit $U\cap U' = 0$. Sind $x_1,\dots,x_r\in U$ und $y_1,\dots,y_s\in U'$ jeweils linear unabhängig, dann ist auch $x_1,\dots,x_r,y_1,\dots,y_s$ linear unabhängig. Beweisen Sie das.''',
  'hint': r'''Aus $\sum\lambda_ix_i+\sum\mu_jy_j = 0$ einen Vektor bauen, der in $U$ und in $U'$ liegt.''',
  'solution': r'''Sei $\sum\lambda_ix_i+\sum\mu_jy_j = 0$. Dann ist $w := \sum\lambda_ix_i = -\sum\mu_jy_j$. Links steht ein Element von $U$, rechts eines von $U'$. Also $w\in U\cap U' = 0$. Aus $\sum\lambda_ix_i = 0$ folgt $\lambda_i = 0$, aus $\sum\mu_jy_j = 0$ folgt $\mu_j = 0$.'''},
 {'id': 'b-1.5-5', 'src': ('bosch', '1.5', 'Aufgabe 5', 44), 'secs': ['lag-3-3-erzeugendensysteme-lineare-unabhaengigkeit-basen', 'lag-3-5-austauschsatz-und-dimension'], 'level': 3, 'kind': 'Kurzbeweis',
  'title': 'Dreiecksgestalt erhält Basen',
  'statement': r'''Sei $x_1,\dots,x_n$ eine Basis von $V$ und $y_j = x_j+\sum_{i<j}\alpha_{ij}x_i$ mit beliebigen $\alpha_{ij}\in K$. Zeigen Sie, dass $y_1,\dots,y_n$ eine Basis ist.''',
  'hint': r'''Wegen Kor.~3.48 reicht es, eine der beiden Basiseigenschaften zu zeigen. Erzeugen: Zeige per Induktion, dass $x_j\in\langle y_1,\dots,y_j\rangle$.''',
  'solution': r'''Es sind $n = \dim V$ Vektoren, also reicht „erzeugend“ (Kor.~3.48 d). Induktion über $j$: $x_1 = y_1$. Ist $x_1,\dots,x_{j-1}\in\langle y_1,\dots,y_{j-1}\rangle$, so ist $x_j = y_j-\sum_{i<j}\alpha_{ij}x_i\in\langle y_1,\dots,y_j\rangle$. Also liegen alle $x_j$ im Erzeugnis der $y$'s, und die $x$'s erzeugen $V$.'''},
 # ---------- 3.5 Dimension
 {'id': 'f-1.5-2', 'src': ('fischer', '1.5', 'Aufgabe 2 a, b', 98), 'secs': ['lag-3-5-austauschsatz-und-dimension'], 'level': 1, 'kind': 'Rechnen',
  'title': 'Basen von Lösungsräumen',
  'statement': r'''Geben Sie jeweils eine Basis an:
''' + EA + r'''
\item $\{(x_1,x_2,x_3)\in\R^3\mid x_1 = x_3\}$,
\item $\{(x_1,x_2,x_3,x_4)\in\R^4\mid x_1+3x_2+2x_4 = 0,\ 2x_1+x_2+x_3 = 0\}$.
''' + EE,
  'hint': r'''Nach einigen Variablen auflösen, die übrigen sind frei.''',
  'solution': r'''a) $(x_1,x_2,x_1) = x_1(1,0,1)+x_2(0,1,0)$. Basis $(1,0,1),(0,1,0)$, Dimension $2$.\\
b) Frei sind $x_2,x_4$: $x_1 = -3x_2-2x_4$, $x_3 = -2x_1-x_2 = 5x_2+4x_4$. Also $(x_1,\dots,x_4) = x_2(-3,1,5,0)+x_4(-2,0,4,1)$. Basis $(-3,1,5,0),(-2,0,4,1)$, Dimension $2$.'''},
 {'id': 'b-1.5-8', 'src': ('bosch', '1.5', 'Aufgabe 8 (AT 298)', 44), 'secs': ['lag-3-5-austauschsatz-und-dimension'], 'level': 2, 'kind': 'Rechnen',
  'title': 'Dimension einer Hyperebene',
  'statement': r'''Für feste $\gamma_1,\dots,\gamma_n\in K$ sei $U = \{(\alpha_1,\dots,\alpha_n)\in K^n\mid\sum_i\alpha_i\gamma_i = 0\}$. Zeigen Sie, dass $U$ ein Unterraum ist, und bestimmen Sie $\dim U$.''',
  'hint': r'''$U$ ist der Kern einer linearen Abbildung $K^n\to K$. Fallunterscheidung: alle $\gamma_i = 0$ oder nicht.''',
  'solution': r'''$U = \Kern\varphi$ für $\varphi\colon K^n\to K$, $\alpha\mapsto\sum\alpha_i\gamma_i$, also ein Unterraum.\\
Sind alle $\gamma_i = 0$, so ist $U = K^n$, $\dim U = n$. Sonst ist $\varphi$ surjektiv (ist $\gamma_k\neq0$, so $\varphi(\frac{c}{\gamma_k}e_k) = c$), also $\operatorname{rg}\varphi = 1$ und nach dem Rangsatz $\dim U = n-1$.'''},
 {'id': 'b-1.5-3', 'src': ('bosch', '1.5', 'Aufgabe 3 (AT 297)', 44), 'secs': ['lag-3-5-austauschsatz-und-dimension'], 'level': 2, 'kind': 'Verständnis',
  'title': 'Unendlich viele, je zwei unabhängig',
  'statement': r'''Für welche $n$ gibt es im $\R^n$ eine unendliche Folge $a_1,a_2,\dots$, in der je zwei Vektoren linear unabhängig sind?''',
  'hint': r'''Je zwei unabhängig heißt: keine zwei liegen auf derselben Geraden durch $0$. Wie viele Geraden durch $0$ gibt es im $\R^2$?''',
  'solution': r'''Genau für $n\ge2$. Im $\R^2$ nimmt man $a_k = (1,k)$: Zwei davon sind kein Vielfaches voneinander, weil die erste Koordinate $1$ ist und die zweiten verschieden. Im $\R^n$ mit $n\ge2$ hängt man Nullen an. Für $n = 1$ sind je zwei Vektoren abhängig, für $n = 0$ gibt es nur den Nullvektor.\\
\emph{Merke:} „Je zwei unabhängig“ ist viel schwächer als „die ganze Familie unabhängig“.'''},
 {'id': 'f-1.5-4', 'src': ('fischer', '1.5', 'Aufgabe 4', 98), 'secs': ['lag-3-5-austauschsatz-und-dimension'], 'level': 3, 'kind': 'Kurzbeweis',
  'title': '$\\C$ über $\\R$ und $\\R$ über $\\Q$',
  'statement': r'''Zeigen Sie, dass $\C$ als $\R$-Vektorraum endlich erzeugt ist, $\R$ als $\Q$-Vektorraum aber nicht.''',
  'hint': r'''Für den zweiten Teil abzählen: Was wäre $\R$, wenn es ein endliches Erzeugendensystem über $\Q$ gäbe?''',
  'solution': r'''$\C = \R\cdot1+\R\cdot i$. Wäre $\R = \langle r_1,\dots,r_n\rangle_\Q$, so wäre $\R$ das Bild der surjektiven Abbildung $\Q^n\to\R$, $(q_i)\mapsto\sum q_ir_i$. $\Q^n$ ist abzählbar, also wäre $\R$ abzählbar. Das ist falsch (Analysis/Kapitel 1).'''},
 # ---------- 3.7 Rangsatz
 {'id': 'b-2.1-5', 'src': ('bosch', '2.1', 'Aufgabe 5 (AT 306)', 64), 'secs': ['lag-3-7-der-rangsatz', 'lag-3-8-direkte-summen-summen-und-komplemente'], 'level': 4, 'kind': 'Beweis',
  'title': 'Projektionen: $f^2 = f$',
  'statement': r'''Sei $f\colon V\to V$ linear mit $f\circ f = f$. Zeigen Sie: $\Kern f$ ist ein Komplement von $\Bild f$, also $\Kern f\cap\Bild f = 0$ und $\Kern f+\Bild f = V$.''',
  'hint': r'''Zerlege jedes $v$ als $v = (v-f(v))+f(v)$.''',
  'solution': r'''\emph{Summe:} $v = (v-f(v))+f(v)$. Es ist $f(v-f(v)) = f(v)-f(f(v)) = 0$, also $v-f(v)\in\Kern f$, und $f(v)\in\Bild f$.\\
\emph{Schnitt:} Ist $w\in\Kern f\cap\Bild f$, so $w = f(u)$ und $0 = f(w) = f(f(u)) = f(u) = w$.\\
\emph{Merke:} Das ist das Standardbeispiel für Komplemente: Projektion auf das Bild entlang des Kerns.'''},
 {'id': 'b-2.1-8', 'src': ('bosch', '2.1', 'Aufgabe 8 (AT 307)', 64), 'secs': ['lag-3-7-der-rangsatz'], 'level': 4, 'kind': 'Beweis',
  'title': 'Rang einer Verkettung',
  'statement': r'''Seien $f\colon V_1\to V_2$ und $g\colon V_2\to V_3$ linear, alle Räume endlich-dimensional. Zeigen Sie $\operatorname{rg}f+\operatorname{rg}g\le\operatorname{rg}(g\circ f)+\dim V_2$.''',
  'hint': r'''Rangsatz für $g$ eingeschränkt auf $\Bild f$. Was ist das Bild dieser Einschränkung, und wo liegt ihr Kern?''',
  'solution': r'''Sei $h = g|_{\Bild f}\colon\Bild f\to V_3$. Dann $\Bild h = g(\Bild f) = \Bild(g\circ f)$ und $\Kern h\subseteq\Kern g$. Rangsatz für $h$:
\[ \operatorname{rg}f = \dim\Bild f = \dim\Kern h+\operatorname{rg}(g\circ f)\le\dim\Kern g+\operatorname{rg}(g\circ f). \]
Rangsatz für $g$: $\dim\Kern g = \dim V_2-\operatorname{rg}g$. Einsetzen liefert die Behauptung.'''},
 {'id': 'f-2.2-7', 'src': ('fischer', '2.2', 'Aufgabe 7', 128), 'secs': ['lag-3-7-der-rangsatz'], 'level': 4, 'kind': 'Beweis',
  'title': 'Dimension eines Urbilds',
  'statement': r'''Sei $F\colon V\to W$ linear, $V$ endlich-dimensional, und $U\subseteq W$ ein Unterraum. Zeigen Sie $\dim F^{-1}(U) = \dim(U\cap\Bild F)+\dim\Kern F$.''',
  'hint': r'''Rangsatz für die Einschränkung $F|_{F^{-1}(U)}$.''',
  'solution': r'''$F^{-1}(U)$ ist ein Unterraum (Prop.~3.12). Für $G = F|_{F^{-1}(U)}\colon F^{-1}(U)\to W$ gilt $\Kern G = \Kern F$ (denn $\Kern F\subseteq F^{-1}(U)$) und $\Bild G = U\cap\Bild F$. Der Rangsatz für $G$ liefert die Formel.'''},
 # ---------- 3.8 Summen/Komplemente
 {'id': 'b-1.6-1', 'src': ('bosch', '1.6', 'Aufgabe 1', 48), 'secs': ['lag-3-8-direkte-summen-summen-und-komplemente'], 'level': 2, 'kind': 'Rechnen',
  'title': 'Komplemente bestimmen',
  'statement': r'''Bestimmen Sie jeweils ein Komplement:
''' + EA + r'''
\item $U = \langle(1,2,3),(-2,3,1),(4,1,5)\rangle\subseteq\R^3$,
\item $U = \{x\in\R^4\mid3x_1-2x_2+x_3+2x_4 = 0\}\subseteq\R^4$.
''' + EE,
  'hint': r'''Erst $\dim U$ bestimmen, dann einen Vektor (bzw.\ genug Vektoren) außerhalb von $U$ finden.''',
  'solution': r'''a) $(4,1,5) = 2(1,2,3)-(-2,3,1)$, also $\dim U = 2$. $U$ ist die Ebene $x+y-z = 0$ (beide Erzeuger erfüllen sie). $e_1\notin U$, also ist $\langle e_1\rangle$ ein Komplement ($U\cap\langle e_1\rangle = 0$, $2+1 = 3$).\\
b) $\dim U = 3$ (Rangsatz, die Abbildung nach $\R$ ist surjektiv). $e_3\notin U$ (Wert $1$), also ist $\langle e_3\rangle$ ein Komplement.'''},
 {'id': 'b-1.6-4', 'src': ('bosch', '1.6', 'Aufgabe 4 (AT 300)', 49), 'secs': ['lag-3-8-direkte-summen-summen-und-komplemente'], 'level': 4, 'kind': 'Beweis',
  'title': 'Dimensionsformel für drei Unterräume',
  'statement': r'''Seien $U_1,U_2,U_3\subseteq V$ endlich-dimensionale Unterräume. Zeigen Sie
\[ \dim U_1+\dim U_2+\dim U_3 = \dim(U_1+U_2+U_3)+\dim\bigl((U_1+U_2)\cap U_3\bigr)+\dim(U_1\cap U_2). \]''',
  'hint': r'''Prop.~3.70 zweimal anwenden: einmal auf $U_1,U_2$ und einmal auf $U_1+U_2$ und $U_3$.''',
  'solution': r'''Prop.~3.70 für $U_1+U_2$ und $U_3$: $\dim(U_1+U_2+U_3) = \dim(U_1+U_2)+\dim U_3-\dim((U_1+U_2)\cap U_3)$. Für $U_1,U_2$: $\dim(U_1+U_2) = \dim U_1+\dim U_2-\dim(U_1\cap U_2)$. Einsetzen und umstellen.'''},
 # ---------- 3.9 Quotienten
 {'id': 'b-2.2-1', 'src': ('bosch', '2.2', 'Aufgabe 1', 73), 'secs': ['lag-1-3-aequivalenzrelationen', 'lag-3-9-quotientenvektorraeume'], 'level': 1, 'kind': 'Wahr/Falsch',
  'title': 'Äquivalenzrelation?',
  'statement': r'''Ist $\sim$ eine Äquivalenzrelation? Geben Sie gegebenenfalls die Klassen an.
''' + EA + r'''
\item auf $\R$: $a\sim b\iff|a| = |b|$,
\item auf $\R$: $a\sim b\iff|a-b|<1$,
\item auf $\Z$: $a\sim b\iff p$ teilt $a-b$ (für festes $p\in\Z$).
''' + EE,
  'hint': r'''Bei b) Transitivität mit drei konkreten Zahlen testen.''',
  'solution': r'''a) Ja, die Klassen sind $\{a,-a\}$. b) Nein: $0\sim0{,}6$ und $0{,}6\sim1{,}2$, aber $0\not\sim1{,}2$. c) Ja, die Klassen sind die Restklassen $a+p\Z$ (für $p = 0$ einelementig). Genau das Muster von $v\sim w\iff v-w\in U$.'''},
 {'id': 'b-2.2-8', 'src': ('bosch', '2.2', 'Aufgabe 8 (AT 310)', 74), 'secs': ['lag-3-9-quotientenvektorraeume'], 'level': 4, 'kind': 'Beweis',
  'title': 'Erster Isomorphiesatz',
  'statement': r'''Seien $U,U'\subseteq V$ Unterräume. Zeigen Sie, dass die Abbildung $U\to(U+U')/U'$, $u\mapsto\overline u$, den Kern $U\cap U'$ hat und einen Isomorphismus $U/(U\cap U')\cong(U+U')/U'$ induziert.''',
  'hint': r'''Homomorphiesatz (Satz~3.79). Es fehlen nur Kern und Surjektivität.''',
  'solution': r'''Die Abbildung ist linear (Verkettung von Inklusion und Projektion). \emph{Kern:} $\overline u = 0\iff u\in U'$, also Kern $= U\cap U'$. \emph{Surjektiv:} Jedes Element von $(U+U')/U'$ ist $\overline{u+u'} = \overline u$, da $u'\in U'$. Der Homomorphiesatz liefert den Isomorphismus.\\
\emph{Probe mit Dimensionen:} $\dim U-\dim(U\cap U') = \dim(U+U')-\dim U'$, das ist genau Prop.~3.70.'''},
 # ---------- 3.10 Hom
 {'id': 'b-2.1-7', 'src': ('bosch', '2.1', 'Aufgabe 7', 64), 'secs': ['lag-3-10-homomorphismenraeume'], 'level': 3, 'kind': 'Kurzbeweis',
  'title': 'Dimension von $\\Hom_K(V,W)$',
  'statement': r'''Seien $\dim V = n$ und $\dim W = m$. Bestimmen Sie $\dim\Hom_K(V,W)$.''',
  'hint': r'''Kor.~3.37: Eine lineare Abbildung ist durch die Bilder einer Basis festgelegt, und diese sind frei wählbar.''',
  'solution': r'''Mit einer Basis $v_1,\dots,v_n$ ist $\Hom_K(V,W)\to W^n$, $\varphi\mapsto(\varphi(v_1),\dots,\varphi(v_n))$, linear und nach Kor.~3.37 bijektiv. Also $\Hom_K(V,W)\cong W^n\cong K^{nm}$ und $\dim\Hom_K(V,W) = nm$.'''},
]

# Buchaufgaben, die (fast) einer Blattaufgabe entsprechen: nur Verweis, Lösung erst nach Abgabefrist.
OVERLAP = [
 {'src': ('bosch', '1.5', 'Aufgabe 6', 44), 'sheet': 'lag-a6', 'task': 'A.21'},
 {'src': ('fischer', '1.5', 'Aufgabe 10', 99), 'sheet': 'lag-a6', 'task': 'A.21'},
 {'src': ('bosch', '2.1', 'Aufgabe 2 (AT 303)', 64), 'sheet': 'lag-a7', 'task': 'A.25'},
 {'src': ('fischer', '1.5', 'Aufgabe 7', 98), 'sheet': 'lag-a7', 'task': 'A.28 b'},
 {'src': ('forster', '§4', 'Aufgabe 4 A* (mit Lösung S. 81ff)', 12), 'sheet': 'ana-b7', 'task': 'H5'},
 {'src': ('forster', '§4', 'Aufgabe 4 B (Variante)', 12), 'sheet': 'ana-b7', 'task': 'H5'},
 {'src': ('forster', '§5', 'Aufgabe 5 H', 16), 'sheet': 'ana-b7', 'task': 'P1'},
]


def build(tex2html, add_xrefs):
    h = lambda s: add_xrefs(tex2html(s), 'lag')
    ex = []
    for e in EX:
        b, sec, nr, page = e['src']
        ex.append({'id': e['id'], 'course': 'lag', 'book': b, 'sec': sec, 'nr': nr, 'page': page, 'secs': e['secs'],
                   'level': e['level'], 'kind': e['kind'], 'title': tex2html(e['title']).replace('<p>', '').replace('</p>', ''),
                   'statement': h(e['statement']), 'hint': h(e['hint']), 'solution': h(e['solution'])})
    read = {k: [{'book': b, 'sec': s, 'page': p, 'note': n} for (b, s, p, n) in v] for k, v in READ.items()}
    return {'books': BOOKS, 'read': read, 'ex': ex, 'selftests': SELFTESTS,
            'overlap': [{'book': o['src'][0], 'sec': o['src'][1], 'nr': o['src'][2], 'page': o['src'][3], 'sheet': o['sheet'], 'task': o['task']} for o in OVERLAP]}
