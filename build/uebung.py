# Wegweiser zu Übungsblättern und Übungsleitern (TeX-Fragmente).
# FORMULIERUNG (verbindlich):
# * Aufgaben aus Übungsblättern ('statement' in SHEETS): EXAKT der Wortlaut des Blattes
#   (inkl. Hinweisen), nichts kürzen oder umformulieren. Nur die Kurz-'title' sind eigene.
# * Unteraufgaben immer als \begin{enumerate}[label=(\alph*)] (Ana) bzw. [label=\alph*)] (LAG),
#   je eine Zeile; längere Formeln abgesetzt mit \[ ... \]. Nichts zusammenquetschen.
# * Eigene Übungsleitern: Formulierung wie auf den Blättern der Professoren
#   („Zeigen Sie, dass …“, „Man bestimme (mit Begründung) …“, „Es sei …“ / „Seien K ein Körper …“).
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
