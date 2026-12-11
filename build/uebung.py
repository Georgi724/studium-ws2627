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
   {'level': 1, 'title': r'''Komplexe Folge''',
    'statement': r'''Untersuchen Sie die komplexe Folge $z_n = \dfrac{n+i}{n}+\dfrac{i^n}{n^2}$ auf Konvergenz und bestimmen Sie gegebenenfalls den Grenzwert.''',
    'hint': r'''Eine komplexe Folge konvergiert genau dann, wenn Real- und Imaginärteil konvergieren (Satz~4.4). Oder direkt mit $|i^n| = 1$.''',
    'solution': r'''$z_n = 1+\frac in+\frac{i^n}{n^2}$. Es gilt $\bigl|\frac in\bigr| = \frac1n\to0$ und $\bigl|\frac{i^n}{n^2}\bigr| = \frac1{n^2}\to0$. Also $|z_n-1|\le\frac1n+\frac1{n^2}\to0$ und $z_n\to1$.'''},
   {'level': 2, 'title': r'''Kleine Schritte reichen nicht''',
    'statement': r'''Sei $a_n = \sqrt n$. Zeigen Sie, dass $|a_{n+1}-a_n|\to0$ gilt, $(a_n)$ aber keine Cauchyfolge ist.''',
    'hint': r'''$\sqrt{n+1}-\sqrt n$ mit $\sqrt{n+1}+\sqrt n$ erweitern. Für die Cauchy-Bedingung $m = 4n$ betrachten.''',
    'solution': r'''$\sqrt{n+1}-\sqrt n = \frac1{\sqrt{n+1}+\sqrt n}\le\frac1{2\sqrt n}\to0$. Aber $|a_{4n}-a_n| = 2\sqrt n-\sqrt n = \sqrt n\ge1$ für alle $n\ge1$. Zu $\varepsilon = 1$ gibt es also kein $N$ mit $|a_m-a_n|<1$ für alle $m,n\ge N$. (Ohnehin: Cauchyfolgen sind beschränkt, $\sqrt n$ nicht.)'''},
   {'level': 2, 'title': r'''Bolzano-Weierstraß anwenden''',
    'statement': r'''Zeigen Sie, dass die Folge $a_n = \sin(n)+\dfrac{(-1)^n}{n}$ eine konvergente Teilfolge besitzt. Können Sie den Grenzwert angeben?''',
    'hint': r'''Beschränktheit genügt (Satz~3.21). Den Grenzwert liefert der Satz nicht.''',
    'solution': r'''$|a_n|\le1+1 = 2$, also ist $(a_n)$ beschränkt und besitzt nach Bolzano-Weierstraß (Satz~3.21) eine konvergente Teilfolge. Der Satz ist ein reiner Existenzsatz: Welcher Grenzwert, verrät er nicht.'''},
   {'level': 3, 'title': r'''Cauchy über kleine Schritte''',
    'statement': r'''Sei $(x_n)$ eine reelle Folge mit $|x_n-x_{n+1}|\le2^{-n}$ für alle $n\in\N$. Zeigen Sie, dass $(x_n)$ eine Cauchyfolge ist (Def.~3.22), also konvergiert (Satz~3.25).''',
    'hint': r'''Für $m>n$ die Differenz $x_n-x_m$ als Summe von Einzelschritten schreiben (Teleskopsumme) und mit der geometrischen Summe abschätzen.''',
    'solution': r'''Für $m>n$ gilt mit der Dreiecksungleichung
\[ |x_n-x_m|\le\sum_{k=n}^{m-1}|x_k-x_{k+1}|\le\sum_{k=n}^{m-1}2^{-k}<2^{-n}\sum_{j=0}^\infty2^{-j} = 2^{1-n}. \]
Zu $\varepsilon>0$ wähle $N$ mit $2^{1-N}<\varepsilon$. Dann ist $|x_n-x_m|<\varepsilon$ für alle $m>n\ge N$.\\
\emph{Merke:} Kleine Abstände \emph{benachbarter} Glieder reichen allein nicht ($\sqrt n$ hat Abstände $\to0$). Hier sind die Abstände aber summierbar.'''},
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
   {'level': 2, 'title': r'''Komplexe geometrische Reihe''',
    'statement': r'''Man bestimme (mit Begründung) Real- und Imaginärteil von $\displaystyle\sum_{n=0}^\infty\Bigl(\frac i2\Bigr)^n$.''',
    'hint': r'''Geometrische Reihe mit $q = \frac i2$, $|q| = \frac12<1$. Den Bruch $\frac1{1-q}$ mit dem konjugiert Komplexen des Nenners erweitern (Satz~4.2\,(3)).''',
    'solution': r'''Wegen $|q| = \bigl|\frac i2\bigr| = \frac12<1$ konvergiert die Reihe (Beispiel~(1) in 5.1) mit
\[
\sum_{n=0}^\infty\Bigl(\frac i2\Bigr)^n = \frac1{1-\frac i2} = \frac2{2-i} = \frac{2(2+i)}{(2-i)(2+i)} = \frac{4+2i}5 .
\]
Also Realteil $\frac45$, Imaginärteil $\frac25$.\\
\emph{Probe:} Die geraden Summanden sind $\bigl(\frac i2\bigr)^{2k} = \bigl(-\frac14\bigr)^k$ mit Summe $\frac1{1+\frac14} = \frac45$. Die ungeraden sind $\frac i2\bigl(-\frac14\bigr)^k$ mit Summe $\frac i2\cdot\frac45 = \frac{2i}5$.'''},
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
 {'id': 'lag-summe-quot', 'course': 'lag', 'week': 9, 'title': r'''Summen, Komplemente, Quotienten und Hom''',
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
   {'level': 4, 'title': r'''Projektionen: $f\circ f = f$ (Abgabe-Niveau)''',
    'statement': r'''Sei $f\colon V\to V$ linear mit $f\circ f = f$. Zeigen Sie, dass $\Kern f$ ein Komplement von $\Bild f$ ist.''',
    'hint': r'''Zerlege jedes $v$ als $v = (v-f(v))+f(v)$.''',
    'solution': r'''\emph{Summe:} $v = (v-f(v))+f(v)$ mit $f(v-f(v)) = f(v)-f(f(v)) = 0$, also $v-f(v)\in\Kern f$, und $f(v)\in\Bild f$.\\
\emph{Schnitt:} Ist $w\in\Kern f\cap\Bild f$, so $w = f(u)$ und $0 = f(w) = f(f(u)) = f(u) = w$.\\
Nach Def.~3.71 (konkret: $U\cap W = 0$, $U+W = V$) ist $\Kern f$ ein Komplement von $\Bild f$.'''},
   {'level': 4, 'title': r'''Erster Isomorphiesatz (Abgabe-Niveau)''',
    'statement': r'''Seien $U,U'\subseteq V$ Unterräume. Zeigen Sie, dass $U\to(U+U')/U'$, $u\mapsto\overline u$, einen Isomorphismus $U/(U\cap U')\cong(U+U')/U'$ induziert. Leiten Sie daraus für endlich-dimensionales $V$ die Dimensionsformel (Prop.~3.70) erneut her.''',
    'hint': r'''Homomorphiesatz (Satz~3.79): Es fehlen nur Kern und Surjektivität.''',
    'solution': r'''Die Abbildung ist linear (Inklusion, dann Projektion). \emph{Kern:} $\overline u = 0\iff u\in U'$, also Kern $= U\cap U'$. \emph{Surjektiv:} $\overline{u+u'} = \overline u$, da $u'\in U'$. Satz~3.79 liefert den Isomorphismus.\\
Mit Bem.~3.76: $\dim U-\dim(U\cap U') = \dim(U+U')-\dim U'$, das ist Prop.~3.70.'''},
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
