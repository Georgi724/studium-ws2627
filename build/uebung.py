# Wegweiser zu Übungsblättern und Übungsleitern (TeX-Fragmente).
# FORMULIERUNG (verbindlich):
# * Aufgaben aus Übungsblättern ('statement' in SHEETS): EXAKT der Wortlaut des Blattes
#   (inkl. Hinweisen), nichts kürzen oder umformulieren. Nur die Kurz-'title' sind eigene.
# * Unteraufgaben immer als \begin{enumerate}[label=(\alph*)] (Ana) bzw. [label=\alph*)] (LAG),
#   je eine Zeile; längere Formeln abgesetzt mit \[ ... \]. Nichts zusammenquetschen.
# * Eigene Übungsleitern: Formulierung wie auf den Blättern der Professoren
#   („Zeigen Sie, dass …“, „Man bestimme (mit Begründung) …“, „Es sei …“ / „Seien K ein Körper …“).
# ZEITLICHE AUFTEILUNG (verbindlich):
# * Üben läuft in BLÖCKEN, ein Block pro Übungsblatt, von Abgabe zu Abgabe: LAG Mi→Mi, Ana Fr→Fr
#   (neues Blatt erscheint, wenn das alte fällig ist). 'week' bei SHEETS und LADDERS = Vorlesungswoche,
#   in der das Blatt FÄLLIG ist (Blatt N → week N+1).
# * Zu jedem neuen Blatt gehört eine neue Leiter (gleiche 'week'). Sie deckt den GESAMTEN Stoff ab, den
#   das Blatt abdeckt (alle Vorlesungen seit dem vorigen Blatt), nicht nur die Themen der Blattaufgaben.
# * Reihenfolge im Block (app.js buildPath): L1–2 vor der Präsenzübung, dann L3, Abgabe, L4.
#   Nachbereiten der Vorlesungen, die in den Block fallen, wird an der aktuellen Stelle eingeschoben.
# * Testvorbereitung (tests.py) läuft PARALLEL als eigener Pfad mit Coach-Lektionen.
# Level: 1 = direkt Vorlesung, 2 = leicht weitergedacht, 3 = mittel, 4 = Abgabe-Niveau

SHEETS = [
 {'id': 'ana-b5', 'course': 'ana', 'title': 'Blatt 5', 'week': 6,
  'topic': r'''Supremum, Infimum, Vollständigkeit (Kap.~2.3)''',
  'tasks': [
   {'nr''': 'P1''', 'typ': 'Präsenz', 'title': r'''Umkehrung von Satz 2.17''',
    'statement': r'''Zeigen Sie die Umkehrung von Satz~2.17: Es sei $(\K,+,\cdot,\le)$ ein angeordneter Körper. Besitzt jede nach oben beschränkte Teilmenge $M\subseteq\K$ ein eindeutiges Supremum, so gilt auch das Axiom vom Dedekindschen Schnitt.''',
    'needs': r'''Def.~2.14 (Schnitt, Schnittzahl), Def.~2.16 (Supremum).''',
    'approach': r'''Nimm einen beliebigen Schnitt $(A,B)$. Kandidat für die Schnittzahl: $s := \sup A$.
\begin{enumerate}
\item Warum existiert $\sup A$? ($A\neq\emptyset$ und nach oben beschränkt durch \dots?)
\item $A\le s$ folgt direkt aus „obere Schranke“.
\item $s\le B$: Jedes $b\in B$ ist eine obere Schranke von $A$, also \dots{} (Teil (ii) der Supremumsdefinition).
\end{enumerate}''',
    'pitfall': r'''Die Eindeutigkeit der Schnittzahl ist schon Satz~2.15, die musst du nicht nochmal zeigen.'''},
   {'nr''': 'P2''', 'typ': 'Präsenz', 'title': r'''sup und inf bestimmen''',
    'statement': r'''Man bestimme (mit Begründung) das Supremum und das Infimum folgender Mengen in $\R$:
\begin{enumerate}[label=(\alph*)]
\item $\displaystyle A = \Bigl\{\frac1n \Bigm| n\in\N\Bigr\}$.
\item $\displaystyle B = \Bigl\{\frac1n-\frac1m \Bigm| n,m\in\N\Bigr\}$.
\item $\displaystyle C = \Bigl\{\frac{n^2-4n+5}{n^2-4n+6} \Bigm| n\in\N\Bigr\}$
\end{enumerate}''',
    'needs': r'''Def.~2.16, Archimedes (Satz~2.13\,(3): $\frac1n<\varepsilon$).''',
    'approach': r'''Rezept: (1) erste Glieder hinschreiben und raten, (2) Schranke zeigen, (3) Optimalität: Entweder liegt der Kandidat in der Menge (dann ist er sogar Max/Min), oder du findest zu jedem $\varepsilon>0$ ein Element näher als $\varepsilon$.\\
(a) Ein Wert wird angenommen, der andere nur „angestrebt“. (b) Welche Wahl von $n$ bzw.\ $m$ macht $\frac1n-\frac1m$ groß bzw.\ klein? (c) Substituiere $k := (n-2)^2+1$, dann ist der Ausdruck $1-\frac1{k+1}$. Welche Werte nimmt $k$ an?''',
    'pitfall': r'''„$\sup = 1$, weil es gegen $1$ geht“ reicht nicht. Beide Teile der Definition zeigen!'''},
   {'nr''': 'P3''', 'typ': 'Präsenz', 'title': r'''Fixpunkt monotoner Funktionen''',
    'statement': r'''Eine Funktion $f\colon[0,1]\to[0,1]$ heißt monoton wachsend, wenn für alle $x,y\in[0,1]$ mit $x\le y$ auch $f(x)\le f(y)$ gilt. Zeigen Sie, dass jede monoton wachsende Funktion $f\colon[0,1]\to[0,1]$ einen Fixpunkt besitzt, das heißt es existiert ein $x\in[0,1]$ mit $f(x) = x$.

\emph{Hinweis:} Betrachten Sie die Menge $X := \{x\in[0,1]\mid x\le f(x)\}$.''',
    'needs': r'''Existenz von Suprema (Satz~2.17), Monotonie.''',
    'approach': r'''\begin{enumerate}
\item $X\neq\emptyset$ (welches Element liegt sicher drin?), also existiert $s := \sup X\in[0,1]$.
\item $s\le f(s)$: Für $x\in X$ ist $x\le f(x)\le f(s)$, also ist $f(s)$ obere Schranke von $X$.
\item $f(s)\le s$: Wende $f$ auf $s\le f(s)$ an. Was folgt über $f(s)$ und $X$?
\end{enumerate}''',
    'pitfall': r'''Begründe bei 2., warum $f(x)\le f(s)$ gilt. Dafür brauchst du $x\le s$.'''},
   {'nr''': 'H4''', 'typ': 'Haus', 'title': r'''Beweisen oder widerlegen''',
    'statement': r'''Beweisen oder widerlegen Sie die folgenden Aussagen:
\begin{enumerate}[label=(\alph*)]
\item Jede nach oben beschränkte Teilmenge von $\R$ besitzt ein Maximum.
\item Es sei $A\subseteq\R$ eine nach oben und unten beschränkte Menge. Dann gilt $\sup(-A) = -\inf(A)$ und $\inf(-A) = -\sup(A)$.
\item Es seien $A$ und $B$ zwei nach oben beschränkte nicht leere Teilmengen von $\R$. Dann gilt
\[ \sup(A\cup B) = \max(\sup(A),\sup(B)). \]
\item Es sei $A\subseteq\R$ eine nach oben und unten beschränkte Menge und $x\in\R$. Dann gilt $\sup(A+x) = \sup(A)+x$ und $\inf(A+x) = \inf(A)+x$.
\item Es gibt eine kleinste reelle positive Zahl, das heißt es existiert ein $0<x\in\R$ mit $y\ge x$ für alle $0<y\in\R$.
\end{enumerate}''',
    'needs': r'''Def.~2.16, Gegenbeispiele aus Aufgabe 2.''',
    'approach': r'''Erst entscheiden: wahr oder falsch? Bei „falsch“ reicht \emph{ein} Gegenbeispiel.\\
(a) Gibt es in Aufgabe 2 eine Menge ohne Maximum? (b) Multiplikation mit $-1$ dreht $\le$ um. (c) Zwei Richtungen: $\max(\dots)$ ist obere Schranke; jede obere Schranke von $A\cup B$ ist eine von $A$ und von $B$. (d) $a\le s\iff a+x\le s+x$. (e) Was ist mit $\frac x2$?''',
    'pitfall': r'''Bei (c) „nicht leer“ beachten und prüfen, wo du es benutzt.'''},
   {'nr''': 'H5''', 'typ': 'Haus', 'title': r'''$\Q$ ist nicht vollständig''',
    'statement': r'''Widerlegen Sie die folgende Aussage:

Jede nach oben beschränkte nicht leere Teilmenge $A\subseteq\Q$ besitzt ein Supremum in $\Q$.''',
    'needs': r'''$\sqrt2$-Schnitt aus der Vorlesung (17./20.11.).''',
    'approach': r'''$A := \{q\in\Q\mid q^2<2\}$. Ein Supremum $s\in\Q$ führt mit $u = \frac{2s+2}{s+2}$ zum Widerspruch: Ist $s^2<2$, gibt es ein größeres Element in $A$; ist $s^2>2$, eine kleinere obere Schranke.''',
    'pitfall': r'''Dass $s^2 = 2$ in $\Q$ unmöglich ist, kurz begründen (irrational).'''},
  ]},
 {'id': 'ana-b6', 'course': 'ana', 'title': 'Blatt 6', 'week': 7,
  'topic': r'''Folgen und Konvergenz (Kap.~3.1)''',
  'tasks': [
   {'nr': 'P1', 'typ': 'Präsenz', 'title': r'''Konvergenz entscheiden''',
    'statement': r'''Entscheiden Sie (mit Begründung), ob die unten stehenden Folgen konvergieren und bestimmen Sie gegebenenfalls deren Grenzwert:
\begin{enumerate}[label=(\alph*)]
\item $a_n = \sqrt{n+1}-\sqrt n$,
\item $b_n = \dfrac{\sqrt[3]{n^2}\,\sin(n!)}{n+1}$,
\item $c_n = \dfrac{(-2)^n+3^n}{(-2)^{n+1}+3^{n+1}}$.
\end{enumerate}''',
    'needs': r'''Def.~3.3, Satz~3.6/3.7, $|\sin x|\le1$, Archimedes.''',
    'approach': r'''(a) Mit $\sqrt{n+1}+\sqrt n$ erweitern, dann $\le\frac1{\sqrt n}$.\\
(b) $|\sin(n!)|\le1$ abschätzen: $|b_n|\le\frac{n^{2/3}}{n}= n^{-1/3}$. Für $n^{-1/3}<\varepsilon$ braucht man $n>\varepsilon^{-3}$.\\
(c) Zähler und Nenner durch $3^{n+1}$ teilen, dann kommt $(-\frac23)^n$ vor. Wogegen geht das?''',
    'pitfall': r'''Bei (b) gibt es keinen Grenzwertsatz für $\sin(n!)$: Das geht nur über die Abschätzung (Nullfolge mal beschränkt).'''},
   {'nr': 'P2', 'typ': 'Präsenz', 'title': r'''Drei Charakterisierungen des Supremums''',
    'statement': r'''Es sei $M\subseteq\R$ eine nach oben beschränkte Menge. Zeigen Sie die Äquivalenz der folgenden Aussagen:
\begin{enumerate}[label=(\alph*)]
\item $s = \sup(M)$.
\item $s$ ist eine obere Schranke von $M$ und zu jedem $\epsilon>0$ existiert ein $x\in M$ mit $s-x<\epsilon$.
\item $s$ ist eine obere Schranke von $M$ und es existiert eine Folge $(x_n)_{n\in\N}$ in $M$ mit $\lim_{n\to+\infty}x_n = s$.
\end{enumerate}''',
    'needs': r'''Def.~2.16, Def.~3.3.''',
    'approach': r'''Ringschluss (a)$\Rightarrow$(b)$\Rightarrow$(c)$\Rightarrow$(a).\\
(a)$\Rightarrow$(b): $s-\varepsilon$ ist keine obere Schranke. (b)$\Rightarrow$(c): Wähle zu $\varepsilon = \frac1n$ ein $x_n$. (c)$\Rightarrow$(a): Wäre $t<s$ eine obere Schranke, dann liegen ab einem $n_0$ alle $x_n$ in $(t,\,2s-t)$. Widerspruch.''',
    'pitfall': r'''Bei (b)$\Rightarrow$(c) die Folge wirklich angeben (Auswahl für jedes $n$), nicht nur „es gibt Elemente nah an $s$“.'''},
   {'nr': 'P3', 'typ': 'Präsenz', 'title': r'''Konvergenz über Majorante''',
    'statement': r'''Es sei $(a_n)_{n\in\N}$ eine beliebige Folge in $\R$. Zeigen Sie, dass die Folge $(a_n)_{n\in\N}$ genau dann gegen $a\in\R$ konvergiert, wenn eine Nullfolge $(b_n)_{n\in\N}$ in $\R_{\geqslant0}$ existiert mit
\[ |a_n-a|\leqslant b_n, \]
für alle $n\in\N$.''',
    'needs': r'''Def.~3.3.''',
    'approach': r'''„$\Rightarrow$“: Es gibt eine ganz naheliegende Wahl für $b_n$. „$\Leftarrow$“: Zu $\varepsilon$ das $n_0$ der Nullfolge nehmen.''',
    'pitfall': r'''Dieses Kriterium ist das Werkzeug für H4/H6: Man schätzt $|a_n-a|$ gegen etwas Bekanntes ab.'''},
   {'nr': 'H4', 'typ': 'Haus', 'title': r'''Konvergenz entscheiden''',
    'statement': r'''Entscheiden Sie (mit Begründung), ob die unten stehenden Folgen konvergieren und bestimmen Sie gegebenenfalls deren Grenzwert:
\begin{enumerate}[label=(\alph*)]
\item $a_n = \dfrac{(-1)^n}{n}$,
\item $b_n = \dfrac{n^4-99n^3+1027}{(n^2+7)(n^2+42)}$,
\item $c_n = 2^{-n}+(-1)^n$,
\item $d_n = \dfrac{4n^3+7n^2-5}{3n^3+n^2+6n+1}$.
\end{enumerate}''',
    'needs': r'''Satz~3.5–3.7, $q^n\to0$ für $|q|<1$, P3.''',
    'approach': r'''(a) Betrag $\le\frac1n$ (P3). (b), (d) Durch die höchste Potenz kürzen (bei (b) den Nenner ausmultiplizieren: Grad 4). (c) Widerspruch: Konvergierte $c_n$, dann auch $c_n-2^{-n} = (-1)^n$ (Satz~3.6).''',
    'pitfall': r'''Bei (c) reicht nicht „$(-1)^n$ divergiert, also divergiert die Summe“. Die Summe zweier divergenter Folgen kann konvergieren! Das Argument muss über $c_n-2^{-n}$ laufen.'''},
   {'nr': 'H5', 'typ': 'Haus', 'title': r'''Betrag einer konvergenten Folge''',
    'statement': r'''Sei $(x_n)$ eine konvergente Folge mit Grenzwert $a$. Beweisen Sie, dass $\lim_{n\to+\infty}|x_n| = |a|$.''',
    'needs': r'''Umgekehrte Dreiecksungleichung (Kor.~2.11).''',
    'approach': r'''$\bigl||x_n|-|a|\bigr|\le|x_n-a|$, dann direkt Def.~3.3 (oder P3).''',
    'pitfall': r'''Die Umkehrung gilt nicht. Falls du sie erwähnst: Gegenbeispiel $(-1)^n$.'''},
   {'nr': 'H6', 'typ': 'Haus', 'title': r'''Wurzel einer konvergenten Folge''',
    'statement': r'''Es sei $(a_n)_{n\in\N}$ eine Folge nichtnegativer reeller Zahlen, d.h. $a_n\in\R_{\geqslant0}$, mit $\lim_{n\to+\infty}a_n = a$. Zeigen Sie, dass dann auch die Folge $(\sqrt{a_n})_{n\in\N}$ konvergiert mit $\lim_{n\to+\infty}\sqrt{a_n} = \sqrt a$.''',
    'needs': r'''Satz~2.20 (Wurzel), Lemma~2.21 (Monotonie).''',
    'approach': r'''Zwei Fälle.\\
$a>0$: $|\sqrt{a_n}-\sqrt a| = \frac{|a_n-a|}{\sqrt{a_n}+\sqrt a}\le\frac{|a_n-a|}{\sqrt a}$.\\
$a = 0$: $\sqrt{a_n}<\varepsilon\iff a_n<\varepsilon^2$ (Lemma~2.21). Also $n_0$ zu $\varepsilon^2$ wählen.''',
    'pitfall': r'''Erst begründen, dass $a\ge0$ ist (Widerspruch mit $\varepsilon = -\frac a2$), sonst ist $\sqrt a$ nicht definiert. Und im Fall $a = 0$ funktioniert der Bruch-Trick nicht (Division durch $0$).'''},
  ]},
 {'id': 'lag-a6', 'course': 'lag', 'title': 'Abgabe 6', 'week': 7,
  'topic': r'''Basen, Dimension, universelle Eigenschaft''',
  'tasks': [
   {'nr': 'A.21', 'typ': 'Abgabe', 'title': r'''Zählen über $\F_p$''',
    'statement': r'''Seien $K$ ein Körper und $V$ ein $K$-Vektorraum.

Sei $p$ eine Primzahl und $n\ge0$ eine ganze Zahl.
\begin{enumerate}[label=\alph*)]
\item Sei $V$ ein $\F_p$-Vektorraum mit einer Basis $v_1,\dots,v_n$. Wie viele Elemente hat $V$?
\item Wie viele Basen hat $(\F_p)^n$?
\end{enumerate}''',
    'needs': r'''Eindeutige Darstellung bzgl.\ einer Basis, Kor.~3.48, Lemma~3.38.''',
    'approach': r'''(a) Jedes $v$ ist eindeutig $\sum\lambda_iv_i$ mit $\lambda_i\in\F_p$. Wie viele Koeffizienten-Tupel gibt es?\\
(b) Baue eine Basis Vektor für Vektor: $v_1\neq0$; $v_k$ darf nicht in $\langle v_1,\dots,v_{k-1}\rangle$ liegen. Wie viele Elemente hat dieser Spann (nach (a))? Am Ende alle Möglichkeiten multiplizieren.''',
    'pitfall': r'''Basen sind bei uns \emph{Familien}, also geordnet. Schreib dazu, ob du geordnet zählst. Ungeordnet: durch $n!$ teilen. Und zeige, dass $n$ linear unabhängige Vektoren automatisch eine Basis sind (Kor.~3.48\,c)).'''},
   {'nr': 'A.22', 'typ': 'Abgabe', 'title': r'''Basen konkret''',
    'statement': r'''Seien $K$ ein Körper und $V$ ein $K$-Vektorraum.

\begin{enumerate}[label=\alph*)]
\item Geben Sie eine Basis des von den Vektoren
\[ \begin{pmatrix}1\\0\\1\\0\end{pmatrix},\ \begin{pmatrix}2\\0\\0\\1\end{pmatrix},\ \begin{pmatrix}0\\0\\2\\-1\end{pmatrix},\ \begin{pmatrix}4\\0\\0\\2\end{pmatrix} \]
aufgespannten Untervektorraums von $\R^4$ an.
\item Geben Sie eine Basis des durch die Gleichung
\[ 3x+3y = 0 \]
beschrieben Unterraums von $(\F_7)^2$ an.
\end{enumerate}''',
    'needs': r'''Basisauswahlsatz (Kor.~3.41), Rechnen in $\F_7$.''',
    'approach': r'''(a) Suche Beziehungen zwischen den Vektoren: Vergleiche den 4. mit dem 2., den 3. mit einer Kombination aus 1. und 2. Was bleibt übrig? Dann lineare Unabhängigkeit des Rests zeigen.\\
(b) $3$ ist in $\F_7$ invertierbar. Was bleibt von der Gleichung? Ein Parameter, also wie viele Basisvektoren?''',
    'pitfall': r'''Bei (b) alles modulo $7$ schreiben, z.\,B.\ $-1 = 6$. Und zeigen, dass dein Vektor den Unterraum wirklich \emph{erzeugt}.'''},
   {'nr': 'A.23', 'typ': 'Abgabe', 'title': r'''Universelle Eigenschaft $\Rightarrow$ Basis''',
    'statement': r'''Seien $K$ ein Körper und $V$ ein $K$-Vektorraum.

Sei $I$ eine Menge und $(v_i)_{i\in I}$ eine Familie in $V$, die folgende universelle Eigenschaft erfüllt: Für jeden $K$-Vektorraum $W$ ist die Abbildung
\[ \Hom_K(V,W)\to W^I,\ \varphi\mapsto(\varphi(v_i))_{i\in I} \]
eine Bijektion, d.h. ist $(w_i)_{i\in I}$ eine Familie in $W$, so gibt es genau eine $K$-lineare Abbildung $\varphi\colon V\to W$ mit $\varphi(v_i) = w_i$ für alle $i\in I$. Zeigen Sie, dass $(v_i)_{i\in I}$ eine Basis von $V$ ist.''',
    'needs': r'''Universelle Eigenschaft von $K^{(I)}$ (Prop.~3.32), Kor.~3.36/3.37.''',
    'approach': r'''Vergleiche mit $K^{(I)}$. Die Eigenschaft für $(v_i)$ liefert $\varphi\colon V\to K^{(I)}$ mit $v_i\mapsto e_i$. Die von $K^{(I)}$ liefert $\psi\colon K^{(I)}\to V$ mit $e_i\mapsto v_i$.\\
Zeige $\psi\circ\varphi = \id_V$: Beide bilden $v_i\mapsto v_i$ ab, und hier hilft die \emph{Eindeutigkeit} (mit $W = V$). Genauso $\varphi\circ\psi = \id$. Also ist $\psi$ ein Isomorphismus, der die Standardbasis auf $(v_i)$ schickt.''',
    'pitfall': r'''Die Eindeutigkeit ist der eigentliche Kern. Ohne sie bekommt man nur die Existenz, und das reicht nicht.'''},
   {'nr': 'A.24', 'typ': 'Abgabe', 'title': r'''$K^{\N}$ ist größer als $K^{(\N)}$''',
    'statement': r'''Seien $K$ ein Körper und $V$ ein $K$-Vektorraum.

Sei $(e_i)_{i\in\N}$ die Standardbasis von $K^{(\N)}$.
\begin{enumerate}[label=\alph*)]
\item Geben Sie ein Element $v_1\in K^{\N}\setminus K^{(\N)}$ an.
\item Geben Sie unendlich viele weitere Elemente $v_2,v_3,\dots\in K^{\N}\setminus K^{(\N)}$ an so, dass die Familie $((e_i)_{i\in\N},(v_i)_{i\in\N})$ linear unabhängig in $K^{\N}$ ist.
\end{enumerate}''',
    'needs': r'''Def.\ von $K^{(\N)}$ (fast alle Einträge $0$), lineare Unabhängigkeit = jede \emph{endliche} Teilfamilie.''',
    'approach': r'''(a) Eine Folge mit unendlich vielen Einträgen $\neq0$.\\
(b) Idee: paarweise disjunkte \emph{unendliche} Indexmengen $A_1,A_2,\dots\subseteq\N$ (z.\,B.\ über Zweierpotenzen: $A_k = \{2^{k}(2m+1)\mid m\ge0\}$). $v_k$ ist $1$ auf $A_k$ und $0$ sonst. In einer endlichen Linearkombination können die $e_i$ nur endlich viele Stellen ändern. Auf dem Rest von $A_k$ steht noch $\lambda_k$.''',
    'pitfall': r'''Lineare Unabhängigkeit einer unendlichen Familie heißt: Jede \emph{endliche} Linearkombination $= 0$ ist trivial. Unendliche Summen gibt es hier nicht.'''},
  ]},
 {'id': 'lag-p6', 'course': 'lag', 'title': 'Präsenz 6', 'week': 7,
  'topic': r'''EZS, lineare Unabhängigkeit, lineare Abbildungen''',
  'tasks': [
   {'nr': 'P.18', 'typ': 'Präsenz', 'title': r'''Familien im $\R^3$''',
    'statement': r'''Sei $K$ ein Körper. Seien $V$ und $W$ zwei $K$-Vektorräume.

Im $\R^3$ betrachten wir die Vektoren
\[ v_1 = \begin{pmatrix}1\\1\\0\end{pmatrix},\ v_2 = \begin{pmatrix}1\\0\\1\end{pmatrix},\ v_3 = \begin{pmatrix}0\\1\\1\end{pmatrix},\ w_1 = \begin{pmatrix}2\\1\\0\end{pmatrix},\ w_2 = \begin{pmatrix}2\\2\\0\end{pmatrix},\ w_3 = \begin{pmatrix}1\\2\\3\end{pmatrix},\ w_4 = \begin{pmatrix}3\\3\\3\end{pmatrix}. \]
Sind die Familien $(v_1,v_2,v_3)$ und $(w_1,w_2,w_3,w_4)$ linear unabhängig? Sind sie Erzeugendensysteme? Geben Sie jeweils möglichst einfache Argumente an.''',
    'needs': r'''Kor.~3.48 ($\dim\R^3 = 3$).''',
    'approach': r'''$(v_i)$: Lineare Unabhängigkeit direkt nachrechnen, dann Kor.~3.48\,c), also auch EZS. $(w_i)$: vier Vektoren in $\R^3$ sind sofort linear abhängig. Für EZS zeigen, dass $e_1,e_2,e_3$ im Spann liegen ($w_2-w_1$ ist ein guter Start).''',
    'pitfall': r'''„Möglichst einfache Argumente“: Dimensionsargumente statt langer Gleichungssysteme.'''},
   {'nr': 'P.19', 'typ': 'Präsenz', 'title': r'''Bilder unter $\varphi\colon\C^2\to\C$''',
    'statement': r'''Sei $K$ ein Körper. Seien $V$ und $W$ zwei $K$-Vektorräume.

Seien $e_1,e_2$ die Standardbasisvektoren von $\C^2$. Wir betrachten die lineare Abbildung $\varphi\colon\C^2\to\C$ mit $\varphi(e_1) = 6+i$ und $\varphi(e_2) = 1-i$. Bestimmen Sie die Bilder von
\[ \begin{pmatrix}1\\3\end{pmatrix},\ \begin{pmatrix}i\\-i\end{pmatrix}. \]''',
    'needs': r'''Linearität (über $\C$!).''',
    'approach': r'''$(1,3)^T = e_1+3e_2$ und $(i,-i)^T = ie_1-ie_2$. Einsetzen und mit $i^2 = -1$ ausrechnen.''',
    'pitfall': r'''Skalare sind hier komplex: $\varphi(ie_1) = i\varphi(e_1)$.'''},
   {'nr': 'P.20', 'typ': 'Präsenz', 'title': r'''Wahr oder falsch''',
    'statement': r'''Sei $K$ ein Körper. Seien $V$ und $W$ zwei $K$-Vektorräume.

Seien $I$ eine Menge, $(v_i)_{i\in I}$ eine Familie in $V$ und $\varphi\colon V\to W$ eine lineare Abbildung. Sind folgende Aussagen wahr?
\begin{enumerate}[label=\alph*)]
\item Ist $(\varphi(v_i))_{i\in I}$ ein Erzeugendensystem, so ist $\varphi$ surjektiv.
\item Ist $(\varphi(v_i))_{i\in I}$ linear unabhängig, so ist $\varphi$ injektiv.
\item Ist $(v_i)_{i\in I}$ eine Basis und $(\varphi(v_i))_{i\in I}$ linear unabhängig, so ist $\varphi$ injektiv.
\end{enumerate}''',
    'needs': r'''$\Bild\varphi$, $\Kern\varphi$, Kor.~3.37.''',
    'approach': r'''(a) Was ist $\langle\varphi(v_i)\rangle$ im Vergleich zu $\Bild\varphi$? (b) Gegenbeispiel mit einer Familie, die $V$ nicht erzeugt (z.\,B.\ eine Projektion $K^2\to K$). (c) Ein Element im Kern als Linearkombination der Basis schreiben.''',
    'pitfall': r'''Bei (b) muss das Gegenbeispiel ganz konkret sein: $V$, $W$, $\varphi$ und $(v_i)$ angeben.'''},
   {'nr': 'P.21', 'typ': 'Präsenz', 'title': r'''Basis $\iff$ minimales EZS''',
    'statement': r'''Sei $K$ ein Körper. Seien $V$ und $W$ zwei $K$-Vektorräume.

Zeigen Sie, dass jede Basis ein minimales Erzeugendensystem ist und, dass jedes minimale Erzeugendensystem eine Basis ist.''',
    'needs': r'''Lemma~3.38, Prop.~3.39.''',
    'approach': r'''„$\Rightarrow$“: Würde man ein $v_j$ weglassen und hätte noch ein EZS, dann wäre $v_j$ Linearkombination der anderen (Lemma~3.38\,b)). „$\Leftarrow$“: Wäre ein minimales EZS linear abhängig, kann man einen Vektor durch die anderen ausdrücken und weglassen.''',
    'pitfall': r'''Das ist genau Prop.~3.39 (a)$\Leftrightarrow$(c). Wenn ihr die schon habt, ist es nur eine Anwendung.'''},
  ]},
 {'id': 'ana-b7', 'course': 'ana', 'title': 'Blatt 7', 'week': 8,
  'topic': r'''Teilfolgen, Häufungswerte, rekursive Folgen, limsup/liminf''',
  'tasks': [
   {'nr': 'P1', 'typ': 'Präsenz', 'title': r'''Drei Teilfolgen''',
    'statement': r'''Es sei $(x_n)_{n\in\N}$ eine Folge reeller Zahlen. Zeigen Sie, dass $(x_n)_{n\in\N}$ genau dann konvergiert, wenn die drei Teilfolgen
\[ (x_{2n})_{n\in\N}\qquad(x_{2n-1})_{n\in\N}\qquad(x_{5n})_{n\in\N} \]
konvergieren.

Kann man in obiger Aussage die Teilfolge $(x_{5n})_{n\in\N}$ durch die Teilfolge $(x_{6n})_{n\in\N}$ ersetzen?''',
    'needs': r'''Teilfolgen (Def.~3.15), Satz~3.17, Eindeutigkeit des Grenzwerts.''',
    'approach': r'''Die Teilfolge $(x_{5n})$ enthält unendlich viele gerade \emph{und} unendlich viele ungerade Indizes. Damit müssen die Grenzwerte von $(x_{2n})$ und $(x_{2n-1})$ übereinstimmen. Bei $(x_{6n})$: Gibt es auch ungerade Indizes darin?''',
    'pitfall': r'''Konvergieren gerade und ungerade Teilfolge, heißt das noch nicht, dass die Folge konvergiert. Erst gleiche Grenzwerte reichen.'''},
   {'nr': 'P2', 'typ': 'Präsenz', 'title': r'''Häufungswerte bestimmen''',
    'statement': r'''Bestimmen Sie die Häufungswerte der folgenden Folgen:
\begin{enumerate}[label=(\alph*)]
\item \[ a_n = \begin{cases}\frac1{2^k} & \text{falls } n = 2k-1\\[2pt] \frac{2^k-1}{2^k} & \text{falls } n = 2k.\end{cases} \]
\item \[ a_n = \frac12,\frac13,\frac23,\frac14,\frac24,\frac34,\dots,\frac1k,\frac2k,\dots\frac{k-1}k,\frac1{k+1},\dots . \]
\end{enumerate}''',
    'needs': r'''Def.~3.16, Satz~3.17, Beweis zu Bsp.~(2) vom 04.12. ($\Q$ dicht).''',
    'approach': r'''(a) Ungerade und gerade Indizes getrennt. (b) Welche Zahlen kommen vor? Alle rationalen Zahlen in $(0,1)$, und zwar jede unendlich oft.''',
    'pitfall': r'''Bei (b) sind auch $0$ und $1$ Häufungswerte, obwohl sie nie angenommen werden.'''},
   {'nr': 'P3', 'typ': 'Präsenz', 'title': r'''Heron für $k$-te Wurzeln''',
    'statement': r'''Sei $a\in\R$, $a>0$ und $k\in\N$, $k\geqslant2$. Sei $x_0\in\R$, $x_0>0$. Die Folge $(x_n)$ sei durch
\[ x_{n+1} = \frac1k\Bigl((k-1)x_n+\frac a{x_n^{k-1}}\Bigr),\quad n\in\N_0 \]
gegeben. Beweisen Sie, dass die Folge $(x_n)$ konvergent ist und bestimmen Sie ihren Grenzwert.

\emph{Hinweis:} Zeigen Sie, dass die Folge für $n\geqslant1$ monoton fallend ist.''',
    'needs': r'''Monotone, beschränkte Folgen konvergieren; Bernoulli-Ungleichung; Heron-Verfahren (Di 01.12.).''',
    'approach': r'''Erst $x_n^k\ge a$ für $n\ge1$ zeigen (Bernoulli), daraus $x_{n+1}\le x_n$. Grenzwert $x$ erfüllt $x = \frac1k((k-1)x+a/x^{k-1})$.''',
    'pitfall': r'''Vor dem Einsetzen in die Grenzwertgleichung zeigen, dass der Grenzwert $>0$ ist.'''},
   {'nr': 'H4', 'typ': 'Abgabe', 'title': r'''Konvergenz über Häufungspunkte''',
    'statement': r'''Zeigen Sie, dass eine Folge reeller Zahlen genau dann konvergiert, wenn sie beschränkt ist und genau einen Häufungspunkt besitzt.

Zeigen Sie durch Angabe eines Gegenbeispiel, dass auf die Beschränktheit nicht verzichtet werden kann.''',
    'needs': r'''Def.~3.16, Satz~3.17, Def.~3.18, Satz~3.19\,(4), konvergente Folgen sind beschränkt.''',
    'approach': r'''„$\Rightarrow$“: Beschränktheit kennst du; jede Teilfolge hat denselben Grenzwert. „$\Leftarrow$“: Bei beschränkten Folgen sind $\limsup$ und $\liminf$ reelle Häufungswerte (Satz~3.19\,(4)). Was folgt, wenn es nur einen gibt? Dann $\varepsilon$-Argument mit $b_n$ und $c_n$. Gegenbeispiel: eine Folge, die auf jeder zweiten Stelle nach $\infty$ läuft.''',
    'pitfall': r'''Satz~3.19\,(4) gilt nur für $\limsup a_n\in\R$. Deshalb braucht man die Beschränktheit. Beim Gegenbeispiel prüfen, dass es wirklich \emph{genau einen} Häufungspunkt hat ($\infty$ zählt nicht, Häufungswerte liegen in $\R$).'''},
   {'nr': 'H5', 'typ': 'Abgabe', 'title': r'''Mittelwert-Rekursion''',
    'statement': r'''Es seien $a,b\in\R$ reelle Zahlen. Die Folge $(a_n)_{n\in\N_0}$ sei wie folgt definiert:
\[ a_0 := a\qquad a_1 := b\qquad a_n := \frac12(a_{n-1}+a_{n-2}),\quad n\geqslant2. \]
Zeigen Sie, dass die Folge $(a_n)_{n\in\N}$ konvergiert und bestimmen Sie Ihren Grenzwert.

\emph{Hinweis:} Finden Sie eine geschlossene Formel für $a_n-a_{n-1}$.''',
    'needs': r'''Vollständige Induktion, geometrische Summe, Grenzwertsätze (Sätze~3.6, 3.7).''',
    'approach': r'''$a_n-a_{n-1} = -\frac12(a_{n-1}-a_{n-2})$. Daraus $a_n-a_{n-1} = (-\frac12)^{n-1}(b-a)$. Dann $a_n = a+\sum_{j=1}^n(a_j-a_{j-1})$ als geometrische Summe schreiben und $n\to\infty$.''',
    'pitfall': r'''Die Formel für $a_n-a_{n-1}$ per Induktion beweisen, nicht nur an den ersten Gliedern ablesen. Zur Kontrolle: Der Grenzwert ist $\frac{a+2b}3$.'''},
   {'nr': 'H6', 'typ': 'Abgabe', 'title': r'''$\liminf$ und $\limsup$ berechnen''',
    'statement': r'''Bestimmen Sie $\liminf\limits_{n\to+\infty}x_n$ und $\limsup\limits_{n\to+\infty}x_n$ für die folgenden Folgen
\begin{enumerate}[label=(\alph*)]
\item \[ x_n := \frac n{1+n}\cos\Bigl(\frac{2\pi n}3\Bigr), \]
\item \[ x_n := \frac{n^2(-1)^n}{1+n^2}+\sin\Bigl(\frac{\pi n}4\Bigr), \]
\item \[ x_n := \sqrt[n]{1+2^{(-1)^nn}}. \]
\end{enumerate}''',
    'needs': r'''Def.~3.18, Satz~3.19\,(4) (größter/kleinster Häufungswert), Satz~3.17.''',
    'approach': r'''Periodische Anteile: Restklassen von $n$ (mod $3$ bzw.\ mod $8$) getrennt betrachten. Auf jeder Restklasse konvergiert die Teilfolge. Die Grenzwerte sind die Häufungswerte, größter = $\limsup$, kleinster = $\liminf$. (c): gerade und ungerade $n$ trennen.''',
    'pitfall': r'''Zeigen, dass es \emph{keine weiteren} Häufungswerte gibt: Die Restklassen überdecken alle $n$. Bei (c) für gerade $n$: $\sqrt[n]{1+2^n}$ zwischen $2$ und $\sqrt[n]2\cdot2$ einschachteln.'''},
  ]},

 {'id': 'lag-a7', 'course': 'lag', 'title': 'Abgabe 7', 'week': 8,
  'topic': r'''Lineare Abbildungen auf Basen, Rangsatz, Ketten von Unterräumen''',
  'tasks': [
   {'nr': 'A.25', 'typ': 'Abgabe', 'title': r'''Lineare Fortsetzung''',
    'statement': r'''Seien $K$ ein Körper und $V$ ein $K$-Vektorraum.

Wir betrachten die Vektoren
\[ v_1 = \begin{pmatrix}1\\2\\3\end{pmatrix},\quad v_2 = \begin{pmatrix}1\\0\\1\end{pmatrix},\quad v_3 = \begin{pmatrix}2\\2\\4\end{pmatrix} \]
im $\R^3$. Seien $e_1,e_2,e_3,e_4$ die Standardbasisvektoren von $\R^4$.
\begin{enumerate}[label=\alph*)]
\item Gibt es eine lineare Abbildung $\varphi\colon\R^3\to\R^4$ mit $\varphi(v_1) = e_1$, $\varphi(v_2) = e_2$?
\item Gibt es eine lineare Abbildung $\varphi\colon\R^3\to\R^4$ mit $\varphi(v_1) = e_1$, $\varphi(v_2) = e_2$, $\varphi(v_3) = e_3$?
\end{enumerate}''',
    'needs': r'''Lineare Abbildungen sind durch Werte auf einer Basis festgelegt (freier Vektorraum, Abschnitt 3.4), Basisergänzung (Kor.~3.48/3.58).''',
    'approach': r'''Schau, wie $v_3$ mit $v_1,v_2$ zusammenhängt. (a): $v_1,v_2$ zu einer Basis ergänzen und den dritten Wert frei wählen. (b): Was muss $\varphi(v_3)$ wegen Linearität sein?''',
    'pitfall': r'''Bei (a) erst zeigen, dass $(v_1,v_2)$ linear unabhängig ist. Sonst darf man die Werte nicht frei vorgeben.'''},
   {'nr': 'A.26', 'typ': 'Abgabe', 'title': r'''Eindeutige Abhängigkeit''',
    'statement': r'''Seien $K$ ein Körper und $V$ ein $K$-Vektorraum.

Seien $n\in\N$ und $v_1,\dots,v_n\in V$ mit $\dim_K(\langle v_1,\dots,v_n\rangle_K) = n-1$. Es gibt also eine nicht-triviale Linearkombination
\[ \sum_{i=1}^n\lambda_iv_i = 0. \]
Zeigen Sie, dass es für jede weitere Linearkombination
\[ \sum_{i=1}^n\mu_iv_i = 0 \]
ein $c\in K$ gibt so, dass für alle $i = 1,\dots,n$ gilt $\mu_i = c\lambda_i$.''',
    'needs': r'''Rangsatz (Satz~3.61), Kor.~3.48.''',
    'approach': r'''Betrachte $\varphi\colon K^n\to V$, $(\alpha_i)\mapsto\sum\alpha_iv_i$. Bild und Kern bestimmen: $\dim\Bild\varphi = n-1$, also $\dim\Kern\varphi = 1$. $(\lambda_i)$ und $(\mu_i)$ liegen im Kern.''',
    'pitfall': r'''$(\lambda_i)\neq0$ benutzen: Erst damit ist $(\lambda_i)$ eine Basis des eindimensionalen Kerns. $\mu = 0$ ist mit $c = 0$ abgedeckt.'''},
   {'nr': 'A.27', 'typ': 'Abgabe', 'title': r'''Isomorphismen über $\F_p$''',
    'statement': r'''Seien $K$ ein Körper und $V$ ein $K$-Vektorraum.

Sei $p$ eine Primzahl, $K = \F_p$ und $\dim_{\F_p}V = n<\infty$. Wie viele Isomorphismen $V\to V$ gibt es?''',
    'needs': r'''A.21 (Anzahl der Basen von $\F_p^n$), lineare Abbildungen durch Basisbilder festgelegt, Kor.~3.64.''',
    'approach': r'''Fixiere eine Basis $(v_1,\dots,v_n)$. Ein Isomorphismus schickt sie auf eine Basis, und jede Basis kommt genau einmal vor. Also: Anzahl Isomorphismen = Anzahl (geordneter) Basen.''',
    'pitfall': r'''Begründen, warum das Bild einer Basis unter einem Isomorphismus wieder eine Basis ist und umgekehrt. Das Ergebnis ist ein Produkt, keine Fakultät.'''},
   {'nr': 'A.28', 'typ': 'Abgabe', 'title': r'''Aufsteigende Ketten''',
    'statement': r'''Seien $K$ ein Körper und $V$ ein $K$-Vektorraum.

\begin{enumerate}[label=\alph*)]
\item Zeigen Sie, dass die beiden folgenden Aussagen äquivalent sind:
\begin{enumerate}[label=\arabic*.]
\item Jede aufsteigende Kette $U_1\subseteq U_2\subseteq U_3\subseteq\dots$ von $K$-Untervektorräumen von $V$ wird stationär, d.\,h.\ es existiert ein $n\in\N$ so, dass $U_j = U_n$ für alle $j\ge n$ gilt.
\item $V$ ist ein endlich-dimensionaler $K$-Vektorraum.
\end{enumerate}
\item Sei $V$ endlich-dimensional. Zeigen Sie, dass
\[ \dim_KV = \max\{n\in\N_0\mid\text{es gibt $K$-Unterräume }0\subsetneq U_1\subsetneq U_2\subsetneq\dots\subsetneq U_n\text{ in }V\}. \]
Mit anderen Worten, die Dimension von $V$ ist gleich der maximalen Länge einer strikt aufsteigenden Kette von $K$-Unterräumen in $V$.
\end{enumerate}''',
    'needs': r'''Kor.~3.49 ($U\subseteq V$ und $\dim U = \dim V<\infty\Rightarrow U = V$), Basisergänzung, Def.~3.46.''',
    'approach': r'''(a) 2.$\Rightarrow$1.: Dimensionen in der Kette sind monoton und beschränkt. 1.$\Rightarrow$2. indirekt: Ist $V$ nicht endlich erzeugt, wähle nacheinander $v_{k+1}\notin\langle v_1,\dots,v_k\rangle$. (b) „$\ge$“: $U_k = \langle v_1,\dots,v_k\rangle$ für eine Basis. „$\le$“: Bei jedem echten Schritt steigt die Dimension um mindestens $1$.''',
    'pitfall': r'''Bei „$\le$“ in (b) brauchst du: $U\subsetneq W$ endlich-dimensional $\Rightarrow\dim U<\dim W$. Das ist Kor.~3.49, nicht automatisch.'''},
  ]},

 {'id': 'ana-b8', 'course': 'ana', 'title': 'Blatt 8', 'week': 9,
  'topic': 'Cauchyfolgen, komplexe Zahlen und Folgen, Reihen',
  'tasks': [
   {'nr': 'P1', 'typ': 'Präsenz', 'title': 'Cauchyfolgen über die Abstände',
    'statement': r'''\begin{enumerate}[label=(\alph*)]
\item Es sei $(a_n)_{n\in\N_0}$ eine Folge komplexer Zahlen derart, dass ein $M\ge0$ und ein $\gamma\in(0,1)$ existieren, sodass
\[ |a_{n+1}-a_n|\le M\gamma^n \]
für alle $n\in\N_0$. Zeigen Sie, dass $(a_n)_{n\in\N}$ eine Cauchyfolge ist.
\item Folgern Sie, dass es genügt zu wissen, dass
\[ |a_{n+1}-a_n|\le\gamma|a_n-a_{n-1}| \]
für alle $n\ge1$ gilt, damit $(a_n)_{n\in\N_0}$ eine Cauchyfolge ist.
\item Begründen Sie, ob es auch reicht zu wissen, dass
\[ \lim_{n\to\infty}|a_{n+1}-a_n| = 0. \]
\item Zeigen Sie, dass die rekursiv definierte Folge
\[ a_0 := 1,\qquad a_{n+1} := 1+\frac1{1+a_n},\quad n\in\N_0, \]
$(a_n)_{n\in\N_0}$ konvergiert. Bestimmen Sie auch den Grenzwert.
\end{enumerate}''',
    'needs': 'Def.~3.22 (Cauchyfolge), Satz~3.25 bzw. Kor.~4.5 (Cauchyfolgen konvergieren), geometrische Summe, Dreiecksungleichung.',
    'approach': 'Für $m>n$ die Differenz $a_m-a_n$ als Teleskopsumme der Einzelschritte schreiben. (b) per Induktion auf (a) zurückführen. (d): Abstand zweier aufeinanderfolgender Glieder durch den vorherigen abschätzen.',
    'pitfall': 'Bei (c) reicht ein Gegenbeispiel. Bei (d) erst Konvergenz zeigen, dann den Grenzwert aus der Rekursion bestimmen (und die negative Lösung ausschließen).'},
   {'nr': 'P2', 'typ': 'Präsenz', 'title': 'Betrag komplexer Zahlen',
    'statement': r'''Seien $z,w\in\C$. Beweisen Sie die folgenden Aussagen:
\begin{enumerate}[label=(\alph*)]
\item $|zw| = |z||w|$.
\item $\max\{|\operatorname{Re}(z)|,|\operatorname{Im}(z)|\}\le|z|\le|\operatorname{Re}(z)|+|\operatorname{Im}(z)|$.
\item $|z+w|\le|z|+|w|$.
\end{enumerate}''',
    'needs': r'$|z|^2 = z\overline z$, $\overline{zw} = \overline z\,\overline w$, $\operatorname{Re}(z)\le|z|$ (Satz~4.2).',
    'approach': r'Bei (a) und (c) mit Quadraten arbeiten. Für (c) $|z+w|^2 = (z+w)\overline{(z+w)}$ ausmultiplizieren und den gemischten Term mit (b) abschätzen.',
    'pitfall': 'Wurzeln erst ziehen, wenn beide Seiten nichtnegativ sind.'},
   {'nr': 'P3', 'typ': 'Präsenz', 'title': 'Reihe mit Quadratzahl-Indizes',
    'statement': r'''Untersuchen Sie die Konvergenz der Reihe $\sum_{n=1}^\infty a_n$ mit
\[ a_n := \begin{cases}\dfrac1n & \text{falls } n = m^2 \text{ für ein } m\in\N\\[2mm] \dfrac1{n^2} & \text{falls } n\neq m^2 \text{ für alle } m\in\N.\end{cases} \]''',
    'needs': 'Partialsummen, monotone beschränkte Folgen konvergieren, Teleskopsumme.',
    'approach': 'Die Partialsummen sind monoton wachsend. Finde eine obere Schranke, indem du die beiden Fälle getrennt abschätzt.',
    'pitfall': 'Die Glieder $a_n$ sind nicht monoton. Man darf nicht einfach „wie $1/n$“ argumentieren.'},
   {'nr': 'H4', 'typ': 'Abgabe', 'title': 'Komplexe Folgen und Grenzwerte',
    'statement': r'''Man untersuche auf Konvergenz und bestimme gegebenenfalls den Grenzwert in $\C$ (mit Begründung):
\begin{enumerate}[label=(\alph*)]
\item $\Bigl(\dfrac{2n^2+5i}{(7+i)n^2-5ni+2}\Bigr)_{n\in\N}$,
\item $\Bigl(\dfrac{(3+4i)^n}{(7+i)^n}\Bigr)_{n\in\N}$,
\item $\Bigl(\dfrac{(1+i)^n}{2^{n/2}}\Bigr)_{n\in\N}$,
\item $\Bigl(\sum_{k=1}^n\Bigl(\dfrac{1+i}2\Bigr)^k\Bigr)_{n\in\N}$.
\end{enumerate}''',
    'needs': 'Satz~4.4 (Konvergenz über Real- und Imaginärteil bzw. Betrag), Rechenregeln für Grenzwerte, $|zw| = |z||w|$, geometrische Summe.',
    'approach': r'(a) Zähler und Nenner durch $n^2$ teilen. (b), (c) den Betrag $|q|$ der Basis berechnen. (d) geometrische Summe mit $q = \frac{1+i}2$.',
    'pitfall': r'Bei $|q| = 1$ folgt aus dem Betrag allein nichts über Konvergenz. Dann die Folge selbst anschauen.'},
   {'nr': 'H5', 'typ': 'Abgabe', 'title': 'Kontraktion',
    'statement': r'''Seien $f\colon\R\to\R$ und $\gamma\in(0,1)$, so dass
\[ |f(x)-f(y)|\le\gamma|x-y|\quad\text{für alle } x,y\in\R. \]
Sei $x_0\in\R$ und betrachten Sie die Folge mit
\[ x_{n+1} := f(x_n). \]
\begin{enumerate}[label=(\alph*)]
\item Zeigen Sie, dass $(x_n)$ eine Cauchyfolge ist.
\item Sei $x := \lim_{n\to\infty}x_n$. Zeigen Sie, dass $f(x) = x$.
\end{enumerate}''',
    'needs': 'Def.~3.22, Satz~3.25, geometrische Summe; für (b) Grenzwertregeln.',
    'approach': r'(a) Den Abstand $|x_{n+1}-x_n|$ per Induktion durch $\gamma^n|x_1-x_0|$ abschätzen. Präsenzaufgabe 1 ist genau das Werkzeug. (b) $|f(x_n)-f(x)|\le\gamma|x_n-x|$ benutzen.',
    'pitfall': r'In (b) darf man $f(\lim x_n) = \lim f(x_n)$ nicht einfach annehmen, Stetigkeit hattet ihr noch nicht. Es folgt aber direkt aus der Voraussetzung.'},
   {'nr': 'H6', 'typ': 'Abgabe', 'title': 'Komplexe Cauchyfolgen',
    'statement': r'''Sei $(z_n)$ eine komplexe Folge. Zeigen Sie, dass $(z_n)$ eine Cauchyfolge ist genau dann, wenn $(\operatorname{Re}(z_n))$ und $(\operatorname{Im}(z_n))$ Cauchyfolgen sind.''',
    'needs': r'Def.~3.22 (für komplexe Folgen mit $|\cdot|$), Präsenzaufgabe 2\,(b).',
    'approach': r'Beide Richtungen mit der Ungleichungskette $\max\{|\operatorname{Re}w|,|\operatorname{Im}w|\}\le|w|\le|\operatorname{Re}w|+|\operatorname{Im}w|$ für $w = z_m-z_n$.',
    'pitfall': r'Bei „$\Leftarrow$“ zu $\varepsilon$ die Schranken für Real- und Imaginärteil mit $\frac\varepsilon2$ wählen.'},
  ]},
 {'id': 'ana-b9', 'course': 'ana', 'title': 'Blatt 9', 'week': 10,
  'topic': 'Reihen: Cauchykriterium, Konvergenzkriterien, absolute Konvergenz, Abelsche partielle Summation',
  'tasks': [
   {'nr': 'P1', 'typ': 'Präsenz', 'title': 'Endstücke fester Länge',
    'statement': r'''Sei $(a_n)$ eine Folge in $\C$, so dass
\[ \lim_{n\to\infty}(a_{n+1}+\dots a_{n+p}) = 0, \]
für alle $p\in\N$. Ist die Reihe $\sum_{n=1}^\infty a_n$ konvergent?''',
    'needs': 'Satz~5.3 (Cauchykriterium), Beispiele aus Abschnitt~5.1 (harmonische Reihe).',
    'approach': r'Mit dem Cauchykriterium vergleichen: Dort muss $|a_n+\dots+a_m|$ klein sein, und zwar für \emph{alle} $m\ge n\ge n_0$ gleichzeitig. Hier ist $p$ fest, bevor $n\to\infty$ geht. Ein bekanntes Beispiel aus der Vorlesung prüfen.',
    'pitfall': r'Die Voraussetzung sieht aus wie das Cauchykriterium, ist aber schwächer: Die Wahl von $n_0$ darf hier von $p$ abhängen.'},
   {'nr': 'P2', 'typ': 'Präsenz', 'title': 'Aus quadratsummierbar folgt …',
    'statement': r'''Die Reihen $\sum_{n=1}^\infty a_n^2$ und $\sum_{n=1}^\infty b_n^2$ mit reellen Gliedern $a_n,b_n$ seien konvergent. Zeigen Sie, dass die Reihen
\[ \sum_{n=1}^\infty|a_nb_n|,\qquad\sum_{n=1}^\infty(a_n+b_n)^2,\qquad\sum_{n=1}^\infty\frac{|a_n|}n \]
ebenfalls konvergent.''',
    'needs': r'Satz~5.4 (Majorantenkriterium), Satz~5.2 (Summe konvergenter Reihen), $\sum\frac1{n^2}$ konvergiert.',
    'approach': r'Für jede Reihe eine konvergente Majorante aus $a_n^2$, $b_n^2$ (und $\frac1{n^2}$) bauen. Werkzeug: $0\le(x-y)^2$ liefert $|xy|\le\frac12(x^2+y^2)$.',
    'pitfall': r'Die dritte Reihe folgt aus der ersten mit der richtigen Wahl der zweiten Folge. Man muss nicht neu anfangen.'},
   {'nr': 'P3', 'typ': 'Präsenz', 'title': 'Konvergenz entscheiden',
    'statement': r'''Entscheiden Sie, ob die folgenden Reihen konvergieren:
\begin{enumerate}[label=(\alph*)]
\item \[ \sum_{n=1}^\infty\frac{n^3}{4^n}, \]
\item \[ \sum_{n=1}^\infty\frac{n!}{n^{n+1}}, \]
\item \[ \sum_{n=1}^\infty\Bigl(\frac{4n+5}{2n+3}\Bigr)^n, \]
\item \[ \sum_{n=1}^\infty ne^{-n^2}, \]
\end{enumerate}''',
    'needs': 'Satz~5.1 (notwendiges Kriterium), Satz~5.4 (Majorante), Satz~5.8 (Quotient), Satz~5.9 (Wurzel).',
    'approach': r'Erst prüfen, ob die Glieder überhaupt eine Nullfolge bilden. Bei Potenzen $q^n$ und Fakultäten: Quotienten- oder Wurzelkriterium. Bei (b) hilft auch eine direkte Abschätzung von $\frac{n!}{n^n}$ nach oben.',
    'pitfall': r'Das Quotientenkriterium mit Grenzwert $1$ entscheidet nichts. „$\frac{a_{n+1}}{a_n}<1$ für alle $n$“ reicht nicht, man braucht eine feste Schranke $q<1$.'},
   {'nr': 'H4', 'typ': 'Abgabe', 'title': 'Absolute Konvergenz mal konvergente Folge',
    'statement': r'''Es sei $\sum_{n=1}^\infty a_n$ eine absolut konvergente Reihe mit $a_n\in\C$, und $(c_n)_{n\in\N}$ sei eine konvergente Folge reeller Zahlen. Zeigen Sie, dass dann auch die Reihe $\sum_{n=1}^\infty a_nc_n$ absolut konvergiert.''',
    'needs': 'Konvergente Folgen sind beschränkt (Satz~3.5), Def.~5.5, Satz~5.4 (Majorantenkriterium), Satz~5.2.',
    'approach': r'Was weiß man über $|c_n|$, wenn $(c_n)$ konvergiert? Damit $|a_nc_n|$ gegen ein Vielfaches von $|a_n|$ abschätzen.',
    'pitfall': r'Es geht um \emph{absolute} Konvergenz, also um $\sum|a_nc_n|$. Die Schranke für $|c_n|$ muss für alle $n$ gelten, nicht nur für große.'},
   {'nr': 'H5', 'typ': 'Abgabe', 'title': 'Konvergenz entscheiden (Hausaufgabe)',
    'statement': r'''Entscheiden Sie, ob die folgenden Reihen konvergieren:
\begin{enumerate}[label=(\alph*)]
\item \[ \sum_{n=1}^\infty\frac{n^n}{2^nn!}, \]
\item \[ \sum_{n=1}^\infty\sqrt{2^n}\Bigl(\frac67\Bigr)^n, \]
\item \[ \sum_{n=1}^\infty\Bigl(\frac12\Bigr)^{n+(-1)^n}, \]
\item \[ \sum_{n=1}^\infty\frac{n^{n-1}}{(\sqrt{2n^2+n+1})^n}. \]
\end{enumerate}''',
    'needs': r'Satz~5.1, Satz~5.4 (Majorante), Satz~5.8 (Quotient), Satz~5.9 mit Bemerkungen (Wurzel), $\bigl(1+\frac1n\bigr)^n\to e$.',
    'approach': r'Bei Fakultäten das Quotientenkriterium, bei $n$-ten Potenzen das Wurzelkriterium. (b) erst zu einer einzigen Potenz $q^n$ zusammenfassen. (c) Gerade und ungerade $n$ getrennt anschauen oder geschickt abschätzen.',
    'pitfall': r'Bei (c) versagt das Quotientenkriterium (die Quotienten springen). Bei (d) liefert das Wurzelkriterium einen Grenzwert, der genau zu vergleichen ist; nicht vorschnell „$=1$“ schließen.'},
   {'nr': 'H6', 'typ': 'Abgabe', 'title': 'Abelsche partielle Summation',
    'statement': r'''\begin{enumerate}[label=(\alph*)]
\item Es sei $N\in\N$ und $a_1,\dots,a_N,b_1,\dots,b_N\in\R$. Weiter sei $S_n := \sum_{k=1}^na_k$ für $n\in\N$. Zeigen Sie, dass
\[ \sum_{n=1}^Na_nb_n = b_NS_N+\sum_{n=1}^{N-1}S_n(b_n-b_{n+1}). \]
\item Es seien $(a_n)_{n\in\N}$ und $(b_n)_{n\in\N}$ Folgen in $\R$ (und $b_n\geqslant0$) derart, dass die folgenden Bedingungen gelten:
\begin{enumerate}[label=(\alph*)]
\item Die Partialsummen $S_n := \sum_{k=1}^na_k$ sind gleichmäßig beschränkt, d.h. es gibt eine Konstante $C>0$ mit $|S_n|\leqslant C$ für alle $n\in\N$.
\item Die Folge $(b_n)_{n\in\N}$ konvergiert monoton gegen Null.
\end{enumerate}
Zeigen Sie, dass dann die Reihe $\sum_{n=1}^\infty a_nb_n$ konvergiert.
\end{enumerate}''',
    'needs': r'Teleskopsummen, Satz~5.3 (Cauchykriterium), Satz~5.4 (Majorantenkriterium), Satz~5.2.',
    'approach': r'(a) $a_n = S_n-S_{n-1}$ (mit $S_0 := 0$) einsetzen und die Summe aufteilen und verschieben. (b) Mit (a) die Partialsummen von $\sum a_nb_n$ in zwei Teile zerlegen und jeden Teil einzeln behandeln; dabei hilft $b_n-b_{n+1}\ge0$.',
    'pitfall': r'In (b) ist $\sum a_n$ selbst \emph{nicht} als konvergent vorausgesetzt. Bei der Summe $\sum S_n(b_n-b_{n+1})$ an absolute Konvergenz und Teleskopsumme denken.'},
  ]},
 {'id': 'lag-a8', 'course': 'lag', 'title': 'Abgabe 8', 'week': 9,
  'topic': 'Quotientenräume, Modularität, Isomorphiesätze, Projektoren',
  'tasks': [
   {'nr': 'A.1', 'typ': 'Abgabe', 'title': 'Basis des Quotienten',
    'statement': r'''Wir betrachten den von
\[ \begin{pmatrix}1\\0\\1\\0\end{pmatrix},\quad\begin{pmatrix}0\\1\\1\\1\end{pmatrix} \]
aufgespannten Unterraum $U$ von $\mathbb Q^4$. Geben Sie eine Familie in $\mathbb Q^4$ an, deren Bild unter der kanonischen Projektion $\operatorname{pr}\colon\mathbb Q^4\to\mathbb Q^4/U$ eine Basis von $\mathbb Q^4/U$ bildet.''',
    'needs': r'Bem.~3.76 ($\dim V/U = \dim V-\dim U$), Basisergänzung, Lemma~3.74.',
    'approach': 'Ergänze die Basis von $U$ zu einer Basis von $\\mathbb Q^4$. Welche Rolle spielen die ergänzten Vektoren in $\\mathbb Q^4/U$?',
    'pitfall': 'Begründen, dass die Bilder linear unabhängig sind und erzeugen. Die Dimension allein liefert nur eine der beiden Eigenschaften gratis.'},
   {'nr': 'A.2', 'typ': 'Abgabe', 'title': 'Distributivität von Summe und Schnitt',
    'statement': r'''Sei $K$ ein Körper. Welche der folgenden Aussagen sind für $K$-Untervektorräume $U,V,W$ eines $K$-Vektorraums stets wahr?
\begin{enumerate}[label=\alph*)]
\item $U\cap(V+W) = (U\cap V)+(U\cap W)$.
\item Ist $W\subseteq U$, so gilt $U\cap(V+W) = (U\cap V)+W$.
\item $U+(V\cap W) = (U+V)\cap(U+W)$.
\end{enumerate}
Begründen Sie Ihre Antwort durch einen Beweis oder ein geeignetes Gegenbeispiel.''',
    'needs': 'Def.~3.68 (Summe von Unterräumen), Mengeninklusionen elementweise zeigen.',
    'approach': 'Eine Inklusion gilt jeweils immer. Für Gegenbeispiele drei Geraden durch 0 im $\\R^2$ ausprobieren.',
    'pitfall': 'Bei b) beide Inklusionen sauber elementweise: Ein Element links schreiben als $u = v+w$ und schauen, wo $v$ liegt.'},
   {'nr': 'A.3', 'typ': 'Abgabe', 'title': 'Isomorphiesätze',
    'statement': r'''Seien $K$ ein Körper, $W$ ein $K$-Vektorraum und $U,V$ Untervektorräume von $W$. Zeigen Sie:
\begin{enumerate}[label=\alph*)]
\item Es gibt einen kanonischen Isomorphismus $V/(U\cap V)\xrightarrow{\ \cong\ }(U+V)/U$.
\item Ist $V\subseteq W$, so kann man $V/U$ kanonisch mit einem Untervektorraum von $W/U$ identifizieren, und es gibt einen kanonischen Isomorphismus $W/V\xrightarrow{\ \cong\ }(W/U)/(V/U)$.
\end{enumerate}
\emph{Bemerkung:} Dies sind die so genannten Isomorphiesätze.''',
    'needs': 'Homomorphiesatz (Satz~3.79), universelle Eigenschaft des Quotienten (Satz~3.78, Bem.~3.84).',
    'approach': 'Jeweils eine naheliegende lineare Abbildung hinschreiben, Kern und Bild bestimmen, dann Homomorphiesatz.',
    'pitfall': r'Bei b) ist (nach dem Sinn der Aufgabe) $U\subseteq V$ gemeint. „Kanonisch“ heißt: ohne Wahl von Basen definieren.'},
   {'nr': 'A.4', 'typ': 'Abgabe', 'title': 'Projektoren',
    'statement': r'''Seien $K$ ein Körper, $V$ ein $K$-Vektorraum und $p\colon V\to V$ eine lineare Abbildung. Sei $p$ ein Projektor, d.\,h. es gelte $p\circ p = p$.
\begin{enumerate}[label=\alph*)]
\item Zeigen Sie $p|_{\operatorname{im}(p)} = \operatorname{id}_{\operatorname{im}(p)}$.
\item Zeigen Sie, dass $\ker(p)$ ein Komplement von $\operatorname{im}(p)$ ist.
\item Zeigen Sie, dass auch $\operatorname{id}-p$ ein Projektor ist.
\item Wie verhalten sich Kern und Bild von $p$ zu Kern und Bild von $\operatorname{id}-p$?
\end{enumerate}''',
    'needs': 'Def.~3.71 (Komplement: $U+W = V$, $U\\cap W = 0$), Prop.~3.80 (Rechnen mit Kompositionen).',
    'approach': 'Jedes $v$ lässt sich auf naheliegende Weise in „Teil im Bild“ und „Rest“ zerlegen. Für c) $(\\operatorname{id}-p)^2$ ausmultiplizieren.',
    'pitfall': 'In b) beide Bedingungen zeigen. Bei d) die Mengen wirklich gleichsetzen, nicht nur Inklusionen.'},
  ]},
 {'id': 'lag-a9', 'course': 'lag', 'title': 'Abgabe 9', 'week': 10,
  'topic': 'Darstellungsmatrizen, Dualraum und duale Basis',
  'tasks': [
   {'nr': 'A.33', 'typ': 'Abgabe', 'title': 'Darstellungsmatrix ablesen',
    'statement': r'''\begin{enumerate}[label=\alph*)]
\item Geben Sie die Darstellungsmatrix folgender linearer Abbildung an.
\[ \R^3\to\R^3,\quad\begin{pmatrix}x\\y\\z\end{pmatrix}\mapsto\begin{pmatrix}x+2y\\-2x+y\\0\end{pmatrix} \]
\item Was bedeutet die Nullzeile geometrisch? Was bedeutet die Nullspalte?
\end{enumerate}''',
    'needs': r'Def.~4.18 und Bem.~4.19 (Spalten = Bilder der Basisvektoren), Kern und Bild.',
    'approach': r'Bezüglich der Standardbasis: Bilder von $e_1,e_2,e_3$ als Spalten. Für b): Welche Vektoren liegen im Bild, wenn eine Zeile null ist? Was passiert mit dem Basisvektor zur Nullspalte?',
    'pitfall': r'Zeilen und Spalten nicht vertauschen. „Geometrisch“ heißt: Beschreibe Bild bzw. Kern als Ebene, Gerade o.\,ä.'},
   {'nr': 'A.34', 'typ': 'Abgabe', 'title': 'Isomorphismus zum Dualraum hängt von der Basis ab',
    'statement': r'''Sei $K$ ein Körper mit $2\neq0$ und $3\neq0$. Sei $n\in\N$. Jede Basis $(v_1,\dots,v_n)$ von $K^n$ liefert einen Isomorphismus $K^n\xrightarrow{\ \cong\ }(K^n)^*$, indem man die Basis $(v_1,\dots,v_n)$ auf ihre duale Basis $(v_1^*,\dots,v_n^*)$ abbildet.
\begin{enumerate}[label=\alph*)]
\item Geben Sie diesen Isomorphismus für die Standardbasis $(e_i)_{i=1,\dots,n}$ sowie die Basis $(2e_i)_{i=1,\dots,n}$ jeweils explizit an und zeigen Sie, dass sie nicht übereinstimmen.
\item Wofür haben Sie die Bedingungen $2\neq0$ und $3\neq0$ jeweils gebraucht?
\end{enumerate}''',
    'needs': r'Def.~3.85 (Dualraum), duale Basis ($v_i^*(v_j) = \delta_{ij}$), lineare Fortsetzung.',
    'approach': r'Zuerst $(2e_i)^*$ durch $e_i^*$ ausdrücken: Werte auf $2e_j$ vergleichen. Dann beide Isomorphismen auf einem Vektor wie $e_1$ auswerten.',
    'pitfall': r'„Explizit“ heißt: Für $x\in K^n$ hinschreiben, welche Linearform herauskommt, also ihren Wert auf $y\in K^n$. Überlege, an welcher Stelle eine Gleichung wie $4 = 1$ oder $2 = \frac12$ zu einem Widerspruch führt und warum das von der Charakteristik abhängt.'},
   {'nr': 'A.35', 'typ': 'Abgabe', 'title': 'Duale Basis bei Polynomfunktionen',
    'statement': r'''Für $n\in\N_0$ bezeichne $p_n$ die Funktion $p_n\colon\R\to\R$, $x\mapsto x^n$. Sei $P_2$ der $\R$-Vektorraum der Polynomfunktionen vom Grad $\le2$ auf $\R$, also derjenigen Funktionen $f\colon\R\to\R$, für die es reelle Zahlen $a,b,c$ gibt mit der Eigenschaft, dass für alle $x\in\R$
\[ f(x) = ax^2+bx+c \]
gilt.
\begin{enumerate}[label=\alph*)]
\item Zeigen Sie, dass $(p_0,p_1,p_2)$ eine Basis von $P_2$ ist.
\item Die Abbildungen $\epsilon\colon P_2\to\R$, $f\mapsto f(1)$, und $\nu\colon P_2\to\R$, $f\mapsto f'(1)$, sind Linearformen auf $P_2$ (muss nicht bewiesen werden). Stellen Sie $\epsilon$ und $\nu$ explizit als Linearkombination der dualen Basis $(p_0^*,p_1^*,p_2^*)$ von $(p_0,p_1,p_2)$ dar.
\end{enumerate}
Hinweis: Hier bezeichnet $f'$ die Ableitung der Funktion $f$. Verwenden Sie ohne Beweis, dass eine Polynomfunktion vom Grad $\le2$ auf $\R$, die nicht die Nullfunktion ist, höchstens zwei Nullstellen besitzt.''',
    'needs': r'Def.~3.85, Basis (Erzeugendensystem + linear unabhängig), duale Basis.',
    'approach': r'a) Erzeugen ist die Definition von $P_2$. Für die lineare Unabhängigkeit den Hinweis benutzen. b) Eine Linearform $\lambda$ ist $\lambda(p_0)p_0^*+\lambda(p_1)p_1^*+\lambda(p_2)p_2^*$. Also nur $\epsilon$ und $\nu$ auf $p_0,p_1,p_2$ auswerten.',
    'pitfall': r'Lineare Unabhängigkeit von \emph{Funktionen}: $ap_2+bp_1+cp_0 = 0$ heißt „Nullfunktion“, d.\,h.\ $=0$ für \emph{alle} $x$, nicht nur für ein $x$.'},
   {'nr': 'A.36', 'typ': 'Abgabe', 'title': r'''Dualraum von $K^{(\N)}$''',
    'statement': r'''Zeigen Sie $(K^{(\N)})^*\cong K^{\N}$.''',
    'needs': r'Freier Vektorraum $K^{(\N)}$ mit Standardbasis $(e_n)_{n\in\N}$ (Abschnitt~3.4), universelle Eigenschaft / lineare Fortsetzung, Def.~3.85.',
    'approach': r'Eine Linearform auf $K^{(\N)}$ ist durch ihre Werte auf den $e_n$ festgelegt, und diese Werte darf man beliebig vorgeben. Daraus eine Abbildung $(K^{(\N)})^*\to K^{\N}$ bauen und zeigen: linear, injektiv, surjektiv.',
    'pitfall': r'$K^{(\N)}$ (nur endlich viele Einträge $\neq0$) und $K^{\N}$ (alle Folgen) nicht verwechseln. Die Werte $\varepsilon(e_n)$ dürfen \emph{unendlich viele} von null verschieden sein.'},
   {'nr': 'A.37', 'typ': 'Bonus', 'title': 'Bild und Kokern der dualen Abbildung',
    'statement': r'''Sei $\varphi\colon V\to W$ eine lineare Abbildung von $K$-Vektorräumen. Zeigen Sie: Es gibt kanonische Isomorphismen
\begin{enumerate}[label=\alph*)]
\item $\Bild(\varphi^*)\cong(\Bild(\varphi))^*$,
\item $V^*/\Bild(\varphi^*)\cong(\Kern(\varphi))^*$.
\end{enumerate}''',
    'needs': r'Def.~3.85 (duale Abbildung), Bem.~3.83, Homomorphiesatz (Satz~3.78ff.), Existenz von Komplementen bzw.\ Basisergänzung (für das Fortsetzen von Linearformen).',
    'approach': r'Natürliche Abbildungen suchen: Einschränken einer Linearform $\varepsilon\circ\varphi$ bzw.\ $\lambda\in V^*$ auf $\Bild\varphi$ bzw.\ $\Kern\varphi$. Dann Kern und Bild dieser Einschränkungsabbildungen bestimmen und den Homomorphiesatz anwenden.',
    'pitfall': r'Surjektivität braucht, dass man eine Linearform von einem Unterraum auf den ganzen Raum fortsetzen kann. Das geht über ein Komplement, auch unendlichdimensional (Abschnitt~3.6).'},
  ]},
 {'id': 'lag-a10', 'course': 'lag', 'title': 'Abgabe 10', 'week': 11,
  'topic': 'Darstellungsmatrizen von Endomorphismen, Normalformen, Rang von Produkten',
  'tasks': [
   {'nr': 'A.38', 'typ': 'Abgabe', 'title': 'Potenzen und Darstellungsmatrizen',
    'statement': r'''Sind die folgenden Aussagen wahr? Begründen Sie Ihre Antwort durch einen Beweis oder ein geeignetes Gegenbeispiel. Sei $K$ ein Körper.
\begin{enumerate}[label=\arabic*.]
\item Ist $V$ ein $K$-Vektorraum, $\varphi\colon V\to V$ ein Endomorphismus von $V$, und sind $B$ und $C$ Basen von $V$, so gilt für jedes $n\in\N$
\[ M_B^C(\varphi^n) = (M_B^C(\varphi))^n. \]
\item Ist $V$ ein $K$-Vektorraum, $\varphi\colon V\to V$ ein Endomorphismus von $V$, und ist $B$ eine Basis von $V$, so gilt für jedes $n\in\N$
\[ M_B^B(\varphi^n) = (M_B^B(\varphi))^n. \]
\end{enumerate}
Hier und in der nächsten Aufgabe ist $\varphi^n = \varphi\circ\dots\circ\varphi$ die $n$-fache Komposition von $\varphi$ mit sich selbst.''',
    'needs': r'Prop.~4.23 (Matrix der Komposition), Induktion.',
    'approach': r'Bei Prop.~4.23 genau auf die Basen achten: Wann „passen“ die Basen beim Multiplizieren zusammen? Für ein Gegenbeispiel reicht ein sehr einfaches $\varphi$ auf $K^1$ oder $K^2$.',
    'pitfall': r'Vorsicht mit Aussagen über beliebige $V$: Darstellungsmatrizen setzen endliche Dimension voraus. Ein Gegenbeispiel muss für \emph{ein} $n$ funktionieren, ein Beweis für alle.'},
   {'nr': 'A.39', 'typ': 'Abgabe', 'title': 'Nilpotente Abbildung mit $\\varphi^n = 0\\neq\\varphi^{n-1}$',
    'statement': r'''Seien $K$ ein Körper, $V$ ein $K$-Vektorraum und $n = \dim_KV<\infty$. Sei $\varphi\colon V\to V$ eine lineare Abbildung mit $\varphi^n = 0\neq\varphi^{n-1}$. Zeigen Sie, dass es eine Basis $B$ von $V$ gibt, bzgl. der $\varphi$ folgende Darstellungsmatrix hat (leere Einträge haben den Wert Null).
\[ M_B^B(\varphi) = \begin{pmatrix}0&&&\\1&\ddots&&\\&\ddots&\ddots&\\&&1&0\end{pmatrix} \]''',
    'needs': r'Bem.~4.19 (Spalten = Koordinaten der Bilder), lineare Unabhängigkeit, $\dim V = n$.',
    'approach': r'Zuerst überlegen, was die Matrix über $\varphi(v_1),\dots,\varphi(v_n)$ aussagt. Dann einen Vektor $v$ mit $\varphi^{n-1}(v)\neq0$ nehmen und die Familie $v,\varphi(v),\dots,\varphi^{n-1}(v)$ betrachten.',
    'pitfall': r'Die lineare Unabhängigkeit ist der Kern der Aufgabe: Auf eine Linearkombination $=0$ eine geeignete Potenz von $\varphi$ anwenden.'},
   {'nr': 'A.40', 'typ': 'Abgabe', 'title': 'Projektoren als Matrizen',
    'statement': r'''Seien $K$ ein Körper und $V$ ein endlich-dimensionaler $K$-Vektorraum. Zeigen Sie: Eine $K$-lineare Abbildung $p\colon V\to V$ ist genau dann ein Projektor (vgl. Aufgabe A.32), wenn es eine Basis $B$ von $V$ gibt, bezüglich der $p$ die darstellende Matrix
\[ M_B^B(p) = \begin{pmatrix}E_r&0\\0&0\end{pmatrix} = \begin{pmatrix}1&&&&\\&\ddots&&&\\&&1&&\\&&&0&\\&&&&\ddots\end{pmatrix} \]
mit geeignetem $0\le r\le\dim_K(V)$ hat.''',
    'needs': r'Projektor: $p\circ p = p$ (Abgabe~8), $V = \Bild p\oplus\Kern p$ für Projektoren, Bem.~4.19, Prop.~4.23.',
    'approach': r'„$\Leftarrow$“: $M_B^B(p)^2$ ausrechnen und Prop.~4.23 benutzen. „$\Rightarrow$“: Basis aus einer Basis von $\Bild p$ und einer Basis von $\Kern p$ zusammensetzen.',
    'pitfall': r'Hier ist $B = C$ verlangt, anders als bei der Smith-Normalform (Satz~4.21). Man muss also wirklich die Projektor-Eigenschaft benutzen, nicht nur den Rang.'},
   {'nr': 'A.41', 'typ': 'Abgabe', 'title': 'Rang von Produkten und ein fehlerhafter Beweis',
    'statement': r'''Seien $K$ ein Körper, $U$, $V$ und $W$ drei $K$-Vektorräume und $\varphi\colon U\to V$, $\psi\colon V\to W$ lineare Abbildunge.
\begin{enumerate}[label=\alph*)]
\item Zeigen Sie $\operatorname{rg}(\psi\circ\varphi)\le\min\{\operatorname{rg}(\psi),\operatorname{rg}(\varphi)\}$.
\item Seien $n\in\N$ und $A,B\in M_{n\times n}(K)$ zwei quadratische Matrizen. Auf der folgenden Seite finden Sie einen „fehlerhaften Beweis“, dass die Produkte $AB$ und $BA$ den gleichen Spaltenrang haben. Geben Sie genau an, wo der Fehler liegt, und erklären Sie den Fehler.
\item Vielleicht ist die Behauptung aus b) ja trotzdem richtig, und nur der Beweis fehlerhaft. Geben Sie einen korrekten Beweis der Behauptung oder widerlegen Sie sie durch ein geeignetes Gegenbeispiel.
\end{enumerate}
\textbf{Behauptung.} Sei $n\in\N$. Für je zwei quadratische Matrizen $A,B\in M_{n\times n}(K)$ gilt $\operatorname{rg}_s(AB) = \operatorname{rg}_s(BA)$.

\textbf{Beweis:} Wir betrachten die linearen Abbildungen $f = L(A)\colon K^n\to K^n$ und $g = L(B)\colon K^n\to K^n$. Wir geben den Einträgen der Matrix $BA$ die Namen $m_{ij}$, also
\[ BA = \begin{pmatrix}m_{11}&\cdots&m_{1n}\\\vdots&\ddots&\vdots\\m_{n1}&\cdots&m_{nn}\end{pmatrix}. \]
Bezeichnet $E = (e_1,\dots,e_j)$ die Standardbasis, so gilt für alle $j\in\{1,\dots,n\}$
\[ (g\circ f)(e_j) = (BA)e_j = \begin{pmatrix}m_{1j}\\\vdots\\m_{nj}\end{pmatrix} = \sum_{i=1}^nm_{ij}e_i. \]
Für $j\in\{1,\dots,n\}$ setzen wir $c_j = f(e_j)$. Dann gilt
\[ (f\circ g)(c_j) = f(g(f(e_j))) = f\Bigl(\sum_{i=1}^nm_{ij}e_i\Bigr) = \sum_{i=1}^nm_{ij}f(e_i) = \sum_{i=1}^nm_{ij}c_i. \]
Mit anderen Worten hat also $f\circ g$ bzgl. der Basis $C = (c_1,\dots,c_n)$ die Darstellungsmatrix
\[ M_C^C(f\circ g) = BA. \]
Ferner hat $f\circ g$ bzgl. der Standardbasis die Darstellungsmatrix
\[ M_E^E(f\circ g) = M_E^E(f)M_E^E(g) = AB. \]
Also sind sowohl $AB$ als auch $BA$ Darstellungsmatrix der Abbildung $f\circ g$ und es folgt
\[ \operatorname{rg}_s(AB) = \operatorname{rg}(f\circ g) = \operatorname{rg}_s(BA). \]''',
    'needs': r'Rang $= \dim\Bild$, Dimensionsformel (Abschnitt~3.7), Prop.~4.23, Def.~4.18.',
    'approach': r'a) Bild von $\psi\circ\varphi$ in $\Bild\psi$ einordnen; für die andere Schranke $\psi$ auf $\Bild\varphi$ einschränken. b) Jede Zeile des „Beweises“ einzeln prüfen: Welche Voraussetzung wird stillschweigend benutzt? c) Mit $2\times2$-Matrizen experimentieren, die viele Nullen haben.',
    'pitfall': r'Bei b) nicht nur sagen „das Ergebnis ist falsch“, sondern die \emph{konkrete} Stelle nennen und begründen, warum der Schritt dort nicht gilt.'},
  ]},
]

LADDERS = [
 {'id': 'ana-supinf', 'course': 'ana', 'week': 6, 'title': r'''Supremum und Infimum''',
  'intro': r'''Von „Definition anwenden“ bis Abgabe-Niveau. Werkzeug: Für $s = \sup M$ zeigt man (i) $x\le s$ für alle $x\in M$ und (ii) zu jedem $\varepsilon>0$ gibt es ein $x\in M$ mit $x>s-\varepsilon$.''',
  'tasks': [
   {'level': 1, 'title': r'''Halboffenes Intervall''',
    'statement': r'''Man bestimme (mit Begründung) Supremum, Infimum, Maximum und Minimum der Menge $M = [0,1)\subseteq\R$, sofern sie existieren.''',
    'hint': r'''Was ist das größte Element? Gibt es eines? Für (ii) probiere $x = 1-\frac\varepsilon2$.''',
    'solution': r'''$\min M = \inf M = 0$, denn $0\in M$ und $0\le x$ für alle $x\in M$.\\
$\sup M = 1$: (i) $x<1$ für alle $x\in M$. (ii) Sei $0<\varepsilon\le1$. Dann ist $x := 1-\frac\varepsilon2\in M$ und $x>1-\varepsilon$. (Für $\varepsilon>1$ nimm $x = 0$.) Ein Maximum gibt es nicht, da $1\notin M$.'''},
   {'level': 1, 'title': r'''Archimedes einsetzen''',
    'statement': r'''Man bestimme (mit Begründung) das Supremum und das Infimum der Menge
\[ M = \{1-\tfrac1n \mid n\in\N\}. \]
Werden Supremum und Infimum angenommen?''',
    'hint': r'''Für $\sup$: Zu $\varepsilon>0$ ein $n$ mit $\frac1n<\varepsilon$ wählen (Satz~2.13).''',
    'solution': r'''$\inf M = \min M = 0$ (für $n = 1$), da $1-\frac1n\ge0$.\\
$\sup M = 1$: (i) $1-\frac1n<1$. (ii) Zu $\varepsilon>0$ gibt es nach Archimedes ein $n$ mit $\frac1n<\varepsilon$, also $1-\frac1n>1-\varepsilon$. Da $1\notin M$, gibt es kein Maximum.'''},
   {'level': 2, 'title': r'''Mit Vorzeichenwechsel''',
    'statement': r'''Man bestimme (mit Begründung) das Supremum und das Infimum der Menge
\[ M = \{(-1)^n+\tfrac1n \mid n\in\N\}. \]''',
    'hint': r'''Getrennt nach geraden und ungeraden $n$ betrachten. Die ersten Werte: $0,\ \frac32,\ -\frac23,\ \frac54,\dots$''',
    'solution': r'''Gerade $n$: $1+\frac1n\le1+\frac12 = \frac32$, Gleichheit bei $n = 2$. Ungerade $n$: $-1+\frac1n\le0$. Also $\sup M = \max M = \frac32$.\\
Alle Elemente sind $>-1$ (ungerade: $-1+\frac1n>-1$; gerade: $>1$). Zu $\varepsilon>0$ wähle ein ungerades $n>\frac1\varepsilon$, dann $-1+\frac1n<-1+\varepsilon$. Also $\inf M = -1$, kein Minimum.'''},
   {'level': 2, 'title': r'''Monotonie des Supremums''',
    'statement': r'''Es seien $A, B\subseteq\R$ mit $\emptyset\neq A\subseteq B$, und $B$ sei nach oben beschränkt. Zeigen Sie, dass $\sup A\le\sup B$ gilt.''',
    'hint': r'''Ist $\sup B$ eine obere Schranke von $A$?''',
    'solution': r'''$A$ ist nach oben beschränkt (durch jede obere Schranke von $B$), also existiert $\sup A$. Für $a\in A$ gilt $a\in B$, also $a\le\sup B$. Damit ist $\sup B$ eine obere Schranke von $A$, und da $\sup A$ die \emph{kleinste} ist: $\sup A\le\sup B$.'''},
   {'level': 3, 'title': r'''sup = inf''',
    'statement': r'''Es sei $M\subseteq\R$ eine nicht leere, beschränkte Menge mit $\sup M = \inf M$. Zeigen Sie, dass $M$ genau ein Element besitzt.''',
    'hint': r'''Für jedes $x\in M$ gilt $\inf M\le x\le\sup M$.''',
    'solution': r'''Sei $s := \sup M = \inf M$. Für jedes $x\in M$ gilt $s = \inf M\le x\le\sup M = s$, also $x = s$. Da $M\neq\emptyset$, ist $M = \{s\}$.'''},
   {'level': 3, 'title': r'''Produkt positiver Mengen''',
    'statement': r'''Es seien $A, B\subseteq(0,\infty)$ nicht leere, nach oben beschränkte Mengen und
\[ A\cdot B := \{ab \mid a\in A,\ b\in B\}. \]
Zeigen Sie, dass $\sup(A\cdot B) = \sup A\cdot\sup B$ gilt.''',
    'hint': r'''Obere Schranke ist leicht. Für (ii): $a>s-\delta$, $b>t-\delta$ wählen und $(s-\delta)(t-\delta)$ ausmultiplizieren.''',
    'solution': r'''Sei $s = \sup A$, $t = \sup B$ (beide $>0$). (i) $ab\le st$, da $0<a\le s$, $0<b\le t$.\\
(ii) Sei $\varepsilon>0$. Wähle $0<\delta<\min\{s,t\}$ mit $\delta(s+t)\le\varepsilon$. Es gibt $a\in A$, $b\in B$ mit $a>s-\delta>0$, $b>t-\delta>0$. Dann
\[ab>(s-\delta)(t-\delta) = st-\delta(s+t)+\delta^2>st-\varepsilon.\]
Also ist $st = \sup(A\cdot B)$.'''},
   {'level': 4, 'title': r'''Getrennte Mengen (Abgabe-Niveau)''',
    'statement': r'''Es seien $A, B\subseteq\R$ nicht leere Mengen mit $a\le b$ für alle $a\in A$ und $b\in B$. Zeigen Sie:
\begin{enumerate}[label=(\alph*)]
\item $\sup A\le\inf B$.
\item Es gilt genau dann $\sup A = \inf B$, wenn es zu jedem $\varepsilon>0$ Elemente $a\in A$ und $b\in B$ mit $b-a<\varepsilon$ gibt.
\end{enumerate}''',
    'hint': r'''(a): Jedes $b$ ist obere Schranke von $A$, also $\sup A\le b$ für alle $b$. Was heißt das für $\inf B$? (b) „$\Rightarrow$“ mit $\frac\varepsilon2$ auf beiden Seiten; „$\Leftarrow$“ per Widerspruch mit $\varepsilon := \inf B-\sup A$.''',
    'solution': r'''(a) $A$ ist durch jedes $b\in B$ nach oben beschränkt, also $\sup A\le b$ für alle $b\in B$. Damit ist $\sup A$ eine untere Schranke von $B$, also $\sup A\le\inf B$.\\
(b) „$\Rightarrow$“: Sei $s = \sup A = \inf B$, $\varepsilon>0$. Es gibt $a\in A$ mit $a>s-\frac\varepsilon2$ und $b\in B$ mit $b<s+\frac\varepsilon2$. Dann $b-a<\varepsilon$.\\
„$\Leftarrow$“: Angenommen $\sup A<\inf B$. Setze $\varepsilon := \inf B-\sup A>0$. Für alle $a\in A$, $b\in B$ ist $b-a\ge\inf B-\sup A = \varepsilon$. Widerspruch. Mit (a) folgt Gleichheit.'''},
  ]},

 {'id': 'ana-folgen', 'course': 'ana', 'week': 7, 'title': r'''Folgen und Konvergenz''',
  'intro': r'''Das Muster für fast alle Konvergenzbeweise: \emph{$\varepsilon>0$ vorgeben, $|a_n-a|$ nach oben durch etwas Einfaches abschätzen, $n_0$ mit Archimedes wählen.}''',
  'tasks': [
   {'level': 1, 'title': r'''Definition direkt''',
    'statement': r'''Zeigen Sie mithilfe von Definition~3.3, dass die Folge $(a_n)$ mit $a_n = 3+\frac1n$ gegen $3$ konvergiert.''',
    'hint': r'''$|a_n-3| = \frac1n$. Jetzt wie bei $\frac1n\to0$.''',
    'solution': r'''Sei $\varepsilon>0$. Wähle $n_0$ mit $\frac1{n_0}<\varepsilon$ (Archimedes). Für $n\ge n_0$: $|a_n-3| = \frac1n\le\frac1{n_0}<\varepsilon$.'''},
   {'level': 1, 'title': r'''Abschätzen nach oben''',
    'statement': r'''Zeigen Sie, dass $\bigl(\frac1{n^2}\bigr)$ eine Nullfolge ist.''',
    'hint': r'''$n^2\ge n$ für $n\in\N$.''',
    'solution': r'''Sei $\varepsilon>0$, $n_0$ mit $\frac1{n_0}<\varepsilon$. Für $n\ge n_0$: $\bigl|\frac1{n^2}\bigr| = \frac1{n^2}\le\frac1n\le\frac1{n_0}<\varepsilon$.'''},
   {'level': 2, 'title': r'''Bruch mit $\varepsilon$''',
    'statement': r'''Zeigen Sie mithilfe der Definition, dass
\[ a_n = \frac{2n+1}{n+3} \]
gegen $2$ konvergiert.''',
    'hint': r'''Erst $a_n-2$ auf einen Bruch bringen. Dann den Nenner verkleinern: $n+3>n$.''',
    'solution': r'''$|a_n-2| = \bigl|\frac{2n+1-2n-6}{n+3}\bigr| = \frac5{n+3}<\frac5n$. Zu $\varepsilon>0$ wähle $n_0>\frac5\varepsilon$. Für $n\ge n_0$: $|a_n-2|<\frac5n\le\frac5{n_0}<\varepsilon$.'''},
   {'level': 2, 'title': r'''Grenzwertsätze anwenden''',
    'statement': r'''Man bestimme die folgenden Grenzwerte und begründe sie mit den Sätzen~3.6 und~3.7:
\begin{enumerate}[label=(\alph*)]
\item $\displaystyle\lim_{n\to\infty}\frac{3n^2-n}{n^2+5}$,
\item $\displaystyle\lim_{n\to\infty}\frac{n+1}{n^2+1}$.
\end{enumerate}''',
    'hint': r'''Durch die höchste Potenz von $n$ \emph{im Nenner} kürzen.''',
    'solution': r'''(a) $\frac{3-\frac1n}{1+\frac5{n^2}}\to\frac{3-0}{1+0} = 3$ (Satz~3.6, 3.7\,(4); $\frac5{n^2} = 5\cdot\frac1n\cdot\frac1n\to0$).\\
(b) $\frac{\frac1n+\frac1{n^2}}{1+\frac1{n^2}}\to\frac{0}{1} = 0$.'''},
   {'level': 3, 'title': r'''Nullfolge mal beschränkt''',
    'statement': r'''Es sei $(a_n)$ eine Nullfolge und $(b_n)$ eine beschränkte Folge. Zeigen Sie, dass $(a_nb_n)$ eine Nullfolge ist, und folgern Sie, dass $\frac{(-1)^n}{n}\to0$.''',
    'hint': r'''$|b_n|\le S$. Wende die Definition für $(a_n)$ mit $\frac\varepsilon{S}$ an (Vorsicht bei $S = 0$).''',
    'solution': r'''Sei $|b_n|\le S$ mit $S>0$ (o.\,B.\,d.\,A.). Zu $\varepsilon>0$ gibt es $n_0$ mit $|a_n|<\frac\varepsilon S$ für $n\ge n_0$. Dann $|a_nb_n|\le S|a_n|<\varepsilon$.\\
Mit $a_n = \frac1n$, $b_n = (-1)^n$ ($|b_n| = 1$) folgt $\frac{(-1)^n}n\to0$.\\
\emph{Achtung:} Satz~3.7 hilft hier nicht direkt, weil $(b_n)$ nicht konvergieren muss.'''},
   {'level': 3, 'title': r'''Indexverschiebung''',
    'statement': r'''Es sei $(a_n)$ eine Folge mit $a_n\to a$. Zeigen Sie, dass dann auch $a_{n+1}\to a$ und $a_{2n}\to a$ gilt.''',
    'hint': r'''Nimm das $n_0$ aus der Definition für $(a_n)$. Für welche $n$ ist dann $n+1\ge n_0$ bzw.\ $2n\ge n_0$?''',
    'solution': r'''Sei $\varepsilon>0$ und $n_0$ mit $|a_n-a|<\varepsilon$ für $n\ge n_0$. Für $n\ge n_0$ ist auch $n+1\ge n_0$ und $2n\ge n\ge n_0$, also $|a_{n+1}-a|<\varepsilon$ und $|a_{2n}-a|<\varepsilon$.'''},
   {'level': 4, 'title': r'''Weg von der Null''',
    'statement': r'''Es sei $(a_n)$ eine Folge mit $a_n\to a$ und $a>0$. Zeigen Sie, dass ein $n_0\in\N$ existiert mit $a_n>\frac a2$ für alle $n\ge n_0$.''',
    'hint': r'''Def.~3.3 mit $\varepsilon = \frac a2$.''',
    'solution': r'''Mit $\varepsilon = \frac a2$ gibt es $n_0$ mit $|a_n-a|<\frac a2$ für $n\ge n_0$, also $a_n>a-\frac a2 = \frac a2$.\\
\emph{Wofür man das braucht:} Satz~3.7\,(3) (Kehrwert) und Wurzel-Aufgaben. Man weiß dann, dass man ab $n_0$ nicht durch $0$ teilt.'''},
   {'level': 4, 'title': r'''Exponentiell schlägt linear''',
    'statement': r'''Zeigen Sie, dass $\bigl(\frac n{2^n}\bigr)$ eine Nullfolge ist.''',
    'hint': r'''Binomischer Lehrsatz: $2^n = (1+1)^n\ge\binom n2 = \frac{n(n-1)}2$ für $n\ge2$.''',
    'solution': r'''Für $n\ge2$: $2^n = \sum_k\binom nk\ge\binom n2 = \frac{n(n-1)}2$, also $0<\frac n{2^n}\le\frac{2}{n-1}$.\\
Zu $\varepsilon>0$ wähle $n_0\ge2$ mit $n_0-1>\frac2\varepsilon$. Für $n\ge n_0$: $\frac n{2^n}\le\frac2{n-1}\le\frac2{n_0-1}<\varepsilon$.'''},
  ]},

 {'id': 'ana-monoton', 'course': 'ana', 'week': 8, 'title': r'''Monotone Folgen, uneigentliche Konvergenz, Teilfolgen''',
  'intro': r'''Werkzeuge: Def.~3.10, Satz~3.11, Def.~3.12, Satz~3.13, Kor.~3.14, Def.~3.15. \emph{Faustregel:} Ist eine Folge monoton und beschränkt, ist sie konvergent (Kor.~3.14). Den Grenzwert findet man dann oft, indem man in der Rekursion auf beiden Seiten zum Limes übergeht.''',
  'tasks': [
   {'level': 1, 'title': r'''Monoton und beschränkt''',
    'statement': r'''Zeigen Sie, dass die Folge $(a_n)$ mit $a_n = \frac n{n+1}$ streng monoton wachsend und beschränkt ist. Folgern Sie mit Korollar~3.14, dass $(a_n)$ konvergiert, und bestimmen Sie den Grenzwert.''',
    'hint': r'''$a_{n+1}-a_n$ auf einen Bruch bringen. Für den Grenzwert durch $n$ kürzen (Satz~3.7).''',
    'solution': r'''$a_{n+1}-a_n = \frac{n+1}{n+2}-\frac n{n+1} = \frac{(n+1)^2-n(n+2)}{(n+1)(n+2)} = \frac1{(n+1)(n+2)}>0$, also streng monoton wachsend.\\
Beschränkt: $0<a_n<1$, da $0<n<n+1$. Nach Kor.~3.14 konvergiert $(a_n)$. Grenzwert: $a_n = \frac1{1+\frac1n}\to\frac1{1+0} = 1$ (Satz~3.7).'''},
   {'level': 1, 'title': r'''Uneigentliche Konvergenz direkt''',
    'statement': r'''Zeigen Sie mithilfe von Definition~3.10, dass $\lim\limits_{n\to\infty}\sqrt n = +\infty$ gilt.''',
    'hint': r'''Zu $c\in\R$ ein $n_0$ mit $n_0>c^2$ wählen (Archimedes). Für $c\le0$ ist nichts zu tun. Monotonie der Wurzel: Lemma~2.21.''',
    'solution': r'''Sei $c\in\R$. Ist $c\le0$, so gilt $\sqrt n\ge1>c$ für alle $n$, nimm $n_0 = 1$.\\
Ist $c>0$, wähle $n_0\in\N$ mit $n_0>c^2$ (Archimedes). Für $n\ge n_0$ gilt $n>c^2$, also nach Lemma~2.21 (Kontraposition, beide Seiten $\ge0$) $\sqrt n>c$. Also $\sqrt n\to+\infty$.'''},
   {'level': 2, 'title': r'''Zulässige Indexfolgen''',
    'statement': r'''Es sei $(a_n)_{n\in\N}$ eine Folge. Für welche der folgenden Indexfolgen $(n_k)_{k\in\N}$ ist $(a_{n_k})_k$ im Sinne von Definition~3.15 eine Teilfolge von $(a_n)$? Begründen Sie Ihre Antwort.
\begin{enumerate}[label=(\alph*)]
\item $n_k = k^2$,
\item $n_k = 2k-1$,
\item $n_k = \lfloor k/2\rfloor+1$ (dabei ist $\lfloor x\rfloor$ die größte ganze Zahl $\le x$),
\item $n_k = 2^k$.
\end{enumerate}''',
    'hint': r'''Def.~3.15 verlangt: $n_k\in\N$ und $(n_k)$ \emph{streng} monoton wachsend. Bei (c) die ersten Werte ausrechnen.''',
    'solution': r'''(a) Ja: $(k+1)^2-k^2 = 2k+1>0$. (b) Ja: $n_{k+1}-n_k = 2>0$, und $2k-1\ge1$. (d) Ja: $2^{k+1} = 2\cdot2^k>2^k$.\\
(c) Nein: $n_1 = 1$, $n_2 = 2$, $n_3 = 2$. Also ist $(n_k)$ nicht streng monoton wachsend; das Glied $a_2$ würde doppelt ausgewählt.'''},
   {'level': 2, 'title': r'''Rechnen in $\overline\R$''',
    'statement': r'''Man bestimme (mit Begründung durch Satz~3.11) die folgenden Grenzwerte in $\overline\R$:
\begin{enumerate}[label=(\alph*)]
\item $\displaystyle\lim_{n\to\infty}\frac{n^2+1}{n+1}$,
\item $\displaystyle\lim_{n\to\infty}\bigl(2n-\sqrt n\bigr)$,
\item $\displaystyle\lim_{n\to\infty}\frac1{n-n^2}$.
\end{enumerate}''',
    'hint': r'''Bei (b) steht zunächst „$\infty-\infty$“ da, das ist nicht definiert. Erst ausklammern, sodass ein Produkt entsteht. Für (b) braucht man $\sqrt n\to\infty$ (Stufe~1).''',
    'solution': r'''(a) $\frac{n^2+1}{n+1} = n\cdot\frac{1+\frac1{n^2}}{1+\frac1n}$. Der zweite Faktor geht gegen $1$ (Satz~3.7), also nach Satz~3.11\,(3): $\infty\cdot1 = +\infty$.\\
(b) $2n-\sqrt n = \sqrt n\,(2\sqrt n-1)$. Es gilt $\sqrt n\to\infty$ und $2\sqrt n-1\to2\cdot\infty-1 = \infty$ (Satz~3.11\,(1), (3)), also das Produkt $\to\infty\cdot\infty = +\infty$.\\
(c) $n-n^2 = n(1-n)\to\infty\cdot(-\infty) = -\infty$, und $n-n^2\neq0$ für $n\ge2$, also für fast alle $n$. Nach Satz~3.11\,(4): $\frac1{n-n^2}\to\frac1{-\infty} = 0$.'''},
   {'level': 3, 'title': r'''Kehrwert und $+\infty$''',
    'statement': r'''Es sei $(a_n)$ eine Folge mit $a_n>0$ für alle $n\in\N$. Zeigen Sie:
\[ \lim_{n\to\infty}a_n = +\infty\iff\lim_{n\to\infty}\frac1{a_n} = 0. \]
Zeigen Sie außerdem an einem Beispiel, dass auf die Voraussetzung $a_n>0$ nicht verzichtet werden kann.''',
    'hint': r'''„$\Rightarrow$“: Def.~3.10 mit $c = \frac1\varepsilon$. „$\Leftarrow$“: Für $c\le0$ ist nichts zu tun, für $c>0$ Def.~3.3 mit $\varepsilon = \frac1c$. Gegenbeispiel: Vorzeichen wechseln lassen.''',
    'solution': r'''„$\Rightarrow$“: Sei $\varepsilon>0$. Zu $c := \frac1\varepsilon$ gibt es $n_0$ mit $a_n>\frac1\varepsilon$ für $n\ge n_0$. Dann $0<\frac1{a_n}<\varepsilon$, also $\bigl|\frac1{a_n}-0\bigr|<\varepsilon$.\\
„$\Leftarrow$“: Sei $c\in\R$. Ist $c\le0$, gilt $a_n>0\ge c$ für alle $n$. Ist $c>0$, gibt es $n_0$ mit $\frac1{a_n}<\frac1c$ für $n\ge n_0$. Da $a_n>0$ und $c>0$, folgt $a_n>c$.\\
Gegenbeispiel: $a_n = (-1)^n\,n$. Dann $\bigl|\frac1{a_n}\bigr| = \frac1n\to0$, aber $(a_n)$ ist nicht uneigentlich konvergent (Beispiel~(2) nach Def.~3.10).'''},
   {'level': 3, 'title': r'''Rekursive Folge''',
    'statement': r'''Die Folge $(x_n)$ sei rekursiv definiert durch
\[ x_1 = 0,\qquad x_{n+1} = \frac{x_n^2+1}2\quad(n\in\N). \]
Zeigen Sie, dass $(x_n)$ konvergiert, und bestimmen Sie den Grenzwert.''',
    'hint': r'''Wie beim Heron-Verfahren: (1) $0\le x_n\le1$ per Induktion, (2) $x_{n+1}-x_n$ ist ein Quadrat (bis auf Faktor), (3) Kor.~3.14, (4) Grenzwertgleichung.''',
    'solution': r'''(1) $0\le x_n\le1$ per Induktion: $x_1 = 0$. Gilt $0\le x_n\le1$, dann $0\le x_n^2\le1$, also $\frac12\le x_{n+1}\le1$.\\
(2) $x_{n+1}-x_n = \frac{x_n^2-2x_n+1}2 = \frac{(x_n-1)^2}2\ge0$, also monoton wachsend.\\
(3) Nach Kor.~3.14 existiert $x := \lim x_n$.\\
(4) Da auch $x_{n+1}\to x$ (Indexverschiebung), liefert Satz~3.7: $x = \frac{x^2+1}2$, also $x^2-2x+1 = (x-1)^2 = 0$, d.\,h.\ $x = 1$.'''},
   {'level': 4, 'title': r'''Monotone Folge mit konvergenter Teilfolge (Abgabe-Niveau)''',
    'statement': r'''Es sei $(a_n)$ eine monoton wachsende Folge, und es gebe eine Teilfolge $(a_{n_k})_k$ mit $\lim\limits_{k\to\infty}a_{n_k} = a\in\R$. Zeigen Sie, dass dann auch $\lim\limits_{n\to\infty}a_n = a$ gilt.''',
    'hint': r'''Benutze $n_k\ge k$ (Ergänzung zu Def.~3.15). Zeige zuerst $a_n\le a$ für alle $n$ (Kor.~3.9 bzw.\ Satz~3.8 auf die Teilfolge anwenden). Dann Kor.~3.14 und aus dem Beweis von Satz~3.13: Der Grenzwert ist $\sup\{a_n\}$.''',
    'solution': r'''\textit{Schritt 1: $a_n\le a$ für alle $n$.} Sei $n\in\N$ fest. Für $k\ge n$ gilt $n_k\ge k\ge n$, also wegen Monotonie $a_n\le a_{n_k}$. Das gilt für fast alle $k$, also nach Satz~3.8 (mit der konstanten Folge $a_n$) $a_n\le\lim_k a_{n_k} = a$.\\
\textit{Schritt 2:} $(a_n)$ ist nach oben durch $a$ und nach unten durch $a_1$ beschränkt und monoton, also konvergent (Kor.~3.14) mit Grenzwert $L = \sup\{a_n\mid n\in\N\}$ (Beweis von Satz~3.13). Da $a$ eine obere Schranke ist: $L\le a$.\\
\textit{Schritt 3:} $a_{n_k}\le L$ für alle $k$, also nach Kor.~3.9 $a\le L$. Zusammen $L = a$.'''},
   {'level': 1, 'title': r'''Häufungswerte ablesen''',
    'statement': r'''Man bestimme alle Häufungswerte der Folge $(a_n)$ mit
\[ a_n = (-1)^n+\frac1n \]
sowie $\limsup\limits_{n\to\infty}a_n$ und $\liminf\limits_{n\to\infty}a_n$.''',
    'hint': r'''Gerade und ungerade Indizes getrennt betrachten (Satz~3.17).''',
    'solution': r'''Für gerade $n$ gilt $a_n = 1+\frac1n\to1$, für ungerade $n$ gilt $a_n = -1+\frac1n\to-1$. Nach Satz~3.17 sind $1$ und $-1$ Häufungswerte. Weitere gibt es nicht: Jede Teilfolge enthält unendlich viele gerade oder unendlich viele ungerade Indizes, und ein Häufungswert $a\neq\pm1$ hätte eine Umgebung, in der nur endlich viele Glieder liegen.\\
Nach Satz~3.19\,(4) ist $\limsup a_n = 1$ (größter Häufungswert) und $\liminf a_n = -1$ (kleinster).'''},
   {'level': 2, 'title': r'''$\limsup$ mit der Definition''',
    'statement': r'''Es sei $a_n = (-1)^n\bigl(1+\frac1n\bigr)$. Man bestimme $b_n = \sup\{a_k\mid k\ge n\}$ und berechne damit $\limsup\limits_{n\to\infty}a_n$ nach Def.~3.18.''',
    'hint': r'''Das Supremum des Rests ab $n$ wird vom ersten geraden Index $k\ge n$ angenommen.''',
    'solution': r'''Für gerade $k$ ist $a_k = 1+\frac1k>0$, für ungerade $k$ ist $a_k<0$. Die positiven Werte fallen in $k$. Also ist $b_n = 1+\frac1n$ für gerades $n$ und $b_n = 1+\frac1{n+1}$ für ungerades $n$. Damit
\[ \limsup_{n\to\infty}a_n = \inf_n b_n = 1. \]'''},
   {'level': 3, 'title': r'''Gegen $+\infty$ mit $\liminf$''',
    'statement': r'''Es sei $(a_n)$ eine Folge in $\R$. Zeigen Sie mithilfe von Satz~3.19:
\[ \liminf_{n\to\infty}a_n = +\infty\iff(a_n)\text{ konvergiert gegen }+\infty. \]''',
    'hint': r'''Satz~3.19\,(1) auf die Folge $(-a_n)$ anwenden und dann (3) benutzen.''',
    'solution': r'''Nach Satz~3.19\,(1) ist $\liminf a_n = -\limsup(-a_n)$. Also gilt
\[ \liminf a_n = +\infty\iff\limsup(-a_n) = -\infty\overset{3.19\,(3)}{\iff}-a_n\to-\infty\iff a_n\to+\infty. \]'''},
   {'level': 4, 'title': r'''$\limsup$ einer Summe (Abgabe-Niveau)''',
    'statement': r'''Es seien $(a_n)$ und $(b_n)$ beschränkte Folgen in $\R$. Zeigen Sie
\[ \limsup_{n\to\infty}(a_n+b_n)\le\limsup_{n\to\infty}a_n+\limsup_{n\to\infty}b_n \]
und geben Sie ein Beispiel an, in dem „$<$“ gilt.''',
    'hint': r'''Für $k\ge n$ gilt $a_k+b_k\le\sup_{j\ge n}a_j+\sup_{j\ge n}b_j$. Dann Supremum über $k\ge n$ und $n\to\infty$. Beispiel: zwei Folgen, die sich gegenseitig ausgleichen.''',
    'solution': r'''Setze $A_n := \sup_{k\ge n}a_k$, $B_n := \sup_{k\ge n}b_k$, $S_n := \sup_{k\ge n}(a_k+b_k)$. Für $k\ge n$ ist $a_k+b_k\le A_n+B_n$, also $S_n\le A_n+B_n$. Alle drei Folgen sind monoton fallend und beschränkt, also konvergent, mit Grenzwerten $\limsup(a_n+b_n)$, $\limsup a_n$, $\limsup b_n$ (Def.~3.18). Grenzübergang (Ungleichungen bleiben erhalten) liefert die Behauptung.\\
Beispiel: $a_n = (-1)^n$, $b_n = (-1)^{n+1}$. Dann $a_n+b_n = 0$, also $\limsup(a_n+b_n) = 0<1+1 = 2$.'''},
   {'level': 2, 'title': r'''Unbestimmte Produkte''',
    'statement': r'''Geben Sie Folgen $(a_n)$, $(b_n)$ mit $a_n\to+\infty$ und $b_n\to0$ an, so dass
\begin{enumerate}[label=(\alph*)]
\item $a_nb_n\to+\infty$,
\item $a_nb_n\to c$ für ein vorgegebenes $c\in\R$,
\item $(a_nb_n)$ beschränkt, aber nicht konvergent ist.
\end{enumerate}
Was sagt das über „$\infty\cdot0$“ in $\overline\R$?''',
    'hint': r'''Nimm $a_n = n$ und wähle $b_n$ passend: $\frac1{\sqrt n}$, $\frac cn$, $\frac{(-1)^n}n$.''',
    'solution': r'''(a) $a_n = n$, $b_n = \frac1{\sqrt n}$: $a_nb_n = \sqrt n\to\infty$. (b) $a_n = n$, $b_n = \frac cn$: $a_nb_n = c$. (c) $a_n = n$, $b_n = \frac{(-1)^n}n$: $a_nb_n = (-1)^n$.\\
Also lässt sich „$\infty\cdot0$“ nicht sinnvoll definieren. Deshalb fehlt dieser Fall in den Rechenregeln von Satz~3.11.'''},
  ]},
 {'id': 'ana-cauchy', 'course': 'ana', 'week': 9, 'title': r'''Bolzano-Weierstraß, Cauchyfolgen, komplexe Folgen, erste Reihen''',
  'intro': r'''Werkzeuge: Satz~3.21 (Bolzano-Weierstraß), Def.~3.22, Satz~3.23, Satz~3.25, Satz~4.4, Kor.~4.5, Satz~4.6, Reihen: Satz~5.1, Satz~5.2, Satz~5.3. \emph{Faustregel:} Um Konvergenz ohne bekannten Grenzwert zu zeigen, zeige die Cauchy-Bedingung.''',
  'tasks': [
   {'level': 1, 'title': r'''Rechnen in $\C$''',
    'statement': r'''Bestimmen Sie Real- und Imaginärteil sowie den Betrag von $z = \dfrac{1+2i}{2-i}$.''',
    'hint': r'''Mit dem konjugiert Komplexen des Nenners erweitern.''',
    'solution': r'''$z = \dfrac{(1+2i)(2+i)}{(2-i)(2+i)} = \dfrac{2+i+4i+2i^2}{5} = \dfrac{5i}5 = i$. Also $\operatorname{Re}z = 0$, $\operatorname{Im}z = 1$, $|z| = 1$.\\
Kontrolle: $|z| = \frac{|1+2i|}{|2-i|} = \frac{\sqrt5}{\sqrt5} = 1$.'''},
   {'level': 1, 'title': r'''Komplexe Folge''',
    'statement': r'''Untersuchen Sie die komplexe Folge $z_n = \dfrac{n+i}{n}+\dfrac{i^n}{n^2}$ auf Konvergenz und bestimmen Sie gegebenenfalls den Grenzwert.''',
    'hint': r'''Eine komplexe Folge konvergiert genau dann, wenn Real- und Imaginärteil konvergieren (Satz~4.4). Oder direkt mit $|i^n| = 1$.''',
    'solution': r'''$z_n = 1+\frac in+\frac{i^n}{n^2}$. Es gilt $\bigl|\frac in\bigr| = \frac1n\to0$ und $\bigl|\frac{i^n}{n^2}\bigr| = \frac1{n^2}\to0$. Also $|z_n-1|\le\frac1n+\frac1{n^2}\to0$ und $z_n\to1$.'''},
   {'level': 2, 'title': r'''Keine Cauchyfolge''',
    'statement': r'''Zeigen Sie direkt mit Def.~3.22, dass $a_n = (-1)^n$ keine Cauchyfolge ist. Formulieren Sie dazu zuerst die Verneinung der Cauchy-Bedingung.''',
    'hint': r'''Verneinung: Es gibt ein $\varepsilon>0$, so dass es zu jedem $N$ Indizes $m,n\ge N$ mit $|a_m-a_n|\ge\varepsilon$ gibt.''',
    'solution': r'''\emph{Verneinung:} $\exists\,\varepsilon>0\ \forall N\ \exists\,m,n\ge N:\ |a_m-a_n|\ge\varepsilon$.\\
Wähle $\varepsilon = 1$. Zu beliebigem $N$ nimm $n = 2N$ und $m = 2N+1$. Dann $|a_m-a_n| = |-1-1| = 2\ge1$. Also ist $(a_n)$ keine Cauchyfolge.'''},
   {'level': 2, 'title': r'''Bolzano-Weierstraß anwenden''',
    'statement': r'''Zeigen Sie, dass die Folge $a_n = \sin(n)+\dfrac{(-1)^n}{n}$ eine konvergente Teilfolge besitzt. Können Sie den Grenzwert angeben?''',
    'hint': r'''Beschränktheit genügt (Satz~3.21). Den Grenzwert liefert der Satz nicht.''',
    'solution': r'''$|a_n|\le1+1 = 2$, also ist $(a_n)$ beschränkt und besitzt nach Bolzano-Weierstraß (Satz~3.21) eine konvergente Teilfolge. Der Satz ist ein reiner Existenzsatz: Welcher Grenzwert, verrät er nicht.'''},
   {'level': 3, 'title': r'''Produkt von Cauchyfolgen''',
    'statement': r'''Seien $(a_n)$ und $(b_n)$ Cauchyfolgen in $\R$. Zeigen Sie direkt mit Def.~3.22 (ohne Satz~3.25 zu benutzen), dass auch $(a_nb_n)$ eine Cauchyfolge ist.''',
    'hint': r'''Zuerst: Cauchyfolgen sind beschränkt (wie bei konvergenten Folgen, mit $\varepsilon = 1$). Dann $a_mb_m-a_nb_n = a_m(b_m-b_n)+b_n(a_m-a_n)$.''',
    'solution': r'''\emph{Beschränktheit:} Zu $\varepsilon = 1$ gibt es $N_0$ mit $|a_n-a_{N_0}|<1$ für $n\ge N_0$. Also $|a_n|\le\max\{|a_1|,\dots,|a_{N_0}|,|a_{N_0}|+1\} =: A$. Genauso $|b_n|\le B$.\\
\emph{Cauchy:} $|a_mb_m-a_nb_n|\le|a_m||b_m-b_n|+|b_n||a_m-a_n|\le A|b_m-b_n|+B|a_m-a_n|$.\\
Zu $\varepsilon>0$ wähle $N$ so, dass $|a_m-a_n|<\frac\varepsilon{2B+1}$ und $|b_m-b_n|<\frac\varepsilon{2A+1}$ für $m,n\ge N$. Dann ist $|a_mb_m-a_nb_n|<\varepsilon$.'''},
   {'level': 4, 'title': r'''Monotone Teilfolge (Abgabe-Niveau)''',
    'statement': r'''Zeigen Sie: Jede reelle Folge besitzt eine monotone (wachsende oder fallende) Teilfolge. Folgern Sie daraus mit Kor.~3.14 erneut den Satz von Bolzano-Weierstraß (Satz~3.21).''',
    'hint': r'''Nenne $n$ eine „Gipfelstelle“, wenn $a_n\ge a_m$ für alle $m>n$. Unterscheide: unendlich viele Gipfelstellen oder nur endlich viele.''',
    'solution': r'''\emph{Unendlich viele Gipfelstellen} $n_1<n_2<\dots$: Dann $a_{n_1}\ge a_{n_2}\ge\dots$, eine fallende Teilfolge.\\
\emph{Endlich viele:} Ab einem $N$ ist keine Stelle mehr Gipfel. Zu $n_1 = N$ gibt es also $n_2>n_1$ mit $a_{n_2}>a_{n_1}$, dazu $n_3>n_2$ mit $a_{n_3}>a_{n_2}$, und so weiter. Das ist eine (streng) wachsende Teilfolge.\\
\emph{Bolzano-Weierstraß:} Ist $(a_n)$ beschränkt, so auch die monotone Teilfolge. Nach Kor.~3.14 konvergiert sie.'''},
   {'level': 1, 'title': r'''Reihen: notwendiges Kriterium''',
    'statement': r'''Zeigen Sie, dass die Reihen
\begin{enumerate}[label=(\alph*)]
\item $\displaystyle\sum_{n=1}^\infty\frac n{2n+1}$
\item $\displaystyle\sum_{n=0}^\infty i^n$
\end{enumerate}
divergent sind.''',
    'hint': r'''Satz~5.1: Konvergiert $\sum a_n$, so ist $(a_n)$ eine Nullfolge. Prüfe also, ob die Summanden gegen $0$ gehen.''',
    'solution': r'''(a) $\frac n{2n+1} = \frac1{2+\frac1n}\to\frac12\neq0$. Die Summanden bilden keine Nullfolge, nach Satz~5.1 divergiert die Reihe.\\
(b) $|i^n-0| = |i|^n = 1$ für alle $n$. Also ist $(i^n)$ keine Nullfolge (für $\varepsilon = 1$ liegt kein Glied in $U_1(0)$), und die Reihe divergiert nach Satz~5.1. Das ist der Fall $|q| = 1$ der geometrischen Reihe.'''},
   {'level': 3, 'title': r'''Harmonische Reihe mit dem Cauchykriterium''',
    'statement': r'''Zeigen Sie mit dem Cauchykriterium für Reihen (Satz~5.3), dass $\displaystyle\sum_{n=1}^\infty\frac1n$ divergiert, obwohl $\frac1n\to0$.''',
    'hint': r'''Schätze den Block $\frac1{n+1}+\dots+\frac1{2n}$ nach unten ab. Jeder der $n$ Summanden ist mindestens $\frac1{2n}$.''',
    'solution': r'''Für alle $n$ gilt
\[ \sum_{k=n+1}^{2n}\frac1k\ \ge\ n\cdot\frac1{2n} = \frac12 . \]
Das Cauchykriterium verlangt: Zu $\varepsilon = \frac12$ gibt es ein $N$ mit $\bigl|\sum_{k=n+1}^m\frac1k\bigr|<\frac12$ für alle $m>n\ge N$. Mit $m = 2n$ ist das verletzt. Also divergiert die Reihe.\\
\emph{Merke:} $a_n\to0$ ist nur notwendig (Satz~5.2), nicht hinreichend.'''},
   {'level': 3, 'title': r'''Teleskopreihe''',
    'statement': r'''Zeigen Sie, dass die Reihe $\displaystyle\sum_{k=2}^\infty\frac1{k^2-1}$ konvergiert, und bestimmen Sie ihren Wert.''',
    'hint': r'''$k^2-1 = (k-1)(k+1)$. Partialbruchzerlegung $\frac1{k^2-1} = \frac A{k-1}+\frac B{k+1}$, dann wie im Beispiel $\sum\frac1{n(n+1)} = 1$ aus der Vorlesung. Achtung: Hier heben sich Terme im Abstand $2$ weg.''',
    'solution': r'''Es ist $\frac1{k^2-1} = \frac12\Bigl(\frac1{k-1}-\frac1{k+1}\Bigr)$. Für $n\ge2$:
\[
S_n = \sum_{k=2}^n\frac1{k^2-1} = \frac12\Bigl(\sum_{k=1}^{n-1}\frac1k-\sum_{k=3}^{n+1}\frac1k\Bigr) = \frac12\Bigl(1+\frac12-\frac1n-\frac1{n+1}\Bigr).
\]
(Die Terme $\frac13,\dots,\frac1{n-1}$ kommen in beiden Summen vor.) Wegen $\frac1n\to0$ und $\frac1{n+1}\to0$ folgt $S_n\to\frac12\cdot\frac32 = \frac34$.\\
\emph{Probe:} $S_2 = \frac13$ und $\frac12\bigl(\frac32-\frac12-\frac13\bigr) = \frac13$. ✓'''},
  ]},

 {'id': 'lag-basis', 'course': 'lag', 'week': 6, 'title': r'''Basen und Dimension''',
  'intro': r'''Werkzeuge: Lemma~3.38, Prop.~3.39, Austauschsatz~3.40, Kor.~3.48. \emph{Faustregel:} Kennst du die Dimension, reicht \emph{eine} Eigenschaft (linear unabhängig \emph{oder} EZS).''',
  'tasks': [
   {'level': 1, 'title': r'''Basis von $\R^2$''',
    'statement': r'''Ist
\[ \left(\begin{pmatrix}1\\2\end{pmatrix},\begin{pmatrix}3\\4\end{pmatrix}\right) \]
eine Basis des $\R$-Vektorraums $\R^2$? Begründen Sie Ihre Antwort.''',
    'hint': r'''Lineare Unabhängigkeit prüfen, dann Kor.~3.48\,c).''',
    'solution': r'''$\lambda\begin{pmatrix}1\\2\end{pmatrix}+\mu\begin{pmatrix}3\\4\end{pmatrix} = 0$ heißt $\lambda+3\mu = 0$, $2\lambda+4\mu = 0$. Aus der ersten: $\lambda = -3\mu$, eingesetzt: $-2\mu = 0$, also $\mu = \lambda = 0$. Linear unabhängig, $2 = \dim\R^2$ Vektoren, also nach Kor.~3.48\,c) eine Basis.'''},
   {'level': 1, 'title': r'''Abhängigkeit erkennen''',
    'statement': r'''Sind die Vektoren
\[ \begin{pmatrix}1\\0\\1\end{pmatrix},\quad\begin{pmatrix}0\\1\\1\end{pmatrix},\quad\begin{pmatrix}1\\1\\2\end{pmatrix}\in\R^3 \]
linear unabhängig?''',
    'hint': r'''Addiere die ersten beiden.''',
    'solution': r'''Nein: $v_1+v_2-v_3 = 0$ ist eine nicht-triviale Linearkombination der $0$.'''},
   {'level': 2, 'title': r'''Basisergänzung''',
    'statement': r'''Ergänzen Sie die Familie
\[ \left(\begin{pmatrix}1\\1\\0\end{pmatrix},\begin{pmatrix}0\\1\\1\end{pmatrix}\right) \]
zu einer Basis von $\R^3$ und begründen Sie, dass es sich um eine Basis handelt.''',
    'hint': r'''Probiere einen Einheitsvektor, z.\,B.\ $e_1$, und prüfe lineare Unabhängigkeit.''',
    'solution': r'''Mit $e_1$: $\lambda(1,1,0)+\mu(0,1,1)+\nu(1,0,0) = 0$ liefert $z$: $\mu = 0$; $y$: $\lambda+\mu = 0\Rightarrow\lambda = 0$; $x$: $\lambda+\nu = 0\Rightarrow\nu = 0$. Linear unabhängig und $3 = \dim\R^3$ Vektoren, also Basis (Kor.~3.48\,c)).'''},
   {'level': 2, 'title': r'''Dimension eines Unterraums''',
    'statement': r'''Bestimmen Sie eine Basis und die Dimension des Unterraums
\[ U = \bigl\{(x,y,z)^T\in\R^3 \bigm| x+y+z = 0\bigr\}\subseteq\R^3. \]''',
    'hint': r'''$z$ ist durch $x$ und $y$ festgelegt. Schreibe einen allgemeinen Vektor aus $U$ als Linearkombination.''',
    'solution': r'''$(x,y,z)^T\in U\iff z = -x-y$, also $(x,y,-x-y)^T = x(1,0,-1)^T+y(0,1,-1)^T$. Die beiden Vektoren erzeugen $U$ und sind linear unabhängig (erste zwei Koordinaten). Basis $\bigl((1,0,-1)^T,(0,1,-1)^T\bigr)$, $\dim U = 2$.'''},
   {'level': 3, 'title': r'''Wahr oder falsch?''',
    'statement': r'''Seien $K$ ein Körper, $V$ ein $K$-Vektorraum mit $\dim_KV = 3$ und $v_1,\dots,v_4\in V$. Welche der folgenden Aussagen sind stets wahr? Begründen Sie Ihre Antwort.
\begin{enumerate}[label=\alph*)]
\item $(v_1,\dots,v_4)$ ist linear abhängig.
\item $(v_1,v_2)$ ist kein Erzeugendensystem von $V$.
\item Ist $(v_1,v_2,v_3)$ ein Erzeugendensystem von $V$, so ist $(v_1,v_2,v_3)$ eine Basis von $V$.
\item Je drei der vier Vektoren bilden eine Basis von $V$.
\end{enumerate}''',
    'hint': r'''Kor.~3.48 Teil für Teil. Für (d) ein konkretes Gegenbeispiel im $\R^3$.''',
    'solution': r'''(a) wahr, Kor.~3.48\,a). (b) wahr, Kor.~3.48\,b). (c) wahr, Kor.~3.48\,d).\\
(d) falsch: $e_1,e_2,e_3,e_1+e_2$ in $\R^3$. Dann ist $(e_1,e_2,e_1+e_2)$ linear abhängig.'''},
   {'level': 3, 'title': r'''$\C$ über $\R$''',
    'statement': r'''Zeigen Sie, dass $\dim_\R\C = 2$ gilt.''',
    'hint': r'''Kandidat $(1,i)$. Zwei Eigenschaften prüfen oder eine plus Dimensionsargument.''',
    'solution': r'''EZS: Jedes $z\in\C$ ist $z = a\cdot1+b\cdot i$ mit $a,b\in\R$.\\
Linear unabhängig: $a+bi = 0$ mit $a,b\in\R$ heißt Real- und Imaginärteil $0$, also $a = b = 0$. Also ist $(1,i)$ Basis, $\dim_\R\C = 2$.'''},
   {'level': 4, 'title': r'''Gleiche Dimension (Abgabe-Niveau)''',
    'statement': r'''Seien $K$ ein Körper, $V$ ein endlich-dimensionaler $K$-Vektorraum und $U\subseteq W\subseteq V$ Unterräume mit $\dim_KU = \dim_KW$. Zeigen Sie, dass $U = W$ gilt. Folgern Sie: Ist $U\subsetneq V$ ein echter Unterraum, so gilt $\dim_KU<\dim_KV$.''',
    'hint': r'''Kor.~3.49 mit $W$ als „großem“ Raum. Ist $W$ endlich-dimensional?''',
    'solution': r'''$W$ ist als Unterraum von $V$ endlich-dimensional (Kor.~3.49). Wende Kor.~3.49 auf $U\subseteq W$ an: $\dim U = \dim W\Rightarrow U = W$.\\
Folgerung: Nach Kor.~3.49 ist $\dim U\le\dim V$. Wäre $\dim U = \dim V$, dann $U = V$ (Teil 1 mit $W = V$). Widerspruch zu $U\subsetneq V$.'''},
   {'level': 4, 'title': r'''Austauschlemma''',
    'statement': r'''Seien $K$ ein Körper, $V$ ein $K$-Vektorraum, $(v_1,\dots,v_n)$ eine Basis von $V$ und $w = \sum_{i=1}^n\lambda_iv_i$ mit $\lambda_1\neq0$. Zeigen Sie, dass $(w,v_2,\dots,v_n)$ eine Basis von $V$ ist.''',
    'hint': r'''Lineare Unabhängigkeit zeigen: Ansatz $\mu w+\sum_{i\ge2}\mu_iv_i = 0$, $w$ einsetzen, nach $v_i$ sortieren. Dann Kor.~3.48\,c).''',
    'solution': r'''Sei $\mu w+\sum_{i=2}^n\mu_iv_i = 0$. Einsetzen: $\mu\lambda_1v_1+\sum_{i=2}^n(\mu\lambda_i+\mu_i)v_i = 0$. Da $(v_i)$ linear unabhängig: $\mu\lambda_1 = 0$, wegen $\lambda_1\neq0$ also $\mu = 0$, dann $\mu_i = 0$. Linear unabhängig mit $n = \dim V$ Vektoren, also Basis (Kor.~3.48\,c)).'''},
  ]},

 {'id': 'lag-zorn-rang', 'course': 'lag', 'week': 8, 'title': r'''Ordnungen, Zorn und Dimensionsformel''',
  'intro': r'''Werkzeuge: Def.~3.52, Def.~3.54, Lemma von Zorn, Satz~3.56, Satz~3.61 (Rangsatz), Prop.~3.11 ($\varphi$ injektiv $\iff\Kern\varphi = 0$), Kor.~3.49. \emph{Faustregel:} Kennt man zwei der drei Zahlen $\dim\Kern\varphi$, $\dim\Bild\varphi$, $\dim V$, kennt man die dritte.''',
  'tasks': [
   {'level': 1, 'title': r'''Produktordnung''',
    'statement': r'''Auf $\R^2$ sei die Relation
\[ (x_1,y_1)\le(x_2,y_2)\ :\iff\ x_1\le x_2\ \text{und}\ y_1\le y_2 \]
gegeben. Zeigen Sie, dass $\le$ eine partielle Ordnung ist. Ist sie eine totale Ordnung?''',
    'hint': r'''Reflexiv, transitiv, antisymmetrisch jeweils komponentenweise auf die Ordnung von $\R$ zurückführen. Für „total“ zwei Punkte suchen, die sich „kreuzen“.''',
    'solution': r'''Reflexiv: $x\le x$, $y\le y$. Transitiv: Aus $x_1\le x_2\le x_3$ und $y_1\le y_2\le y_3$ folgt $x_1\le x_3$, $y_1\le y_3$. Antisymmetrisch: Aus $x_1\le x_2$, $x_2\le x_1$ folgt $x_1 = x_2$, ebenso $y_1 = y_2$.\\
Nicht total: $(1,0)\not\le(0,1)$ (da $1\not\le0$) und $(0,1)\not\le(1,0)$ (da $1\not\le0$).'''},
   {'level': 1, 'title': r'''Rangsatz direkt''',
    'statement': r'''Es sei
\[ \varphi\colon\R^4\to\R^2,\quad\begin{pmatrix}x_1\\x_2\\x_3\\x_4\end{pmatrix}\mapsto\begin{pmatrix}x_1+x_2\\x_3+x_4\end{pmatrix}. \]
Bestimmen Sie $\dim_\R\Bild\varphi$ und mit Satz~3.61 $\dim_\R\Kern\varphi$.''',
    'hint': r'''Wie in Bsp.~3.62: Urbilder von $e_1$ und $e_2$ angeben.''',
    'solution': r'''$\varphi(e_1) = \begin{pmatrix}1\\0\end{pmatrix}$, $\varphi(e_3) = \begin{pmatrix}0\\1\end{pmatrix}$. Also liegen beide Standardbasisvektoren von $\R^2$ im Bild, $\varphi$ ist surjektiv und $\dim\Bild\varphi = 2$. Nach Satz~3.61: $\dim\Kern\varphi = 4-2 = 2$.\\
(Probe: $\Kern\varphi = \bigl\langle(1,-1,0,0)^T,(0,0,1,-1)^T\bigr\rangle$.)'''},
   {'level': 2, 'title': r'''Maximal, aber nicht größtes''',
    'statement': r'''Es sei $M = \{A\subseteq\{1,2,3\}\mid |A|\le2\}$, partiell geordnet durch $\subseteq$.
\begin{enumerate}[label=\alph*)]
\item Bestimmen Sie alle maximalen Elemente von $M$.
\item Besitzt $M$ ein größtes Element, d.\,h.\ ein $G\in M$ mit $A\subseteq G$ für alle $A\in M$?
\item Geben Sie eine Kette in $M$ mit drei Elementen an.
\end{enumerate}''',
    'hint': r'''Def.~3.54\,(c): $m$ maximal heißt, aus $m\subseteq X\in M$ folgt $m = X$. Ein größtes Element müsste alle einelementigen Mengen enthalten.''',
    'solution': r'''a) Die zweielementigen Mengen $\{1,2\},\{1,3\},\{2,3\}$: Jede echte Obermenge hat $3$ Elemente, liegt also nicht in $M$. Mengen mit höchstens einem Element sind nicht maximal (z.\,B.\ $\{1\}\subsetneq\{1,2\}$, $\emptyset\subsetneq\{1\}$).\\
b) Nein: Ein größtes $G$ müsste $\{1\},\{2\},\{3\}$ enthalten, also $G\supseteq\{1,2,3\}$, aber $|G|\le2$.\\
c) $\emptyset\subseteq\{1\}\subseteq\{1,2\}$.'''},
   {'level': 2, 'title': r'''Dimension verbietet''',
    'statement': r'''Zeigen Sie mit Satz~3.61:
\begin{enumerate}[label=\alph*)]
\item Es gibt keine injektive $\R$-lineare Abbildung $\R^3\to\R^2$.
\item Es gibt keine surjektive $\R$-lineare Abbildung $\R^2\to\R^3$.
\end{enumerate}''',
    'hint': r'''a) Injektiv heißt $\Kern = 0$ (Prop.~3.11). Wie groß wäre dann das Bild? b) $\dim\Bild\varphi\le\dim V$.''',
    'solution': r'''a) Ist $\varphi\colon\R^3\to\R^2$ injektiv, so $\Kern\varphi = 0$ (Prop.~3.11), also $\dim\Bild\varphi = 3-0 = 3$. Aber $\Bild\varphi\subseteq\R^2$, also $\dim\Bild\varphi\le2$ (Kor.~3.49). Widerspruch.\\
b) Für $\varphi\colon\R^2\to\R^3$ gilt $\dim\Bild\varphi = 2-\dim\Kern\varphi\le2<3 = \dim\R^3$, also $\Bild\varphi\neq\R^3$.'''},
   {'level': 3, 'title': r'''Mit Parameter''',
    'statement': r'''Für $t\in\R$ sei
\[ \varphi_t\colon\R^3\to\R^3,\quad\begin{pmatrix}x\\y\\z\end{pmatrix}\mapsto\begin{pmatrix}x+y\\y+z\\x+tz\end{pmatrix}. \]
Bestimmen Sie in Abhängigkeit von $t$ eine Basis von $\Kern\varphi_t$ sowie $\dim_\R\Bild\varphi_t$. Für welche $t$ ist $\varphi_t$ surjektiv?''',
    'hint': r'''Kern: Aus den ersten beiden Gleichungen $x$ und $z$ durch $y$ ausdrücken, in die dritte einsetzen. Fallunterscheidung. Dann Satz~3.61 und Kor.~3.49.''',
    'solution': r'''$\varphi_t(x,y,z)^T = 0$: Aus $x+y = 0$, $y+z = 0$ folgt $x = -y$, $z = -y$. Dritte Gleichung: $-y-ty = -(1+t)y = 0$.\\
\textit{Fall $t\neq-1$:} $y = 0$, also $\Kern\varphi_t = 0$ (Basis: leere Familie), $\dim\Bild\varphi_t = 3-0 = 3$. Nach Kor.~3.49 ist $\Bild\varphi_t = \R^3$, also surjektiv.\\
\textit{Fall $t = -1$:} $y$ beliebig, $\Kern\varphi_{-1} = \bigl\langle(-1,1,-1)^T\bigr\rangle$ mit Basis $\bigl((-1,1,-1)^T\bigr)$, $\dim\Bild\varphi_{-1} = 3-1 = 2$, nicht surjektiv.\\
Also: $\varphi_t$ surjektiv $\iff t\neq-1$.'''},
   {'level': 3, 'title': r'''Warum eine Kette?''',
    'statement': r'''Im Beweis von Satz~3.56 wird gezeigt, dass die Vereinigung einer \emph{Kette} $N\subseteq M$ wieder in $M$ liegt. Zeigen Sie an einem Beispiel, dass dies für beliebige Teilmengen von $M$ falsch ist: Geben Sie einen $\R$-Vektorraum $V$, eine Familie $(w_j)_{j\in J}$ (mit $I = \emptyset$) und $A,B\in M$ an mit $A\cup B\notin M$.''',
    'hint': r'''Mit $I = \emptyset$ ist $M = \{A\subseteq J\mid(w_j)_{j\in A}\text{ linear unabhängig}\}$. Im $\R^2$ sind drei Vektoren immer linear abhängig.''',
    'solution': r'''$V = \R^2$, $J = \{1,2,3\}$, $w_1 = e_1$, $w_2 = e_2$, $w_3 = e_1+e_2$. Dann $A = \{1,2\}\in M$ und $B = \{3\}\in M$ (ein Vektor $\neq0$). Aber $A\cup B = J\notin M$, da $w_1+w_2-w_3 = 0$.\\
\textit{Bemerkung:} $A$ und $B$ sind bzgl.\ $\subseteq$ nicht vergleichbar, $\{A,B\}$ ist also keine Kette. Genau das nutzt der Beweis aus.'''},
   {'level': 4, 'title': r'''Rang einer Komposition (Abgabe-Niveau)''',
    'statement': r'''Seien $K$ ein Körper, $U,V,W$ $K$-Vektorräume, $U$ und $V$ endlich erzeugt, und $\varphi\colon U\to V$, $\psi\colon V\to W$ $K$-linear. Zeigen Sie
\[ \dim_K\Bild(\psi\circ\varphi)\le\min\bigl\{\dim_K\Bild\varphi,\ \dim_K\Bild\psi\bigr\}. \]''',
    'hint': r'''$\Bild(\psi\circ\varphi) = \psi(\Bild\varphi)\subseteq\Bild\psi$. Für die erste Abschätzung Satz~3.61 auf die Einschränkung $\psi|_{\Bild\varphi}\colon\Bild\varphi\to W$ anwenden.''',
    'solution': r'''Nach Satz~3.61 sind $\Bild\varphi$ und $\Bild\psi$ endlich erzeugt. Es gilt $\Bild(\psi\circ\varphi) = \{\psi(\varphi(u))\mid u\in U\} = \psi(\Bild\varphi)$.\\
\textit{Erste Abschätzung:} $\chi := \psi|_{\Bild\varphi}\colon\Bild\varphi\to W$ ist linear mit $\Bild\chi = \psi(\Bild\varphi)$. Satz~3.61: $\dim\Bild\chi = \dim\Bild\varphi-\dim\Kern\chi\le\dim\Bild\varphi$.\\
\textit{Zweite Abschätzung:} $\psi(\Bild\varphi)$ ist ein Unterraum des endlich erzeugten $\Bild\psi$, also nach Kor.~3.49 $\dim\psi(\Bild\varphi)\le\dim\Bild\psi$.'''},
  ]},
 {'id': 'lag-summe-quot', 'course': 'lag', 'week': 9, 'title': r'''Summen, Komplemente, Quotienten, Hom und Dualraum''',
  'intro': r'''Werkzeuge: Def.~3.66–3.73 (Summe, direkte Summe, Komplement), Prop.~3.70 (Dimensionsformel), Lemma~3.74, Satz~3.79 (Homomorphiesatz), Prop.~3.80. \emph{Faustregel:} Für $V = U\oplus W$ zeige $U+W = V$ und $U\cap W = 0$.''',
  'tasks': [
   {'level': 1, 'title': r'''Summe und Schnitt''',
    'statement': r'''Es seien $U = \langle e_1,e_2\rangle_\R$ und $W = \langle e_2,e_3\rangle_\R$ im $\R^3$. Bestimmen Sie $U+W$ und $U\cap W$ und überprüfen Sie Prop.~3.70.''',
    'hint': r'''$U+W$ wird von $e_1,e_2,e_3$ erzeugt.''',
    'solution': r'''$U+W = \langle e_1,e_2,e_3\rangle = \R^3$, also $\dim(U+W) = 3$. $U\cap W = \langle e_2\rangle$: Ein Vektor in $U$ hat dritte Koordinate $0$, einer in $W$ erste Koordinate $0$. Probe: $3 = 2+2-1$.'''},
   {'level': 2, 'title': r'''Komplement angeben''',
    'statement': r'''Es sei $U = \Bigl\langle\begin{pmatrix}1\\1\\0\end{pmatrix}\Bigr\rangle_\R\subseteq\R^3$. Geben Sie ein Komplement $W$ von $U$ an und begründen Sie, dass es eines ist.''',
    'hint': r'''Prop.~3.73: Basis von $U$ zu einer Basis von $\R^3$ ergänzen. Welche Dimension muss $W$ haben?''',
    'solution': r'''$W = \langle e_2,e_3\rangle$. Es gilt $\bigl((1,1,0)^T,e_2,e_3\bigr)$ ist eine Basis von $\R^3$ (aus $\lambda(1,1,0)+\mu e_2+\nu e_3 = 0$ folgt $\lambda = 0$, dann $\mu = \nu = 0$; drei linear unabhängige Vektoren in $\R^3$). Wie im Beweis von Prop.~3.73 folgt $U+W = \R^3$ und $U\cap W = 0$. Probe: $\dim W = 3-1 = 2$.'''},
   {'level': 3, 'title': r'''Zwei Unterräume im $\R^4$''',
    'statement': r'''Es seien $U,W\subseteq\R^4$ Unterräume mit $\dim U = 3$ und $\dim W = 2$. Zeigen Sie, dass $U\cap W\neq0$ gilt. Welche Werte kann $\dim(U\cap W)$ annehmen?''',
    'hint': r'''Prop.~3.70 und $\dim(U+W)\le4$.''',
    'solution': r'''Nach Prop.~3.70 gilt $\dim(U\cap W) = 3+2-\dim(U+W)\ge5-4 = 1$, also $U\cap W\neq0$. Außerdem $\dim(U\cap W)\le\dim W = 2$. Beide Werte kommen vor: $U = \langle e_1,e_2,e_3\rangle$, $W = \langle e_3,e_4\rangle$ liefert $1$; $W = \langle e_1,e_2\rangle\subseteq U$ liefert $2$.'''},
   {'level': 1, 'title': r'''Äquivalenzrelation oder nicht?''',
    'statement': r'''Ist $\sim$ eine Äquivalenzrelation? Geben Sie gegebenenfalls die Klassen an.
\begin{enumerate}[label=\alph*)]
\item auf $\R$: $a\sim b\iff|a| = |b|$,
\item auf $\R$: $a\sim b\iff|a-b|<1$,
\item auf $\R^2$: $v\sim w\iff v-w\in\R\cdot(1,1)^T$.
\end{enumerate}''',
    'hint': r'''Bei b) Transitivität mit drei konkreten Zahlen testen. c) ist der Fall $V/U$ aus Lemma~3.74.''',
    'solution': r'''a) Ja, Klassen $\{a,-a\}$. b) Nein: $0\sim0{,}6$ und $0{,}6\sim1{,}2$, aber $0\not\sim1{,}2$. c) Ja (Lemma~3.74), die Klassen sind die Geraden $v+\R(1,1)^T$, also die Parallelen zur Winkelhalbierenden.'''},
   {'level': 2, 'title': r'''Wann ist $a+U$ ein Unterraum?''',
    'statement': r'''Sei $U\subseteq V$ ein Unterraum und $a\in V$. Für welche $a$ ist der affine Unterraum $a+U$ selbst ein Unterraum von $V$?''',
    'hint': r'''Ein Unterraum enthält $0$. Wann liegt $0$ in $a+U$?''',
    'solution': r'''Genau für $a\in U$. Ist $a\in U$, so ist $a+U = U$. Ist umgekehrt $a+U$ ein Unterraum, so ist $0 = a+u$ für ein $u\in U$, also $a = -u\in U$. In $V/U$ heißt das: $\overline a = \overline0$.'''},
   {'level': 3, 'title': r'''Dimension von $\Hom_K(V,W)$''',
    'statement': r'''Seien $\dim V = n$ und $\dim W = m$. Bestimmen Sie $\dim\Hom_K(V,W)$.''',
    'hint': r'''Kor.~3.37: Eine lineare Abbildung ist durch die Bilder einer Basis festgelegt, und diese sind frei wählbar.''',
    'solution': r'''Zu einer Basis $v_1,\dots,v_n$ ist $\Hom_K(V,W)\to W^n$, $\varphi\mapsto(\varphi(v_1),\dots,\varphi(v_n))$, linear und nach Kor.~3.37 bijektiv. Also $\Hom_K(V,W)\cong W^n$ und $\dim\Hom_K(V,W) = nm$.'''},
   {'level': 3, 'title': r'''Kern einer Linearform''',
    'statement': r'''Sei $V$ ein $K$-Vektorraum mit $\dim V = n$ und $\varepsilon\in V^*$ mit $\varepsilon\ne0$ (Def.~3.85). Zeigen Sie $\dim\Kern\varepsilon = n-1$. Bestimmen Sie für $\varepsilon\colon\R^3\to\R$, $(x,y,z)\mapsto2x+y+3z$ (Bsp.~3.86) eine Basis von $\Kern\varepsilon$.''',
    'hint': r'''$\Bild\varepsilon\subseteq K$ und $K$ hat Dimension 1. Dann Rangsatz.''',
    'solution': r'''Da $\varepsilon\ne0$, ist $\Bild\varepsilon\ne0$, also $\Bild\varepsilon = K$ (Dimension 1). Rangsatz: $\dim\Kern\varepsilon = n-1$.\\
Beispiel: $y = -2x-3z$, also $\Kern\varepsilon = \Bigl\langle\begin{pmatrix}1\\-2\\0\end{pmatrix},\begin{pmatrix}0\\-3\\1\end{pmatrix}\Bigr\rangle$, Dimension $2 = 3-1$.'''},
   {'level': 4, 'title': r'''Duale Abbildung einer Surjektion (Abgabe-Niveau)''',
    'statement': r'''Sei $\varphi\colon V\to W$ $K$-linear und surjektiv. Zeigen Sie, dass die duale Abbildung $\varphi^*\colon W^*\to V^*$, $\varepsilon\mapsto\varepsilon\circ\varphi$, injektiv ist. Ist $\varphi^*$ für $\varphi = \operatorname{pr}\colon V\to V/U$ auch surjektiv?''',
    'hint': r'''Wie im Beweis von Bem.~3.84: Aus $\varepsilon\circ\varphi = 0$ und Surjektivität folgt $\varepsilon = 0$. Für den zweiten Teil: Bem.~3.84 mit $W = K$.''',
    'solution': r'''Sei $\varphi^*(\varepsilon) = \varepsilon\circ\varphi = 0$. Zu $w\in W$ gibt es $v$ mit $\varphi(v) = w$, also $\varepsilon(w) = \varepsilon(\varphi(v)) = 0$. Damit $\varepsilon = 0$, und $\varphi^*$ ist injektiv (Kern $=0$).\\
Für $\operatorname{pr}$: Nach Bem.~3.84 (mit $W = K$) ist das Bild von $\operatorname{pr}^*$ genau $\{\psi\in V^*\mid\psi|_U = 0\}$. Das ist für $U\ne0$ im Allgemeinen nicht ganz $V^*$ (z.\,B. $V = \R^2$, $U = \langle e_1\rangle$: die Linearform $(x,y)\mapsto x$ verschwindet nicht auf $U$). Also im Allgemeinen nicht surjektiv.'''},
  ]},
 {'id': 'ana-reihen-krit', 'course': 'ana', 'week': 10, 'title': r'''Konvergenzkriterien, Umordnung, Doppelreihen, Cauchyprodukt''',
  'intro': r'''Werkzeuge: Satz~5.4 (Majorantenkriterium) und Minorantenkriterium, Satz~5.7 (Leibniz), Satz~5.8 (Quotient), Satz~5.9 (Wurzel), Satz~5.10 mit Beispielen ($\sum\frac1{n^s}$ konvergiert genau für $s>1$), Satz~5.14 und 5.15 (Umordnung), Satz~5.17 (Doppelreihen mit Gliedern $\ge0$), Def.~5.19 und Satz~5.20 (Cauchyprodukt). \emph{Faustregel:} Erst „Nullfolge?“, dann Vergleich bei Brüchen, Leibniz bei Vorzeichenwechsel, Quotient bei Fakultäten, Wurzel bei Ausdrücken hoch $n$.''',
  'tasks': [
   {'level': 1, 'title': r'''Majorante oder Minorante''',
    'statement': r'''Entscheiden Sie (mit Begründung), ob die Reihe konvergiert:
\begin{enumerate}[label=(\alph*)]
\item \[ \sum_{n=1}^\infty\frac{\sqrt n}{n^2+1}, \]
\item \[ \sum_{n=1}^\infty\frac1{\sqrt{n(n+1)}}. \]
\end{enumerate}''',
    'hint': r'''(a) Nenner verkleinern ergibt eine Potenz $n^{-s}$. (b) Den Nenner \emph{vergrößern}, um eine divergente Minorante zu bekommen.''',
    'solution': r'''(a) Für alle $n\ge1$ ist $0<\frac{\sqrt n}{n^2+1}\le\frac{\sqrt n}{n^2} = \frac1{n^{3/2}}$. Die Reihe $\sum\frac1{n^{3/2}}$ konvergiert (Beispiel~(1) zu Satz~5.10 mit $s = \frac32>1$). Nach dem Majorantenkriterium (Satz~5.4) ist die Reihe konvergent.\\
(b) Es ist $n(n+1)\le(n+1)^2$, also $\sqrt{n(n+1)}\le n+1$ und $\frac1{\sqrt{n(n+1)}}\ge\frac1{n+1}>0$. Die Reihe $\sum_{n\ge1}\frac1{n+1}$ ist (bis auf das erste Glied) die harmonische Reihe und divergiert. Nach dem Minorantenkriterium divergiert die Reihe.'''},
   {'level': 1, 'title': r'''Quotient oder Wurzel''',
    'statement': r'''Entscheiden Sie (mit Begründung), ob die Reihe konvergiert:
\begin{enumerate}[label=(\alph*)]
\item \[ \sum_{n=0}^\infty\frac{5^n}{n!}, \]
\item \[ \sum_{n=1}^\infty\Bigl(1-\frac1n\Bigr)^{n^2}. \]
\end{enumerate}
Sie dürfen $\bigl(1+\frac1n\bigr)^n\to e$ verwenden.''',
    'hint': r'''(a) Fakultät: Quotientenkriterium mit fester Schranke $q$. (b) Die $n$-te Wurzel ziehen und $1-\frac1n = \frac{n-1}n = \bigl(1+\frac1{n-1}\bigr)^{-1}$ benutzen.''',
    'solution': r'''(a) Mit $a_n = \frac{5^n}{n!}\ne0$ ist $\bigl|\frac{a_{n+1}}{a_n}\bigr| = \frac{5^{n+1}\,n!}{(n+1)!\,5^n} = \frac5{n+1}\le\frac12$ für alle $n\ge9$. Nach Satz~5.8 (mit $q = \frac12$) ist die Reihe absolut konvergent.\\
(b) Mit $a_n = \bigl(1-\frac1n\bigr)^{n^2}\ge0$ ist $\sqrt[n]{a_n} = \bigl(1-\frac1n\bigr)^n$. Für $n\ge2$ gilt
\[ \Bigl(1-\frac1n\Bigr)^n = \frac1{\bigl(1+\frac1{n-1}\bigr)^n} = \frac1{\bigl(1+\frac1{n-1}\bigr)^{n-1}\cdot\bigl(1+\frac1{n-1}\bigr)}\xrightarrow[n\to\infty]{}\frac1{e\cdot1} = \frac1e. \]
Also $\limsup\sqrt[n]{a_n} = \frac1e<1$, und nach Satz~5.9 konvergiert die Reihe (absolut).'''},
   {'level': 2, 'title': r'''Bedingt konvergent''',
    'statement': r'''Zeigen Sie, dass die Reihe
\[ \sum_{n=2}^\infty\frac{(-1)^n}{n-\sqrt n} \]
konvergiert, aber nicht absolut konvergiert. Was sagt Satz~5.15 über ihre Umordnungen?''',
    'hint': r'''Leibniz (Satz~5.7): Alle drei Voraussetzungen prüfen. Für die Monotonie $n-\sqrt n = \sqrt n\,(\sqrt n-1)$ schreiben. Für die Nullfolge: $\sqrt n\le\frac n2$ für $n\ge4$.''',
    'solution': r'''Sei $a_n := \frac1{n-\sqrt n}$ für $n\ge2$. Wegen $\sqrt n<n$ ist $a_n>0$.\\
\emph{Monoton fallend:} $n-\sqrt n = \sqrt n\,(\sqrt n-1)$ ist ein Produkt zweier positiver, mit $n$ streng wachsender Faktoren, also streng wachsend in $n$. Damit ist $(a_n)$ streng monoton fallend.\\
\emph{Nullfolge:} Für $n\ge4$ ist $\sqrt n\le\frac n2$, also $n-\sqrt n\ge\frac n2$ und $0<a_n\le\frac2n\to0$.\\
Nach Satz~5.7 konvergiert $\sum_{n\ge2}(-1)^{n-1}a_n$, also auch $\sum_{n\ge2}(-1)^na_n$ (Faktor $-1$, Satz~5.2; dass die Summe bei $n = 2$ beginnt, ändert nichts).\\
\emph{Nicht absolut:} $|(-1)^na_n| = \frac1{n-\sqrt n}\ge\frac1n$, und $\sum\frac1n$ divergiert. Minorantenkriterium: $\sum|(-1)^na_n|$ divergiert.\\
Die Reihe ist also konvergent, aber nicht absolut konvergent. Nach Satz~5.15 gibt es zu jedem $c\in\R$ eine Umordnung mit Wert $c$, und auch Umordnungen, deren Partialsummen gegen $+\infty$ gehen.'''},
   {'level': 2, 'title': r'''Absolut konvergent: Umordnen erlaubt''',
    'statement': r'''Verwenden Sie $\sum_{n=1}^\infty\frac1{n^2} = \frac{\pi^2}6$ (Bemerkung nach Satz~5.4).
\begin{enumerate}[label=(\alph*)]
\item Zeigen Sie $\displaystyle\sum_{n=1}^\infty\frac{(-1)^{n-1}}{n^2} = \frac{\pi^2}{12}$.
\item Bestimmen Sie den Wert der Reihe
\[ 1+\frac1{3^2}-\frac1{2^2}+\frac1{5^2}+\frac1{7^2}-\frac1{4^2}+\frac1{9^2}+\frac1{11^2}-\frac1{6^2}+\dots \]
(immer zwei Glieder mit ungeradem Nenner, dann eines mit geradem).
\end{enumerate}''',
    'hint': r'''(a) Von $\sum\frac1{n^2}$ die alternierende Reihe abziehen: Übrig bleiben nur die geraden $n$. (b) Ist das eine Umordnung? Ist die Ausgangsreihe absolut konvergent?''',
    'solution': r'''(a) Die alternierende Reihe konvergiert absolut, da $\bigl|\frac{(-1)^{n-1}}{n^2}\bigr| = \frac1{n^2}$. Sei $S$ ihr Wert. Nach Satz~5.2 konvergiert $\sum c_n$ mit $c_n := \frac1{n^2}-\frac{(-1)^{n-1}}{n^2}$ gegen $\frac{\pi^2}6-S$. Es ist $c_n = 0$ für ungerades und $c_n = \frac2{n^2}$ für gerades $n$. Für die Partialsummen gilt daher
\[ \sum_{n=1}^{2m}c_n = \sum_{k=1}^m\frac2{(2k)^2} = \frac12\sum_{k=1}^m\frac1{k^2}\xrightarrow[m\to\infty]{}\frac12\cdot\frac{\pi^2}6 = \frac{\pi^2}{12}. \]
Als Teilfolge der konvergenten Partialsummenfolge hat das denselben Grenzwert, also $\frac{\pi^2}6-S = \frac{\pi^2}{12}$ und $S = \frac{\pi^2}{12}$.\\
(b) Die Glieder sind genau die Glieder $\frac{(-1)^{n-1}}{n^2}$ aus (a), jedes genau einmal (die ungeraden Nenner der Reihe nach, die geraden der Reihe nach). Es ist also eine Umordnung (Def.~5.13). Da die Reihe aus (a) absolut konvergiert, hat nach Satz~5.14 jede Umordnung denselben Wert: $\frac{\pi^2}{12}$.\\
\emph{Vergleich:} Bei der alternierenden harmonischen Reihe ändert genau diese Art von Umordnung den Wert (Beispiel vor Def.~5.13), weil sie nicht absolut konvergiert.'''},
   {'level': 3, 'title': r'''Diagonalsummen mit Exponent $s$''',
    'statement': r'''Sei $s\in\N$. Zeigen Sie, dass die Doppelreihe
\[ \sum_{(j,k)\in\N^2}\frac1{(j+k)^s} \]
für $s\ge3$ konvergiert und für $s\le2$ divergiert.''',
    'hint': r'''Wie in Beispiel~(3) vom 22.12.: Diagonalen $j+k = l$ haben $l-1$ Felder. Für die Divergenz $l-1\ge\frac l2$ ($l\ge2$) benutzen.''',
    'solution': r'''Alle Glieder sind positiv. Wir zählen $\N^2$ Diagonale für Diagonale ab ($j+k = 2,3,4,\dots$). Die Partialsumme nach den Diagonalen $l = 2,\dots,L$ ist $\sum_{l=2}^Ld_l$ mit
\[ d_l := \sum_{\substack{j,k\in\N\\ j+k=l}}\frac1{(j+k)^s} = \frac{l-1}{l^s}. \]
Da die Glieder $\ge0$ sind, ist die Folge der Partialsummen monoton wachsend. Die Doppelreihe konvergiert also genau dann, wenn diese Partialsummen beschränkt sind, und die Teilfolge $\sum_{l=2}^Ld_l$ ist genau dann beschränkt, wenn alle Partialsummen beschränkt sind (vgl.\ Satz~5.17 und Beispiel~(3)). Es genügt also, $\sum_{l\ge2}d_l$ zu untersuchen.\\
\emph{$s\ge3$:} $d_l = \frac{l-1}{l^s}<\frac l{l^s} = \frac1{l^{s-1}}\le\frac1{l^2}$. Majorantenkriterium: $\sum d_l$ konvergiert, also auch die Doppelreihe.\\
\emph{$s\le2$:} Für $l\ge2$ ist $l^s\le l^2$ und $l-1\ge\frac l2$, also $d_l\ge\frac{l-1}{l^2}\ge\frac1{2l}$. Minorantenkriterium: $\sum d_l$ divergiert, die Partialsummen sind unbeschränkt, also divergiert die Doppelreihe.'''},
   {'level': 3, 'title': r'''Cauchyprodukt mit Binomialkoeffizienten''',
    'statement': r'''Sei $q\in\C$ mit $|q|<1$. Verwenden Sie, dass $\sum_{n=0}^\infty(n+1)q^n$ absolut konvergiert und $\sum_{n=0}^\infty(n+1)q^n = \frac1{(1-q)^2}$ gilt (Cauchyprodukt der geometrischen Reihe mit sich selbst).
\begin{enumerate}[label=(\alph*)]
\item Zeigen Sie
\[ \sum_{n=0}^\infty\frac{(n+1)(n+2)}2\,q^n = \frac1{(1-q)^3}. \]
\item Bestimmen Sie $\displaystyle\sum_{n=0}^\infty\frac{(n+1)(n+2)}{2^{n+1}}$.
\end{enumerate}''',
    'hint': r'''(a) Cauchyprodukt (Def.~5.19) von $\sum q^n$ und $\sum(n+1)q^n$ bilden. Im Glied $c_n$ ist $q^kq^{n-k} = q^n$, übrig bleibt $\sum_{k=0}^n(k+1)$. (b) $q = \frac12$.''',
    'solution': r'''(a) Sei $a_n := q^n$, $b_n := (n+1)q^n$. Beide Reihen sind absolut konvergent ($\sum|q|^n$ geometrisch, $\sum(n+1)|q|^n$ nach Voraussetzung). Das Cauchyprodukt hat die Glieder
\[ c_n = \sum_{k=0}^na_{n-k}b_k = \sum_{k=0}^nq^{n-k}(k+1)q^k = q^n\sum_{k=0}^n(k+1) = \frac{(n+1)(n+2)}2\,q^n. \]
Nach Satz~5.20 ist $\sum c_n$ absolut konvergent mit
\[ \sum_{n=0}^\infty c_n = \sum_{n=0}^\infty q^n\cdot\sum_{n=0}^\infty(n+1)q^n = \frac1{1-q}\cdot\frac1{(1-q)^2} = \frac1{(1-q)^3}. \]
(Ob man $\sum_ka_kb_{n-k}$ oder $\sum_ka_{n-k}b_k$ schreibt, ist egal: Substitution $k\mapsto n-k$.)\\
(b) $\displaystyle\sum_{n=0}^\infty\frac{(n+1)(n+2)}{2^{n+1}} = \sum_{n=0}^\infty\frac{(n+1)(n+2)}2\Bigl(\frac12\Bigr)^n = \frac1{(1-\frac12)^3} = 8$.'''},
   {'level': 4, 'title': r'''Eine Umordnung mit halbem Wert (Abgabe-Niveau)''',
    'statement': r'''Es sei $l := \sum_{k=1}^\infty\frac{(-1)^{k-1}}k$ (konvergent nach Satz~5.7). Betrachten Sie die Reihe
\[ 1-\frac12-\frac14+\frac13-\frac16-\frac18+\frac15-\frac1{10}-\frac1{12}+\dots, \]
in der auf jedes Glied mit ungeradem Nenner $2m-1$ die beiden Glieder $-\frac1{4m-2}$ und $-\frac1{4m}$ folgen ($m = 1,2,3,\dots$).
\begin{enumerate}[label=(\alph*)]
\item Zeigen Sie, dass dies eine Umordnung der Reihe $\sum\frac{(-1)^{k-1}}k$ ist.
\item Zeigen Sie, dass die Reihe gegen $\frac l2$ konvergiert.
\end{enumerate}''',
    'hint': r'''(b) Zuerst die Partialsummen $s'_{3m}$ nach ganzen Dreierblöcken: In jedem Block ist $\frac1{2k-1}-\frac1{4k-2} = \frac1{4k-2}$. Danach $s'_{3m+1}$ und $s'_{3m+2}$ mit $s'_{3m}$ vergleichen.''',
    'solution': r'''(a) Die positiven Glieder sind $\frac1{2m-1}$, $m\in\N$, also jedes Glied mit ungeradem Nenner genau einmal. Die negativen Glieder sind $-\frac1{4m-2}$ (Nenner $\equiv2\bmod4$) und $-\frac1{4m}$ (Nenner $\equiv0\bmod4$), $m\in\N$. Jede gerade Zahl ist genau von einer dieser beiden Formen, mit genau einem $m$. Also kommt jedes Glied $\frac{(-1)^{k-1}}k$ genau einmal vor, und die Reihe ist eine Umordnung (Def.~5.13).\\
(b) Seien $s_n$ die Partialsummen von $\sum\frac{(-1)^{k-1}}k$ und $s'_n$ die der umgeordneten Reihe. Für den $k$-ten Block gilt
\[ \frac1{2k-1}-\frac1{4k-2}-\frac1{4k} = \frac1{4k-2}-\frac1{4k} = \frac12\Bigl(\frac1{2k-1}-\frac1{2k}\Bigr). \]
Also
\[ s'_{3m} = \frac12\sum_{k=1}^m\Bigl(\frac1{2k-1}-\frac1{2k}\Bigr) = \frac12\,s_{2m}\xrightarrow[m\to\infty]{}\frac l2. \]
Weiter ist $s'_{3m+1} = s'_{3m}+\frac1{2m+1}$ und $s'_{3m+2} = s'_{3m}+\frac1{2m+1}-\frac1{4m+2}$.\\
Sei $\varepsilon>0$. Wähle $m_0$ mit $|s'_{3m}-\frac l2|<\frac\varepsilon2$ und $\frac2{2m+1}<\frac\varepsilon2$ für alle $m\ge m_0$. Jedes $n\ge3m_0$ schreibt sich als $n = 3m+r$ mit $m\ge m_0$, $r\in\{0,1,2\}$, und dann
\[ \Bigl|s'_n-\frac l2\Bigr|\le\Bigl|s'_{3m}-\frac l2\Bigr|+\frac1{2m+1}+\frac1{4m+2}<\frac\varepsilon2+\frac\varepsilon2 = \varepsilon. \]
Also $s'_n\to\frac l2$. Da $l\ne0$ (es ist $l\ge s_2 = \frac12$, weil $s_{2m}$ monoton wächst), hat die Umordnung einen anderen Wert. Das ist mit Satz~5.15 verträglich, weil $\sum\frac{(-1)^{k-1}}k$ nicht absolut konvergiert.'''},
  ]},
 {'id': 'lag-darstellung', 'course': 'lag', 'week': 10, 'title': r'''Darstellende Matrizen, Smith-Normalform und Basiswechsel''',
  'intro': r'''Werkzeuge: Def.~4.18 und Bem.~4.19 (Spalten von $M_B^C(\varphi)$ = $C$-Koordinaten der Bilder der Vektoren aus $B$), Satz~4.21 (Smith-Normalform), Prop.~4.23 ($M_A^C(\varphi\circ\psi) = M_B^C(\varphi)\,M_A^B(\psi)$), Kor.~4.24, Def.~4.25 und Bem.~4.26 (Basiswechsel). \emph{Faustregel:} Unten steht die Basis des Startraums, oben die des Zielraums; bei Produkten muss die mittlere Basis „passen“.''',
  'tasks': [
   {'level': 1, 'title': r'''Matrix bezüglich einer anderen Zielbasis''',
    'statement': r'''Sei $\varphi\colon\R^3\to\R^2$, $\begin{pmatrix}x\\y\\z\end{pmatrix}\mapsto\begin{pmatrix}x+2y\\y-z\end{pmatrix}$. Sei $E$ die Standardbasis von $\R^3$ und $C = \left(\begin{pmatrix}1\\0\end{pmatrix},\begin{pmatrix}1\\1\end{pmatrix}\right)$. Bestimmen Sie $M_E^C(\varphi)$.''',
    'hint': r'''Bem.~4.19: $\varphi(e_1),\varphi(e_2),\varphi(e_3)$ ausrechnen und jeweils als $a\binom10+b\binom11$ schreiben. Die zweite Koordinate ablesen gibt $b$.''',
    'solution': r'''$\varphi(e_1) = \binom10 = 1\cdot\binom10+0\cdot\binom11$, $\varphi(e_2) = \binom21 = 1\cdot\binom10+1\cdot\binom11$, $\varphi(e_3) = \binom0{-1} = 1\cdot\binom10+(-1)\cdot\binom11$. Also
\[ M_E^C(\varphi) = \begin{pmatrix}1&1&1\\0&1&-1\end{pmatrix}. \]
Probe mit Prop.~4.23: $M_E^C(\varphi) = M_{E_2}^C(\id)\cdot M_E^{E_2}(\varphi) = \begin{pmatrix}1&-1\\0&1\end{pmatrix}\begin{pmatrix}1&2&0\\0&1&-1\end{pmatrix} = \begin{pmatrix}1&1&1\\0&1&-1\end{pmatrix}$ ($E_2$ Standardbasis von $\R^2$).'''},
   {'level': 1, 'title': r'''Koordinaten umrechnen''',
    'statement': r'''Sei $B = \left(\begin{pmatrix}1\\2\end{pmatrix},\begin{pmatrix}3\\5\end{pmatrix}\right)$ und $E$ die Standardbasis von $\R^2$. Bestimmen Sie $M_B^E$ und $M_E^B$ und damit die Koordinaten von $v = \binom11$ bezüglich $B$.''',
    'hint': r'''$M_B^E$: Basisvektoren als Spalten (Merksatz zu Def.~4.25). $M_E^B$: $e_1$ und $e_2$ als Linearkombination von $B$ schreiben, oder $M_E^B = (M_B^E)^{-1}$ (Kor.~4.24). Dann Bem.~4.26.''',
    'solution': r'''$M_B^E = \begin{pmatrix}1&3\\2&5\end{pmatrix}$. Aus $e_1 = -5\binom12+2\binom35$ und $e_2 = 3\binom12-1\binom35$ folgt
\[ M_E^B = \begin{pmatrix}-5&3\\2&-1\end{pmatrix}. \]
Probe: $\begin{pmatrix}1&3\\2&5\end{pmatrix}\begin{pmatrix}-5&3\\2&-1\end{pmatrix} = \begin{pmatrix}1&0\\0&1\end{pmatrix}$.\\
Nach Bem.~4.26: $M_E^B\binom11 = \binom{-2}1$, also $v = -2\binom12+1\cdot\binom35$. Probe: $\binom{-2+3}{-4+5} = \binom11$.'''},
   {'level': 2, 'title': r'''Wechsel zwischen zwei Nicht-Standardbasen''',
    'statement': r'''Seien $B = \left(\begin{pmatrix}1\\1\end{pmatrix},\begin{pmatrix}1\\2\end{pmatrix}\right)$ und $B' = \left(\begin{pmatrix}1\\0\end{pmatrix},\begin{pmatrix}1\\1\end{pmatrix}\right)$ Basen von $\R^2$. Bestimmen Sie $M_B^{B'}$ auf zwei Arten: direkt nach Def.~4.25 und als Produkt zweier Basiswechselmatrizen über die Standardbasis $E$.''',
    'hint': r'''Direkt: Vektoren aus $B$ in $B'$-Koordinaten. Produkt: $\id = \id\circ\id$ und Prop.~4.23, also $M_B^{B'} = M_E^{B'}\cdot M_B^E$.''',
    'solution': r'''Direkt: $\binom11 = 0\cdot\binom10+1\cdot\binom11$ und $\binom12 = -1\cdot\binom10+2\cdot\binom11$, also
\[ M_B^{B'} = \begin{pmatrix}0&-1\\1&2\end{pmatrix}. \]
Über $E$: $M_B^E = \begin{pmatrix}1&1\\1&2\end{pmatrix}$ und $M_{B'}^E = \begin{pmatrix}1&1\\0&1\end{pmatrix}$, also $M_E^{B'} = (M_{B'}^E)^{-1} = \begin{pmatrix}1&-1\\0&1\end{pmatrix}$ (Kor.~4.24; Probe durch Multiplizieren). Nach Prop.~4.23
\[ M_B^{B'} = M_E^{B'}\,M_B^E = \begin{pmatrix}1&-1\\0&1\end{pmatrix}\begin{pmatrix}1&1\\1&2\end{pmatrix} = \begin{pmatrix}0&-1\\1&2\end{pmatrix}. \]'''},
   {'level': 2, 'title': r'''Smith-Normalform konkret''',
    'statement': r'''Sei $A = \begin{pmatrix}1&1&0\\0&1&1\end{pmatrix}\in M_{2\times3}(\R)$ und $\varphi = L(A)\colon\R^3\to\R^2$. Bestimmen Sie Basen $B$ von $\R^3$ und $C$ von $\R^2$ mit
\[ M_B^C(\varphi) = \begin{pmatrix}1&0&0\\0&1&0\end{pmatrix}. \]''',
    'hint': r'''Verfahren aus dem Beweis von Satz~4.21: Basis von $\Kern\varphi$ hinten in $B$, zu einer Basis ergänzen, Bilder der ergänzten Vektoren vorne in $C$.''',
    'solution': r'''$\Kern\varphi$: $x+y = 0$, $y+z = 0$, also $\Kern\varphi = \Bigl\langle\begin{pmatrix}1\\-1\\1\end{pmatrix}\Bigr\rangle$; nach dem Rangsatz ist $\Rang\varphi = 3-1 = 2$. Ergänze zu $B = \left(e_1,e_2,\begin{pmatrix}1\\-1\\1\end{pmatrix}\right)$. Das ist eine Basis: Aus $\lambda e_1+\mu e_2+\nu(1,-1,1)^T = 0$ folgt aus der dritten Koordinate $\nu = 0$, dann $\lambda = \mu = 0$.\\
Setze $C = (\varphi(e_1),\varphi(e_2)) = \left(\begin{pmatrix}1\\0\end{pmatrix},\begin{pmatrix}1\\1\end{pmatrix}\right)$, eine Basis von $\R^2$. Nach Bem.~4.19 sind die Spalten von $M_B^C(\varphi)$ die $C$-Koordinaten von $\varphi(e_1)$, $\varphi(e_2)$, $0$, also $e_1$, $e_2$, $0$. Das ist die gesuchte Matrix. (Andere Wahlen sind ebenfalls richtig.)'''},
   {'level': 3, 'title': r'''Matrizen und lineare Abbildungen entsprechen sich''',
    'statement': r'''Seien $V,W$ endlich erzeugte $K$-Vektorräume mit Basen $B = (v_1,\dots,v_n)$ und $C = (w_1,\dots,w_m)$. Zeigen Sie, dass
\[ M_B^C\colon\Hom_K(V,W)\to M_{m\times n}(K),\quad\varphi\mapsto M_B^C(\varphi), \]
ein Isomorphismus von $K$-Vektorräumen ist.''',
    'hint': r'''Linear: Die $i$-te Spalte ist $\Phi_C^{-1}(\varphi(v_i))$, und $\Phi_C^{-1}$ ist linear. Bijektiv: Eine lineare Abbildung ist durch die Bilder der $v_i$ festgelegt, und diese sind frei wählbar (Kor.~3.37).''',
    'solution': r'''\emph{Linear:} Nach Bem.~4.19 ist die $i$-te Spalte von $M_B^C(\varphi)$ gleich $\Phi_C^{-1}(\varphi(v_i))$. Für $\varphi,\psi\in\Hom_K(V,W)$, $\lambda\in K$ ist $(\varphi+\lambda\psi)(v_i) = \varphi(v_i)+\lambda\psi(v_i)$, und da $\Phi_C^{-1}$ linear ist, ist die $i$-te Spalte von $M_B^C(\varphi+\lambda\psi)$ die Summe der $i$-ten Spalte von $M_B^C(\varphi)$ und dem $\lambda$-fachen der von $M_B^C(\psi)$. Also $M_B^C(\varphi+\lambda\psi) = M_B^C(\varphi)+\lambda M_B^C(\psi)$.\\
\emph{Injektiv:} Ist $M_B^C(\varphi) = 0$, so ist $\Phi_C^{-1}(\varphi(v_i)) = 0$, also $\varphi(v_i) = 0$ für alle $i$. Eine lineare Abbildung, die auf einer Basis verschwindet, ist $0$.\\
\emph{Surjektiv:} Zu $(a_{ji})\in M_{m\times n}(K)$ gibt es nach Kor.~3.37 eine lineare Abbildung $\varphi$ mit $\varphi(v_i) = \sum_{j=1}^ma_{ji}w_j$ für $i = 1,\dots,n$. Nach Bem.~4.19 ist $M_B^C(\varphi) = (a_{ji})$.\\
Insbesondere $\dim_K\Hom_K(V,W) = mn$, wie in der Leiter der Vorwoche.'''},
   {'level': 3, 'title': r'''Transformationsformel für Endomorphismen''',
    'statement': r'''Sei $V$ endlich erzeugt, $\varphi\in\End_K(V)$, und seien $B,B'$ Basen von $V$. Sei $S := M_{B'}^B$.
\begin{enumerate}[label=\alph*)]
\item Zeigen Sie $M_{B'}^{B'}(\varphi) = S^{-1}\,M_B^B(\varphi)\,S$.
\item Sei $\varphi\colon\R^2\to\R^2$ linear mit $\varphi\binom11 = \binom11$ und $\varphi\binom1{-1} = -\binom1{-1}$. Bestimmen Sie $M_E^E(\varphi)$ mit a) und beschreiben Sie $\varphi$ mit einer Formel.
\end{enumerate}''',
    'hint': r'''a) $\varphi = \id_V\circ\varphi\circ\id_V$ und zweimal Prop.~4.23, dazu $M_B^{B'} = (M_{B'}^B)^{-1}$ (Kor.~4.24). b) Mit $B = \bigl(\binom11,\binom1{-1}\bigr)$ ist $M_B^B(\varphi)$ diagonal; a) mit den Rollen $B' = E$ anwenden.''',
    'solution': r'''a) Nach Prop.~4.23 (zweimal) ist
\[ M_{B'}^{B'}(\varphi) = M_{B'}^{B'}(\id\circ\varphi\circ\id) = M_B^{B'}(\id)\cdot M_B^B(\varphi)\cdot M_{B'}^B(\id) = M_B^{B'}\,M_B^B(\varphi)\,S. \]
Nach Kor.~4.24 (mit $\varphi = \id_V$) ist $M_B^{B'} = (M_{B'}^B)^{-1} = S^{-1}$.\\
b) Mit $B = \bigl(\binom11,\binom1{-1}\bigr)$ ist nach Bem.~4.19 $M_B^B(\varphi) = \begin{pmatrix}1&0\\0&-1\end{pmatrix}$. Mit $B' = E$ ist $S = M_E^B$ und $S^{-1} = M_B^E = \begin{pmatrix}1&1\\1&-1\end{pmatrix}$, $S = (M_B^E)^{-1} = \begin{pmatrix}\frac12&\frac12\\\frac12&-\frac12\end{pmatrix}$ (Probe durch Multiplizieren). Also
\[ M_E^E(\varphi) = \begin{pmatrix}1&1\\1&-1\end{pmatrix}\begin{pmatrix}1&0\\0&-1\end{pmatrix}\begin{pmatrix}\frac12&\frac12\\\frac12&-\frac12\end{pmatrix} = \begin{pmatrix}1&-1\\1&1\end{pmatrix}\begin{pmatrix}\frac12&\frac12\\\frac12&-\frac12\end{pmatrix} = \begin{pmatrix}0&1\\1&0\end{pmatrix}. \]
Also $\varphi\binom xy = \binom yx$: die Spiegelung an der Winkelhalbierenden. Probe: $\varphi\binom11 = \binom11$, $\varphi\binom1{-1} = \binom{-1}1$.'''},
   {'level': 4, 'title': r'''Gleicher Rang $\iff$ äquivalente Matrizen (Abgabe-Niveau)''',
    'statement': r'''Seien $m,n\in\N$ und $A,A'\in M_{m\times n}(K)$. Zeigen Sie: $\Rang L(A) = \Rang L(A')$ gilt genau dann, wenn es invertierbare Matrizen $S\in M_{m\times m}(K)$ und $T\in M_{n\times n}(K)$ gibt mit
\[ A' = S\,A\,T. \]''',
    'hint': r'''„$\Leftarrow$“: $L(A') = L(S)\circ L(A)\circ L(T)$; Komposition mit Isomorphismen ändert die Dimension des Bildes nicht. „$\Rightarrow$“: Satz~4.21 für $L(A)$ und $L(A')$ und Prop.~4.23 mit $M_E^E(L(A)) = A$.''',
    'solution': r'''Bezeichne $E_n$, $E_m$ die Standardbasen, und $N_r := \begin{pmatrix}E_r&0\\0&0\end{pmatrix}\in M_{m\times n}(K)$.\\
„$\Leftarrow$“: Es ist $L(A') = L(S)\circ L(A)\circ L(T)$, und $L(S)$, $L(T)$ sind Isomorphismen (Kor.~4.24, da $S,T$ invertierbar). Da $L(T)$ surjektiv ist, gilt $\Bild(L(A)\circ L(T)) = \Bild L(A)$. Da $L(S)$ injektiv ist, bildet $L(S)$ den Unterraum $\Bild L(A)$ isomorph auf $\Bild L(A') = L(S)(\Bild L(A))$ ab. Also haben beide Bilder dieselbe Dimension: $\Rang L(A') = \Rang L(A)$.\\
„$\Rightarrow$“: Sei $r$ der gemeinsame Rang. Nach Satz~4.21 gibt es Basen $B$ von $K^n$ und $C$ von $K^m$ mit $M_B^C(L(A)) = N_r$. Nach Prop.~4.23 (mit $L(A) = \id\circ L(A)\circ\id$) ist
\[ N_r = M_{E_m}^C\cdot M_{E_n}^{E_m}(L(A))\cdot M_B^{E_n} = P\,A\,Q \]
mit $P := M_{E_m}^C$ und $Q := M_B^{E_n}$, beide invertierbar (Kor.~4.24). Genauso gibt es invertierbare $P',Q'$ mit $N_r = P'A'Q'$. Also
\[ A' = P'^{-1}N_rQ'^{-1} = P'^{-1}P\,A\,Q\,Q'^{-1}, \]
und $S := P'^{-1}P$, $T := QQ'^{-1}$ sind als Produkte invertierbarer Matrizen invertierbar.\\
\emph{Bedeutung:} Darf man in Start- und Zielraum die Basis unabhängig wechseln, ist der Rang die einzige Invariante einer Matrix.'''},
  ]},
]

def build(tex2html, add_xrefs):
    def h(s, c):
        r = tex2html(s)
        return add_xrefs(r, c)
    def hi(s, c):
        r = h(s, c)
        if r.startswith('<p>') and r.endswith('</p>') and r.count('<p>') == 1:
            r = r[3:-4]
        return r
    sheets = []
    for sh in SHEETS:
        c = sh['course']
        sheets.append({'id': sh['id'], 'course': c, 'title': sh['title'], 'week': sh['week'], 'topic': hi(sh['topic'], c),
                       'tasks': [{'nr': t['nr'], 'typ': t['typ'], 'title': hi(t['title'], c), 'statement': h(t['statement'], c),
                                  'needs': h(t['needs'], c), 'approach': h(t['approach'], c), 'pitfall': h(t['pitfall'], c)} for t in sh['tasks']]})
    ladders = []
    for L in LADDERS:
        c = L['course']
        ladders.append({'id': L['id'], 'course': c, 'week': L['week'], 'title': hi(L['title'], c), 'intro': h(L['intro'], c),
                        'tasks': [{'id': '%s-%d' % (L['id'], k), 'level': t['level'], 'title': hi(t['title'], c), 'statement': h(t['statement'], c),
                                   'hint': h(t['hint'], c), 'solution': h(t['solution'], c)} for k, t in enumerate(L['tasks'])]})
    return {'sheets': sheets, 'ladders': ladders}
