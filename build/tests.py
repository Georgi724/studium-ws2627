# -*- coding: utf-8 -*-
"""Testvorbereitung (Zwischentests, Klausuren). Wird in core.js als D.tests ausgegeben.
Aufgaben dürfen keine Präsenz-/Abgabeaufgaben eines Blattes vorwegnehmen."""

TESTS = [
{
 'id': 'lag-zt2', 'course': 'lag', 'title': 'Zwischentest 2',
 'date': '2026-12-11', 'time': '12:00', 'room': 'N1',
 'scope': r'''Annahme: Stoff seit dem 1.~Zwischentest (13.11.), also Kapitel~3 bis einschließlich Fr~04.12. (Abschnitte 3.1–3.8). Quotientenräume (Mo~07.12.) als Zusatz. Der Test beginnt um 12:00 s.t., die Vorlesung um 12:15. Er ist also vermutlich kurz, wie Test~1.''',
 'days': [
   {'date': '2026-12-07', 'topics': ['ua']},
   {'date': '2026-12-08', 'topics': ['basis']},
   {'date': '2026-12-09', 'topics': ['dim']},
   {'date': '2026-12-10', 'topics': ['rang', 'summe', 'quot']},
   {'date': '2026-12-11', 'topics': ['probe']},
 ],
 'topics': [
  {'id': 'ua', 'title': 'Unterräume und lineare Abbildungen', 'secs': ['lag-3-1-vektorraeume-und-unterraeume', 'lag-3-2-lineare-abbildungen'],
   'must': r'''\begin{itemize}
\item Unterraum (Def.~3.4) und das Unterraumkriterium (Prop.~3.6): nicht leer, abgeschlossen unter $+$ und Skalarmultiplikation.
\item Durchschnitte von Unterräumen sind Unterräume (Prop.~3.8), Vereinigungen im Allgemeinen nicht.
\item Lineare Abbildung (Def.~3.9). Kern und Bild sind Unterräume (Prop.~3.12).
\item $\varphi$ injektiv $\iff\Kern\varphi = 0$ (Prop.~3.11).
\item Isomorphismus (Def.~3.16) $\iff$ lineare Bijektion (Prop.~3.18).
\end{itemize}''',
   'tasks': [
    {'kind': 'Wahr/Falsch', 'title': 'Unterraum oder nicht?',
     'statement': r'''Entscheiden Sie jeweils mit kurzer Begründung, ob $U$ ein Unterraum ist:
\begin{enumerate}[label=\alph*)]
\item $U = \{(x,y)^T\in\R^2\mid xy = 0\}\subseteq\R^2$,
\item $U = \{(x,y,z)^T\in\R^3\mid x+2y = z\}\subseteq\R^3$,
\item $U = \{f\colon\R\to\R\mid f(0) = 1\}\subseteq\operatorname{Abb}(\R,\R)$.
\end{enumerate}''',
     'solution': r'''a) Nein: $(1,0)^T,(0,1)^T\in U$, aber $(1,1)^T\notin U$.\\
b) Ja: $U$ ist der Kern der linearen Abbildung $(x,y,z)\mapsto x+2y-z$ (Prop.~3.12). Alternativ mit dem Unterraumkriterium.\\
c) Nein: Die Nullfunktion liegt nicht in $U$.'''},
    {'kind': 'Rechnen', 'title': 'Kern bestimmen',
     'statement': r'''Sei $\varphi\colon\R^3\to\R^2$, $(x,y,z)^T\mapsto(x-y,\ y-z)^T$. Zeigen Sie, dass $\varphi$ linear ist, bestimmen Sie $\Kern\varphi$ und entscheiden Sie, ob $\varphi$ injektiv ist.''',
     'solution': r'''Beide Komponenten sind Linearkombinationen der Koordinaten, also ist $\varphi$ linear (Additivität und Homogenität nachrechnen).\\
$\varphi(x,y,z) = 0\iff x = y$ und $y = z$. Also $\Kern\varphi = \R\cdot(1,1,1)^T\neq0$. Nach Prop.~3.11 ist $\varphi$ nicht injektiv.'''},
    {'kind': 'Kurzbeweis', 'title': 'Der Kern ist ein Unterraum',
     'statement': r'''Sei $\varphi\colon V\to W$ $K$-linear. Zeigen Sie, dass $\varphi(0) = 0$ gilt und dass $\Kern\varphi$ ein Unterraum von $V$ ist.''',
     'solution': r'''$\varphi(0) = \varphi(0+0) = \varphi(0)+\varphi(0)$, also $\varphi(0) = 0$. Damit $0\in\Kern\varphi$.\\
Sind $u,v\in\Kern\varphi$ und $\lambda\in K$, so ist $\varphi(u+v) = \varphi(u)+\varphi(v) = 0$ und $\varphi(\lambda u) = \lambda\varphi(u) = 0$. Mit Prop.~3.6 folgt die Behauptung.'''},
   ]},
  {'id': 'basis', 'title': 'Erzeugendensysteme, lineare Unabhängigkeit, Basen', 'secs': ['lag-3-3-erzeugendensysteme-lineare-unabhaengigkeit-basen', 'lag-3-4-der-freie-vektorraum'],
   'must': r'''\begin{itemize}
\item Erzeugter Unterraum (Def.~3.19) $=$ Menge aller Linearkombinationen (Prop.~3.23).
\item Linear unabhängig, Erzeugendensystem, Basis (Def.~3.28): Die Definitionen solltest du wörtlich aufschreiben können.
\item Basis $\iff$ jeder Vektor ist eindeutig als Linearkombination darstellbar (Prop.~3.31).
\item Charakterisierung (Prop.~3.39): Basis $\iff$ maximal linear unabhängig $\iff$ minimales Erzeugendensystem.
\item Eine lineare Abbildung ist durch beliebige Werte auf einer Basis eindeutig festgelegt (Kor.~3.37).
\end{itemize}''',
   'tasks': [
    {'kind': 'Rechnen', 'title': 'Linear unabhängig?',
     'statement': r'''Sind die Vektoren
\[ \begin{pmatrix}1\\2\\3\end{pmatrix},\quad\begin{pmatrix}4\\5\\6\end{pmatrix},\quad\begin{pmatrix}7\\8\\9\end{pmatrix}\in\R^3 \]
linear unabhängig?''',
     'solution': r'''Nein: $1\cdot(1,2,3)^T-2\cdot(4,5,6)^T+1\cdot(7,8,9)^T = 0$ ist eine nicht-triviale Linearkombination der Null.\\
\emph{So findet man sie:} Die Differenzen $(3,3,3)^T$ sind gleich, also $(7,8,9)-(4,5,6) = (4,5,6)-(1,2,3)$.'''},
    {'kind': 'Wahr/Falsch', 'title': 'Vier Aussagen',
     'statement': r'''Wahr oder falsch? Begründen Sie kurz.
\begin{enumerate}[label=\alph*)]
\item Jede Teilfamilie einer linear unabhängigen Familie ist linear unabhängig.
\item Eine Familie, die den Nullvektor enthält, ist linear abhängig.
\item Sind $(v_1,v_2)$ und $(v_2,v_3)$ linear unabhängig, so auch $(v_1,v_2,v_3)$.
\item Jedes Erzeugendensystem von $\R^2$ hat mindestens zwei Vektoren.
\end{enumerate}''',
     'solution': r'''a) Wahr: Eine Linearkombination der Teilfamilie ist eine der ganzen Familie (übrige Koeffizienten $0$).\\
b) Wahr: $1\cdot0 = 0$ ist nicht-trivial.\\
c) Falsch: $v_3 = v_1 = e_1$, $v_2 = e_2$.\\
d) Wahr: Ein einzelner Vektor erzeugt höchstens eine Gerade.'''},
    {'kind': 'Kurzbeweis', 'title': 'Neue Basis aus alter',
     'statement': r'''Sei $V$ ein $\R$-Vektorraum mit Basis $(v_1,v_2)$. Zeigen Sie, dass auch $(v_1+v_2,\ v_1-v_2)$ eine Basis von $V$ ist.''',
     'solution': r'''\emph{Linear unabhängig:} Aus $a(v_1+v_2)+b(v_1-v_2) = 0$ folgt $(a+b)v_1+(a-b)v_2 = 0$. Also $a+b = 0$ und $a-b = 0$, also $a = b = 0$.\\
\emph{Erzeugend:} $v_1 = \frac12\bigl((v_1+v_2)+(v_1-v_2)\bigr)$ und $v_2 = \frac12\bigl((v_1+v_2)-(v_1-v_2)\bigr)$ liegen im Erzeugnis, also auch ganz $V$.\\
(Kürzer ab Kapitel 3.5: Zwei linear unabhängige Vektoren im 2-dimensionalen $V$ bilden eine Basis, Kor.~3.48.)'''},
   ]},
  {'id': 'dim', 'title': 'Austauschsatz und Dimension', 'secs': ['lag-3-5-austauschsatz-und-dimension', 'lag-3-6-basen-in-beliebigen-vektorraeumen'],
   'must': r'''\begin{itemize}
\item Austauschsatz (Satz~3.40), vor allem die Folgerungen: Basisauswahl (Kor.~3.41), Basisergänzung (Kor.~3.43), alle Basen gleich lang (Kor.~3.45).
\item Dimension (Def.~3.46), Standardbeispiele: $\dim K^n = n$, $\dim\{0\} = 0$.
\item Kor.~3.48: In $\dim V = n$ sind mehr als $n$ Vektoren linear abhängig, weniger als $n$ kein Erzeugendensystem, und genau $n$ linear unabhängige bilden eine Basis.
\item Kor.~3.49: $U\subseteq V$ $\Rightarrow\dim U\le\dim V$, und bei Gleichheit $U = V$.
\item Jeder Vektorraum hat eine Basis (Kor.~3.57, mit dem Lemma von Zorn).
\end{itemize}''',
   'tasks': [
    {'kind': 'Rechnen', 'title': 'Basis eines Lösungsraums',
     'statement': r'''Bestimmen Sie eine Basis und die Dimension von
\[ U = \{(x,y,z,w)^T\in\R^4\mid x+y = 0,\ z = 2w\}. \]''',
     'solution': r'''Freie Variablen $y$ und $w$: $(x,y,z,w) = (-y,y,2w,w) = y(-1,1,0,0)+w(0,0,2,1)$.\\
Also erzeugen $(-1,1,0,0)^T,(0,0,2,1)^T$ den Raum $U$. Sie sind linear unabhängig (die zweite bzw.\ vierte Koordinate erzwingt Koeffizient $0$). Basis, $\dim U = 2$.'''},
    {'kind': 'Wahr/Falsch', 'title': 'In einem 4-dimensionalen Raum',
     'statement': r'''Sei $\dim_KV = 4$. Wahr oder falsch?
\begin{enumerate}[label=\alph*)]
\item Fünf Vektoren in $V$ sind immer linear abhängig.
\item Drei Vektoren können $V$ erzeugen.
\item Vier linear unabhängige Vektoren bilden eine Basis.
\item Ist $U\subseteq V$ ein Unterraum mit $\dim U = 4$, so ist $U = V$.
\end{enumerate}''',
     'solution': r'''a) Wahr (Kor.~3.48 a). b) Falsch (Kor.~3.48 b). c) Wahr (Kor.~3.48). d) Wahr (Kor.~3.49).'''},
    {'kind': 'Rechnen', 'title': 'Basis ergänzen',
     'statement': r'''Ergänzen Sie $(1,1,0,0)^T,(0,1,1,0)^T$ zu einer Basis von $\R^4$ und begründen Sie, dass das Ergebnis eine Basis ist.''',
     'solution': r'''Nimm $e_3,e_4$ dazu. Aus $a(1,1,0,0)+b(0,1,1,0)+ce_3+de_4 = 0$ folgt koordinatenweise $a = 0$, $a+b = 0$, $b+c = 0$, $d = 0$, also alle $0$. Vier linear unabhängige Vektoren im $\R^4$ sind eine Basis (Kor.~3.48).'''},
   ]},
  {'id': 'rang', 'title': 'Rangsatz', 'secs': ['lag-3-7-der-rangsatz'],
   'must': r'''\begin{itemize}
\item Rangsatz (Satz~3.61): $\dim\Kern\varphi+\dim\Bild\varphi = \dim V$, mit der Beweisidee (Kernbasis zu einer Basis von $V$ ergänzen).
\item Rang (Def.~3.63): $\operatorname{rg}\varphi = \dim\Bild\varphi$.
\item Kor.~3.64: Bei $\dim V = \dim W$ gilt injektiv $\iff$ surjektiv $\iff$ bijektiv.
\end{itemize}''',
   'tasks': [
    {'kind': 'Rechnen', 'title': 'Rang und Kern',
     'statement': r'''Sei $\varphi\colon\R^4\to\R^2$, $(x,y,z,w)^T\mapsto(x+y,\ z+w)^T$. Bestimmen Sie $\operatorname{rg}\varphi$, $\dim\Kern\varphi$ und eine Basis von $\Kern\varphi$.''',
     'solution': r'''$\varphi(e_1) = e_1$, $\varphi(e_3) = e_2$, also ist $\varphi$ surjektiv und $\operatorname{rg}\varphi = 2$. Rangsatz: $\dim\Kern\varphi = 4-2 = 2$.\\
Kern: $y = -x$, $w = -z$, Basis $(1,-1,0,0)^T,(0,0,1,-1)^T$.'''},
    {'kind': 'Wahr/Falsch', 'title': 'Was der Rangsatz verbietet',
     'statement': r'''Wahr oder falsch? Begründen Sie mit dem Rangsatz.
\begin{enumerate}[label=\alph*)]
\item Es gibt eine injektive lineare Abbildung $\R^3\to\R^2$.
\item Es gibt eine surjektive lineare Abbildung $\R^3\to\R^2$.
\item Ist $\varphi\colon\R^5\to\R^5$ linear mit $\Kern\varphi = 0$, so ist $\varphi$ surjektiv.
\item Ist $\dim V = 7$ und $\operatorname{rg}\varphi = 3$, so ist $\dim\Kern\varphi = 4$.
\end{enumerate}''',
     'solution': r'''a) Falsch: $\dim\Kern\varphi = 3-\operatorname{rg}\varphi\ge3-2 = 1$.\\
b) Wahr: zum Beispiel $(x,y,z)\mapsto(x,y)$.\\
c) Wahr: Kor.~3.64.\\
d) Wahr: $7-3 = 4$.'''},
    {'kind': 'Kurzbeweis', 'title': 'Zu großer Startraum',
     'statement': r'''Seien $V,W$ endlich-dimensional mit $\dim V>\dim W$ und $\varphi\colon V\to W$ linear. Zeigen Sie, dass $\varphi$ nicht injektiv ist.''',
     'solution': r'''Nach dem Rangsatz ist $\dim\Kern\varphi = \dim V-\dim\Bild\varphi\ge\dim V-\dim W>0$, da $\Bild\varphi\subseteq W$ (Kor.~3.49). Also $\Kern\varphi\neq0$ und $\varphi$ ist nach Prop.~3.11 nicht injektiv.'''},
   ]},
  {'id': 'summe', 'title': 'Summen, Dimensionsformel, Komplemente', 'secs': ['lag-3-8-direkte-summen-summen-und-komplemente'],
   'must': r'''\begin{itemize}
\item Direkte Summe $U\oplus V$ (Def.~3.66) und $\dim(U\oplus V) = \dim U+\dim V$ (Prop.~3.67).
\item Summe $U+W = \{u+w\}$ (Def.~3.68), Unterschied zu $U\cup W$.
\item Dimensionsformel (Prop.~3.70): $\dim(U+W) = \dim U+\dim W-\dim(U\cap W)$.
\item Komplement (Def.~3.71): $U\cap W = 0$ und $U+W = V$. Existiert immer, ist nicht eindeutig, $\dim W = \dim V-\dim U$ (Prop.~3.73).
\end{itemize}''',
   'tasks': [
    {'kind': 'Rechnen', 'title': 'Schnitt zweier Ebenen',
     'statement': r'''Seien $U = \langle(1,0,1)^T,(0,1,1)^T\rangle$ und $W = \langle(1,1,0)^T,(0,0,1)^T\rangle$ im $\R^3$. Bestimmen Sie $\dim(U+W)$, $\dim(U\cap W)$ und einen Vektor $\neq0$ in $U\cap W$.''',
     'solution': r'''$e_3\in W$, also $(1,0,0)^T = (1,0,1)^T-e_3$ und $(0,1,0)^T = (0,1,1)^T-e_3$ in $U+W$. Damit $U+W = \R^3$, $\dim = 3$, und $\dim(U\cap W) = 2+2-3 = 1$.\\
Ansatz $(a,b,a+b) = (c,c,d)$ ergibt $a = b = c$, $d = 2a$. Zum Beispiel $(1,1,2)^T\in U\cap W$.'''},
    {'kind': 'Wahr/Falsch', 'title': 'Vier Aussagen',
     'statement': r'''Wahr oder falsch?
\begin{enumerate}[label=\alph*)]
\item $U\cup W$ ist für Unterräume $U,W$ immer ein Unterraum.
\item Zwei 3-dimensionale Unterräume des $\R^4$ schneiden sich mindestens in einem 2-dimensionalen Unterraum.
\item Jeder Unterraum hat genau ein Komplement.
\item Ist $\dim V = 5$ und $\dim U = 2$, so hat jedes Komplement von $U$ Dimension $3$.
\end{enumerate}''',
     'solution': r'''a) Falsch: $x$- und $y$-Achse im $\R^2$. b) Wahr: $\dim(U\cap W)\ge3+3-4 = 2$. c) Falsch: Zur $x$-Achse im $\R^2$ ist jede andere Gerade durch $0$ ein Komplement. d) Wahr (Prop.~3.73).'''},
    {'kind': 'Kurzbeweis', 'title': 'Komplement nachweisen',
     'statement': r'''Sei $U = \{(x,y,z)^T\in\R^3\mid x+y+z = 0\}$. Zeigen Sie, dass $W = \langle e_3\rangle$ ein Komplement von $U$ ist.''',
     'solution': r'''$e_3\notin U$ (Koordinatensumme $1$), also $U\cap W = 0$, denn $W$ ist eine Gerade. $U$ ist eine Ebene ($\dim 2$, Kern einer surjektiven Abbildung nach $\R$). Dimensionsformel: $\dim(U+W) = 2+1-0 = 3$, also $U+W = \R^3$ (Kor.~3.49).'''},
   ]},
  {'id': 'quot', 'title': 'Quotientenräume (Zusatz)', 'secs': ['lag-3-9-quotientenvektorraeume'], 'lesson': 'lag-1207',
   'must': r'''Nur falls der Stoff vom Montag mit drankommt:
\begin{itemize}
\item $v\sim w\iff v-w\in U$, Klassen $v+U$ (Lemma~3.74), $V/U$ (Prop.~3.75).
\item $\operatorname{pr}\colon V\to V/U$ ist surjektiv mit Kern $U$, also $\dim V/U = \dim V-\dim U$ (Bem.~3.76).
\item Homomorphiesatz (Satz~3.79): $V/\Kern\varphi\cong\Bild\varphi$.
\end{itemize}''',
   'tasks': [
    {'kind': 'Wahr/Falsch', 'title': 'Drei Aussagen',
     'statement': r'''Sei $U\subseteq V$ ein Unterraum. Wahr oder falsch?
\begin{enumerate}[label=\alph*)]
\item $v+U$ ist für jedes $v\in V$ ein Unterraum von $V$.
\item $\overline v = \overline w$ in $V/U$ genau dann, wenn $v-w\in U$.
\item $\dim\R^5/\langle e_1,e_2\rangle = 3$.
\end{enumerate}''',
     'solution': r'''a) Falsch: Für $v\notin U$ liegt $0$ nicht in $v+U$. b) Wahr (Definition von $\sim$). c) Wahr: $5-2 = 3$ (Bem.~3.76).'''},
    {'kind': 'Rechnen', 'title': 'Homomorphiesatz anwenden',
     'statement': r'''Sei $\varphi\colon\R^3\to\R$, $(x,y,z)^T\mapsto x+y+z$. Was liefert der Homomorphiesatz, und welche Dimension hat $\Kern\varphi$?''',
     'solution': r'''$\varphi$ ist surjektiv ($\varphi(e_1) = 1$), also $\R^3/\Kern\varphi\cong\R$. Daraus $\dim\Kern\varphi = 3-1 = 2$: Der Kern ist die Ebene $x+y+z = 0$.'''},
   ]},
 ],
 'probe': {'minutes': 15, 'tasks': [
   {'kind': 'Definition', 'title': 'Definitionen',
    'statement': r'''Sei $V$ ein $K$-Vektorraum und $(v_i)_{i\in I}$ eine Familie in $V$. Definieren Sie, wann $(v_i)_{i\in I}$ linear unabhängig ist und wann sie eine Basis von $V$ ist.''',
    'solution': r'''Linear unabhängig: Ist $\sum_{i\in I}\lambda_iv_i = 0$ mit $(\lambda_i)\in K^{(I)}$ (fast alle $0$), so sind alle $\lambda_i = 0$.\\
Basis: linear unabhängig und ein Erzeugendensystem, also $\langle v_i\mid i\in I\rangle_K = V$ (Def.~3.28).'''},
   {'kind': 'Rechnen', 'title': 'Kern und Rang',
    'statement': r'''Sei $\varphi\colon\R^3\to\R^3$, $(x,y,z)^T\mapsto(x+z,\ y+z,\ x+y+2z)^T$. Bestimmen Sie $\Kern\varphi$ und $\operatorname{rg}\varphi$. Ist $\varphi$ surjektiv?''',
    'solution': r'''$x+z = 0$ und $y+z = 0$ ergibt $x = y = -z$. Die dritte Gleichung ist dann automatisch erfüllt ($-2z+2z = 0$). Also $\Kern\varphi = \R(-1,-1,1)^T$, $\dim = 1$, und nach dem Rangsatz $\operatorname{rg}\varphi = 2$. Nicht surjektiv.'''},
   {'kind': 'Wahr/Falsch', 'title': 'Drei Aussagen',
    'statement': r'''Wahr oder falsch? Begründen Sie jeweils kurz.
\begin{enumerate}[label=\alph*)]
\item Ist $\dim V = 3$ und $U\subseteq V$ ein Unterraum mit $\dim U = 3$, so gilt $U = V$.
\item Jede lineare Abbildung $\R^2\to\R^3$ ist injektiv.
\item Zwei 2-dimensionale Unterräume des $\R^3$ haben stets einen Schnitt $\neq0$.
\end{enumerate}''',
    'solution': r'''a) Wahr (Kor.~3.49). b) Falsch: die Nullabbildung. c) Wahr: $\dim(U\cap W)\ge2+2-3 = 1$ (Prop.~3.70).'''},
   {'kind': 'Kurzbeweis', 'title': 'Bild eines Erzeugendensystems',
    'statement': r'''Sei $\varphi\colon V\to W$ linear und $(v_1,\dots,v_n)$ ein Erzeugendensystem von $V$. Zeigen Sie, dass $(\varphi(v_1),\dots,\varphi(v_n))$ ein Erzeugendensystem von $\Bild\varphi$ ist.''',
    'solution': r'''Sei $w\in\Bild\varphi$, also $w = \varphi(v)$ für ein $v\in V$. Schreibe $v = \sum\lambda_iv_i$. Dann $w = \varphi(v) = \sum\lambda_i\varphi(v_i)$ wegen Linearität. Umgekehrt liegen alle $\varphi(v_i)$ in $\Bild\varphi$.'''},
 ]},
 'merk': r'''\textbf{Die wichtigsten Formeln}
\begin{itemize}
\item Rangsatz: $\dim\Kern\varphi+\operatorname{rg}\varphi = \dim V$.
\item Dimensionsformel: $\dim(U+W) = \dim U+\dim W-\dim(U\cap W)$.
\item $\dim(U\oplus V) = \dim U+\dim V$, \quad $\dim V/U = \dim V-\dim U$, \quad Komplement: $\dim W = \dim V-\dim U$.
\end{itemize}
\textbf{Die Standardargumente}
\begin{itemize}
\item \emph{Injektiv zeigen:} Kern ausrechnen, $\Kern\varphi = 0$ (Prop.~3.11).
\item \emph{Bijektiv bei gleicher Dimension:} Es reicht injektiv oder surjektiv (Kor.~3.64).
\item \emph{Basis zeigen in $\dim V = n$:} $n$ Vektoren und linear unabhängig reicht (Kor.~3.48).
\item \emph{Gleichheit von Unterräumen:} $U\subseteq W$ und $\dim U = \dim W<\infty$ (Kor.~3.49).
\item \emph{Gibt es so eine Abbildung?} Werte auf einer Basis frei wählbar (Kor.~3.37). Nicht möglich, wenn der Rangsatz verletzt wäre.
\item \emph{Schnitt abschätzen:} $\dim(U\cap W)\ge\dim U+\dim W-\dim V$.
\item \emph{Gegenbeispiele:} fast immer mit $e_1,e_2$ im $\R^2$ oder der Nullabbildung.
\end{itemize}
\textbf{Definitionen, die du wörtlich aufschreiben können solltest}
\begin{itemize}
\item Unterraum, lineare Abbildung, Kern, Bild, Isomorphismus,
\item linear unabhängig, Erzeugendensystem, Basis, Dimension, Rang,
\item Summe, direkte Summe, Komplement.
\end{itemize}''',
},
{
 'id': 'ana-t0108', 'course': 'ana', 'title': 'Test (Fr 08.01.)',
 'date': '2027-01-08', 'time': '09:00', 'room': 'N1',
 'scope': r'''Test in der Vorlesung, Beginn 9:00, Dauer 60 Minuten. Der genaue Stoff ist nicht bekannt. \textbf{Annahme:} Kapitel~2–5 mit Schwerpunkt ab Kapitel~2/3 (reelle Zahlen, Folgen, komplexe Zahlen, Reihen bis zum Cauchyprodukt). Kapitel~1 (Peano, Induktion, Mächtigkeit) wird nicht eigens wiederholt; Induktion kommt in den Lektionen nebenbei vor.\\
\textbf{Plan für die Ferien:} pro Lerntag ca.\ 1 Stunde, nämlich Lektion (ca.\ 25 Min.), Selbst-Check (5 Min.) und Testaufgaben (ca.\ 30 Min., erst selbst versuchen, dann Lösung). Frei sind Do~24.12., Fr~25.12., Do~31.12.\ und Fr~01.01. Am Mi~06.01.\ schreibst du den Probetest unter echten Bedingungen (60 Min., ohne Skript). Am Do~07.01.\ nur noch Probetest-Fehler nacharbeiten und das Merkblatt lesen.\\
\textbf{Quelle für 15.12.:} Von der Vorlesung am 15.12.\ gibt es keine Fotos; die Aussagen 5.4–5.15 (Vergleichskriterien, absolute Konvergenz, Leibniz, Quotienten-/Wurzelkriterium, Umordnung) stehen im Skript „Di 15.12.“ aus dem Kurzskript, die Lektionen benutzen diese Nummern. Blatt~9 (Abgabe ebenfalls 08.01.) läuft getrennt im Bereich Üben.''',
 'days': [
   {'date': '2026-12-23', 'topics': ['koerper']},
   {'date': '2026-12-26', 'topics': ['sup']},
   {'date': '2026-12-27', 'topics': ['konv']},
   {'date': '2026-12-28', 'topics': ['monoton']},
   {'date': '2026-12-29', 'topics': ['cauchy']},
   {'date': '2026-12-30', 'topics': ['komplex']},
   {'date': '2027-01-02', 'topics': ['reihen']},
   {'date': '2027-01-03', 'topics': ['vergleich']},
   {'date': '2027-01-04', 'topics': ['qw']},
   {'date': '2027-01-05', 'topics': ['doppel']},
   {'date': '2027-01-06', 'topics': ['probe']},
 ],
 'topics': [
  {'id': 'koerper', 'title': 'Angeordnete Körper, Betrag, Archimedes', 'secs': ['ana-2-1-koerperaxiome', 'ana-2-2-das-archimedische-axiom'],
 'must': r'''\begin{itemize}
\item Körper (Def.~2.2): $(\K,+)$ und $(\K\setminus\{0\},\cdot)$ abelsche Gruppen, Distributivgesetz.
\item Angeordneter Körper (Def.~2.4): $a>b\iff a-b>0$ und $a,b>0\Rightarrow ab>0$. Die Rechenregeln aus Satz~2.5 sicher benutzen, vor allem (4): Multiplikation mit $c<0$ dreht die Ungleichung um. Und (6): Quadrate von $a\neq0$ sind $>0$.
\item Bernoullische Ungleichung (Satz~2.7) $(1+x)^n>1+nx$ für $x>-1$, $x\neq0$, $n\ge2$, samt Induktionsbeweis.
\item Betrag (Def.~2.8) und Satz~2.9. Die Übersetzung $|x-a|<r\iff a-r<x<a+r$. Betragsungleichungen mit Fallunterscheidung lösen.
\item Dreiecksungleichung (Satz~2.10) mit Beweis und inverse Dreiecksungleichung (Kor.~2.11) $\bigl||x|-|y|\bigr|\le|x\pm y|$.
\item Archimedisches Axiom (Def.~2.12) wörtlich, Satz~2.13\,(3): Zu jedem $\varepsilon>0$ gibt es $n\in\N$ mit $\frac1n<\varepsilon$, mit Beweis.
\end{itemize}''',
 'tasks': [
  {'kind': 'Definition', 'title': 'Die drei Grunddefinitionen',
   'statement': r'''Geben Sie die Definitionen an:
\begin{enumerate}[label=\alph*)]
\item Körper,
\item angeordneter Körper,
\item archimedisch angeordneter Körper.
\end{enumerate}''',
   'solution': r'''a) (Def.~2.2) Eine Menge $\K$ mit Verknüpfungen $+$ und $\cdot$ heißt Körper, falls (K1) $(\K,+)$ eine abelsche Gruppe mit Neutralelement $0$ ist, (K2) $(\K\setminus\{0\},\cdot)$ eine abelsche Gruppe mit Neutralelement $1$ ist und (K3) $a(b+c) = ab+ac$ für alle $a,b,c\in\K$ gilt.\\
b) (Def.~2.4) Ein Körper $\K$ mit einer Ordnungsrelation $\le$ heißt angeordnet, falls für alle $a,b\in\K$ gilt: (1) $a>b\iff a-b>0$, (2) $a>0$, $b>0\Rightarrow ab>0$.\\
c) (Def.~2.12) Ein Körper heißt archimedisch angeordnet, wenn er angeordnet ist und für jedes $x\in\K$ ein $n\in\N$ mit $n>x$ existiert.'''},
  {'kind': 'Rechnen', 'title': 'Betragsungleichungen lösen',
   'statement': r'''Bestimmen Sie jeweils die Menge aller $x\in\R$, die die Ungleichung erfüllen:
\begin{enumerate}[label=\alph*)]
\item $|x+1|+|x-3|<6$,
\item $|2x-1|\ge|x+2|$.
\end{enumerate}''',
   'solution': r'''a) Die Inhalte wechseln das Vorzeichen bei $x = -1$ und $x = 3$.
\begin{itemize}
\item $x\ge3$: $(x+1)+(x-3) = 2x-2<6\iff x<4$. Lösungen $3\le x<4$.
\item $-1\le x<3$: $(x+1)-(x-3) = 4<6$, immer wahr. Lösungen $-1\le x<3$.
\item $x<-1$: $-(x+1)-(x-3) = -2x+2<6\iff x>-2$. Lösungen $-2<x<-1$.
\end{itemize}
Lösungsmenge: $(-2,4)$.\\
b) Beide Seiten sind $\ge0$. Für $u,v\ge0$ gilt $u\ge v\iff u^2\ge v^2$ (Lemma~2.21). Also
\[ (2x-1)^2\ge(x+2)^2\iff4x^2-4x+1\ge x^2+4x+4\iff3x^2-8x-3\ge0\iff(3x+1)(x-3)\ge0. \]
Ein Produkt ist $\ge0$, wenn beide Faktoren $\ge0$ oder beide $\le0$ sind: $x\ge3$ oder $x\le-\frac13$.\\
Lösungsmenge: $(-\infty,-\frac13]\cup[3,\infty)$. Probe: $x = 0$: $1\ge2$ falsch \checkmark; $x = 3$: $5\ge5$ \checkmark.'''},
  {'kind': 'Kurzbeweis', 'title': 'Eine verschärfte Bernoulli-Ungleichung',
   'statement': r'''Zeigen Sie mit vollständiger Induktion: Für alle $x\in\R$ mit $x\ge0$ und alle $n\in\N$ gilt
\[ (1+x)^n\ge1+nx+\frac{n(n-1)}2x^2. \]''',
   'solution': r'''\emph{Induktionsanfang} $n = 1$: $(1+x)^1 = 1+x = 1+1\cdot x+0\cdot x^2$. \checkmark\\
\emph{Induktionsvoraussetzung:} Für ein $n\in\N$ gelte $(1+x)^n\ge1+nx+\frac{n(n-1)}2x^2$.\\
\emph{Induktionsschritt:} Wegen $x\ge0$ ist $1+x>0$. Multiplikation der Voraussetzung mit $1+x$ (Satz~2.5\,(4)) ergibt
\begin{align*}
(1+x)^{n+1} &\ge(1+x)\Bigl(1+nx+\frac{n(n-1)}2x^2\Bigr) = 1+nx+\frac{n(n-1)}2x^2+x+nx^2+\frac{n(n-1)}2x^3\\
&\ge1+(n+1)x+\Bigl(\frac{n(n-1)}2+n\Bigr)x^2 = 1+(n+1)x+\frac{(n+1)n}2x^2,
\end{align*}
denn $\frac{n(n-1)}2x^3\ge0$ wegen $x\ge0$, und $\frac{n(n-1)}2+n = \frac{n^2+n}2 = \frac{(n+1)n}2$. Das ist die Behauptung für $n+1$.\\
\emph{Hinweis:} $x\ge0$ wird zweimal gebraucht: für $1+x>0$ und für $x^3\ge0$.'''},
  {'kind': 'Beweis', 'title': 'Dreiecksungleichung und Archimedes',
   'statement': r'''\begin{enumerate}[label=\alph*)]
\item Zeigen Sie: Ist $x\in\R$ mit $|x-2|<1$, so gilt $|x^2-4|<5$.
\item Zeigen Sie: Zu jedem $\varepsilon>0$ gibt es ein $n\in\N$ mit $\dfrac5{3n-1}<\varepsilon$.
\item Seien $a,b\in\R$ mit $a\le b+\frac1n$ für alle $n\in\N$. Zeigen Sie $a\le b$.
\end{enumerate}''',
   'solution': r'''a) Nach Satz~2.9\,(5) ist $|x^2-4| = |x-2|\cdot|x+2|$. Mit der Dreiecksungleichung (Satz~2.10) gilt $|x+2| = |(x-2)+4|\le|x-2|+4<1+4 = 5$. Also $|x^2-4| = |x-2|\cdot|x+2|<1\cdot5 = 5$. (Beim letzten Schritt: Satz~2.5\,(5) mit $0\le|x-2|<1$ und $0\le|x+2|<5$.)\\
b) Sei $\varepsilon>0$. Nach dem Archimedischen Axiom gibt es $n\in\N$ mit $n>\frac13\bigl(\frac5\varepsilon+1\bigr)$. Dann ist $3n-1>\frac5\varepsilon>0$. Multiplikation mit $\frac\varepsilon{3n-1}>0$ ergibt $\varepsilon>\frac5{3n-1}$.\\
(Alternativ: Für $n\in\N$ ist $3n-1\ge2n$, also $\frac5{3n-1}\le\frac5{2n}<\frac3n$. Wähle nach Satz~2.13\,(3) $n$ mit $\frac1n<\frac\varepsilon3$.)\\
c) Angenommen $a>b$. Dann ist $\varepsilon := a-b>0$. Nach Satz~2.13\,(3) gibt es $n\in\N$ mit $\frac1n<a-b$, also $b+\frac1n<a$. Das widerspricht der Voraussetzung $a\le b+\frac1n$. Also $a\le b$.'''},
 ]},
  {'id': 'sup', 'title': 'Supremum, Infimum und Vollständigkeit von ℝ', 'secs': ['ana-2-3-der-dedekindsche-schnitt', 'ana-2-4-die-reellen-zahlen'],
 'must': r'''\begin{itemize}
\item Dedekindscher Schnitt und Schnittzahl (Def.~2.14). Es gibt höchstens eine Schnittzahl (Satz~2.15, Mittelwert-Trick). In $\Q$ hat der $\sqrt2$-Schnitt keine Schnittzahl.
\item Obere Schranke, Supremum, Maximum, Infimum, Minimum (Def.~2.16) wörtlich. Ein Maximum ist ein Supremum, das in der Menge liegt.
\item $\varepsilon$-Form: $a = \sup A\iff$ $x\le a$ für alle $x\in A$ und zu jedem $\varepsilon>0$ gibt es $x\in A$ mit $x>a-\varepsilon$.
\item Rezept für konkrete Mengen: raten, Schranke zeigen, Optimalität (angenommenes Element oder $\varepsilon$ plus Archimedes).
\item Satz~2.17: Mit Dedekind-Axiom (also in $\R$) hat jede nichtleere, nach oben beschränkte Menge ein eindeutiges Supremum. $\inf M = -\sup(-M)$.
\item Satz~2.18: Dedekind $\Rightarrow$ Archimedes, mit Beweis über $\sup\N$.
\item $\sup(A+B) = \sup A+\sup B$ und $\sup(cA) = c\sup A$ für $c>0$ beweisen können. Satz~2.20: $\sqrt[n]x$ existiert eindeutig (Existenz über ein Supremum).
\end{itemize}''',
 'tasks': [
  {'kind': 'Definition', 'title': 'Supremum und Maximum',
   'statement': r'''Sei $A\subseteq\R$ nichtleer. Definieren Sie, wann $a\in\R$ eine obere Schranke, das Supremum und das Maximum von $A$ ist. Formulieren Sie außerdem die $\varepsilon$-Charakterisierung des Supremums.''',
   'solution': r'''(Def.~2.16) $a$ heißt \textbf{obere Schranke} von $A$, falls $b\le a$ für alle $b\in A$.\\
$a$ heißt \textbf{Supremum} von $A$, $a = \sup A$, wenn $a$ eine obere Schranke von $A$ ist und für jede obere Schranke $s$ von $A$ gilt: $a\le s$.\\
$a$ heißt \textbf{Maximum} von $A$, $a = \max A$, wenn $a$ ein Supremum von $A$ ist und $a\in A$ gilt.\\
\textbf{$\varepsilon$-Form:} $a = \sup A$ gilt genau dann, wenn (i) $x\le a$ für alle $x\in A$ und (ii) zu jedem $\varepsilon>0$ ein $x\in A$ mit $x>a-\varepsilon$ existiert.'''},
  {'kind': 'Rechnen', 'title': 'Supremum und Infimum konkreter Mengen',
   'statement': r'''Bestimmen Sie Supremum und Infimum der folgenden Mengen und entscheiden Sie, ob Maximum bzw.\ Minimum existieren. Beweisen Sie Ihre Behauptungen.
\begin{enumerate}[label=\alph*)]
\item $M_1 = \Bigl\{\dfrac{2n+1}{n+2}\Bigm| n\in\N\Bigr\}$,
\item $M_2 = \Bigl\{(-1)^n\dfrac{n}{n+1}\Bigm| n\in\N\Bigr\}$.
\end{enumerate}''',
   'solution': r'''a) Umformen: $\frac{2n+1}{n+2} = \frac{2(n+2)-3}{n+2} = 2-\frac3{n+2}$. Erste Werte: $1,\frac54,\frac75,\frac32,\dots$\\
\emph{Infimum:} Für $n\ge1$ ist $n+2\ge3$, also $\frac3{n+2}\le1$ und $2-\frac3{n+2}\ge1$. Der Wert $1$ wird bei $n = 1$ angenommen. Also $\min M_1 = \inf M_1 = 1$.\\
\emph{Supremum:} (i) $2-\frac3{n+2}<2$ für alle $n$, da $\frac3{n+2}>0$. (ii) Sei $\varepsilon>0$. Nach Archimedes gibt es $n\in\N$ mit $n>\frac3\varepsilon$. Dann ist $n+2>\frac3\varepsilon$, also $\frac3{n+2}<\varepsilon$ und $2-\frac3{n+2}>2-\varepsilon$. Also $\sup M_1 = 2$. Da alle Elemente $<2$ sind, gibt es \textbf{kein Maximum}.\\[0.4em]
b) Erste Werte: $-\frac12,\frac23,-\frac34,\frac45,-\frac56,\dots$\\
\emph{Schranken:} $\bigl|(-1)^n\frac n{n+1}\bigr| = \frac n{n+1}<1$, also $-1<x<1$ für alle $x\in M_2$.\\
\emph{Supremum:} Sei $\varepsilon>0$. Nach Archimedes gibt es $k\in\N$ mit $k>\frac1\varepsilon$. Für das gerade $n := 2k$ gilt $\frac1{n+1}<\frac1k<\varepsilon$, also $(-1)^n\frac n{n+1} = 1-\frac1{n+1}>1-\varepsilon$. Damit $\sup M_2 = 1$.\\
\emph{Infimum:} Für das ungerade $n := 2k+1$ (mit demselben $k$) gilt $\frac1{n+1}<\frac1k<\varepsilon$, also $(-1)^n\frac n{n+1} = -1+\frac1{n+1}<-1+\varepsilon$. Damit $\inf M_2 = -1$.\\
Da alle Elemente echt zwischen $-1$ und $1$ liegen, gibt es \textbf{weder Maximum noch Minimum}.'''},
  {'kind': 'Wahr/Falsch', 'title': 'Aussagen über Suprema',
   'statement': r'''Entscheiden Sie (mit Begründung bzw.\ Gegenbeispiel), ob die Aussagen für alle nichtleeren, beschränkten Mengen $A,B\subseteq\R$ wahr sind:
\begin{enumerate}[label=\alph*)]
\item Jede nichtleere, nach unten beschränkte Teilmenge von $\R$ besitzt ein Minimum.
\item Aus $A\subseteq B$ folgt $\sup A\le\sup B$.
\item Ist $\sup A<\sup B$, so gibt es ein $b\in B$ mit $b>a$ für alle $a\in A$.
\item $\sup\{ab\mid a\in A,\ b\in B\} = \sup A\cdot\sup B$.
\end{enumerate}''',
   'solution': r'''a) Falsch: $A = (0,1]$ ist nach unten durch $0$ beschränkt, $\inf A = 0\notin A$. Jedes $a\in A$ ist kein Minimum, weil $\frac a2\in A$ kleiner ist.\\
b) Wahr: $\sup B$ ist obere Schranke von $B$, also wegen $A\subseteq B$ auch von $A$. Da $\sup A$ die kleinste obere Schranke von $A$ ist, folgt $\sup A\le\sup B$.\\
c) Wahr: Setze $\varepsilon := \sup B-\sup A>0$. Nach der $\varepsilon$-Form gibt es $b\in B$ mit $b>\sup B-\varepsilon = \sup A\ge a$ für alle $a\in A$.\\
d) Falsch: $A = B = \{-2,-1\}$. Dann $\sup A\cdot\sup B = (-1)(-1) = 1$, aber $\{ab\} = \{4,2,1\}$ hat Supremum $4$.'''},
  {'kind': 'Beweis', 'title': 'Supremum einer Summenmenge',
   'statement': r'''Seien $A,B\subseteq\R$ nichtleer und nach oben beschränkt, und sei $A+B := \{a+b\mid a\in A,\ b\in B\}$. Zeigen Sie, dass $\sup(A+B)$ existiert und
\[ \sup(A+B) = \sup A+\sup B \]
gilt.''',
   'solution': r'''Nach Satz~2.17 existieren $s := \sup A$ und $t := \sup B$. Wir zeigen mit der $\varepsilon$-Form, dass $s+t$ das Supremum von $A+B$ ist. ($A+B$ ist nicht leer, da $A,B\neq\emptyset$.)\\
\emph{(i) Obere Schranke:} Sei $x\in A+B$ beliebig, also $x = a+b$ mit $a\in A$, $b\in B$. Wegen $a\le s$ und $b\le t$ ist $x = a+b\le s+t$ (Satz~2.5). Also ist $s+t$ obere Schranke von $A+B$. Insbesondere ist $A+B$ nach oben beschränkt und $\sup(A+B)$ existiert.\\
\emph{(ii) Keine kleinere Schranke:} Sei $\varepsilon>0$. Da $\frac\varepsilon2>0$, gibt es nach der $\varepsilon$-Form $a\in A$ mit $a>s-\frac\varepsilon2$ und $b\in B$ mit $b>t-\frac\varepsilon2$. Dann ist $a+b\in A+B$ und
\[ a+b>\Bigl(s-\frac\varepsilon2\Bigr)+\Bigl(t-\frac\varepsilon2\Bigr) = (s+t)-\varepsilon. \]
Aus (i) und (ii) folgt $\sup(A+B) = s+t = \sup A+\sup B$.'''},
 ]},
  {'id': 'konv', 'title': 'Folgen und Konvergenz, Grenzwertsätze', 'secs': ['ana-3-1-folgen-und-ihre-grenzwerte'],
 'must': r'''\begin{itemize}
\item $\varepsilon$-Umgebung (Def.~3.2) und Konvergenz (Def.~3.3) wörtlich: $\forall\varepsilon>0\ \exists n_0\in\N\ \forall n\ge n_0: |a_n-a|<\varepsilon$.
\item Einen $\varepsilon$-$n_0$-Beweis für eine konkrete Folge führen: Schmierzettel $|a_n-a|\le\frac Cn$, Reinschrift mit $n_0>\frac C\varepsilon$ (Archimedes).
\item Eindeutigkeit des Grenzwerts (Satz~3.4), konvergent $\Rightarrow$ beschränkt (Satz~3.5), also unbeschränkt $\Rightarrow$ divergent.
\item Grenzwertsätze (Sätze~3.6, 3.7) anwenden: durch die höchste Potenz kürzen, Wurzel-Trick mit der dritten binomischen Formel.
\item Nullfolge mal beschränkte Folge ist Nullfolge. Einschließungsregel. Ungleichungen im Grenzwert (Satz~3.8, Kor.~3.9): aus $<$ wird $\le$.
\item Uneigentliche Konvergenz (Def.~3.10), erweiterte Zahlengerade und Satz~3.11, nicht definierte Ausdrücke $\infty-\infty$, $0\cdot\infty$, $\frac\infty\infty$.
\item Divergenz zeigen: unbeschränkt, zwei Teilfolgen mit verschiedenen Grenzwerten oder Widerspruch über Satz~3.6.
\end{itemize}''',
 'tasks': [
  {'kind': 'Definition', 'title': 'Konvergenz und uneigentliche Konvergenz',
   'statement': r'''Sei $(a_n)_{n\in\N}$ eine Folge reeller Zahlen.
\begin{enumerate}[label=(\alph*)]
\item Definieren Sie, wann $(a_n)$ gegen $a\in\R$ konvergiert. Was ist eine Nullfolge?
\item Definieren Sie, wann $(a_n)$ uneigentlich gegen $+\infty$ konvergiert.
\item Ist eine Folge mit $\lim_{n\to\infty}a_n = +\infty$ konvergent? Begründen Sie kurz.
\end{enumerate}''',
   'solution': r'''(a) $(a_n)$ konvergiert gegen $a$, wenn es zu jedem $\varepsilon>0$ ein $n_0\in\N$ gibt mit $|a_n-a|<\varepsilon$ (d.\,h.\ $a_n\in U_\varepsilon(a)$) für alle $n\ge n_0$ (Def.~3.3). Eine Nullfolge ist eine konvergente Folge mit Grenzwert $0$.\\
(b) Zu jedem $c\in\R$ gibt es ein $n_0\in\N$ mit $a_n>c$ für alle $n\ge n_0$ (Def.~3.10).\\
(c) Nein. Eine solche Folge ist nach oben unbeschränkt (zu jedem $c$ gibt es ein $a_n>c$), nach Satz~3.5 also nicht konvergent. „Konvergent“ heißt immer: mit Grenzwert in $\R$.'''},
  {'kind': 'Rechnen', 'title': 'Grenzwerte mit Rechenregeln',
   'statement': r'''Entscheiden Sie (mit Begründung), ob die folgenden Folgen konvergieren, und bestimmen Sie gegebenenfalls den Grenzwert:
\begin{enumerate}[label=(\alph*)]
\item $a_n = \dfrac{2n^2-3n+7}{5n^2+n}$,
\item $b_n = \sqrt{n^2+3n}-n$,
\item $c_n = \dfrac{n\cos(n)}{n^2+1}$,
\item $d_n = (-1)^n+\dfrac3n$.
\end{enumerate}''',
   'solution': r'''(a) Durch $n^2$ kürzen: $a_n = \dfrac{2-\frac3n+\frac7{n^2}}{5+\frac1n}$. Wegen $\frac1n\to0$ folgt mit Satz~3.6 und~3.7: $a_n\to\frac{2-0+0}{5+0} = \frac25$.\\
(b) Mit $\sqrt{n^2+3n}+n$ erweitern:
\[ b_n = \frac{(n^2+3n)-n^2}{\sqrt{n^2+3n}+n} = \frac{3n}{\sqrt{n^2+3n}+n} = \frac3{\sqrt{1+\frac3n}+1}. \]
Es gilt $1\le\sqrt{1+\frac3n}\le1+\frac3n$, denn $(1+\frac3n)^2\ge1+\frac3n\ge1$ und die Wurzel ist monoton (Lemma~2.21). Da $1+\frac3n\to1$, folgt mit der Einschließungsregel $\sqrt{1+\frac3n}\to1$. Nach Satz~3.6/3.7 ist $\lim b_n = \frac3{1+1} = \frac32$.\\
(c) $c_n = \frac n{n^2+1}\cdot\cos(n)$. Es ist $\frac n{n^2+1} = \frac{\frac1n}{1+\frac1{n^2}}\to\frac01 = 0$ und $|\cos(n)|\le1$. Nullfolge mal beschränkte Folge ist eine Nullfolge: Zu $\varepsilon>0$ gibt es $n_0$ mit $\frac n{n^2+1}<\varepsilon$ für $n\ge n_0$, dann $|c_n|\le\frac n{n^2+1}<\varepsilon$. Also $c_n\to0$. (Satz~3.7 ist nicht anwendbar, da $\cos(n)$ nicht konvergiert.)\\
(d) Divergent. Wäre $(d_n)$ konvergent, so wäre nach Satz~3.6 auch $d_n-\frac3n = (-1)^n$ konvergent, da $\frac3n\to0$. Die Folge $(-1)^n$ ist aber divergent: Für $\varepsilon = 1$ und einen möglichen Grenzwert $a$ gälte ab einem $n_0$: $2 = |(-1)^n-(-1)^{n+1}|\le|(-1)^n-a|+|a-(-1)^{n+1}|<2$, Widerspruch.'''},
  {'kind': 'Wahr/Falsch', 'title': 'Aussagen über Grenzwerte',
   'statement': r'''Entscheiden Sie (mit Begründung bzw.\ Gegenbeispiel), ob die folgenden Aussagen für reelle Folgen wahr sind:
\begin{enumerate}[label=(\alph*)]
\item Ist $(a_n)$ konvergent und $(b_n)$ divergent, so ist $(a_n+b_n)$ divergent.
\item Sind $(a_n)$ und $(b_n)$ divergent, so ist $(a_nb_n)$ divergent.
\item Gilt $a_n>0$ für alle $n$ und $a_n\to a$, so ist $a>0$.
\item Ist $(a_n)$ eine Nullfolge und $(b_n)$ eine beliebige Folge, so ist $(a_nb_n)$ eine Nullfolge.
\end{enumerate}''',
   'solution': r'''(a) Wahr. Wäre $(a_n+b_n)$ konvergent, so wäre nach Satz~3.6 auch $b_n = (a_n+b_n)-a_n$ konvergent. Widerspruch.\\
(b) Falsch. $a_n = b_n = (-1)^n$ sind divergent, aber $a_nb_n = 1$ ist konstant, also konvergent.\\
(c) Falsch. $a_n = \frac1n>0$, aber $\lim a_n = 0$. Nach Kor.~3.9 (bzw.\ Satz~3.8) folgt nur $a\ge0$.\\
(d) Falsch. $a_n = \frac1n$, $b_n = n^2$: Dann ist $a_nb_n = n$ unbeschränkt, also divergent (Satz~3.5). Die Aussage stimmt nur, wenn $(b_n)$ beschränkt ist.'''},
  {'kind': 'Beweis', 'title': 'Beweise nach Definition',
   'statement': r'''\begin{enumerate}[label=(\alph*)]
\item Zeigen Sie direkt mit der Definition der Konvergenz (ohne Grenzwertsätze), dass
\[ \lim_{n\to\infty}\frac{4n-1}{2n+5} = 2. \]
\item Zeigen Sie direkt mit der Definition der uneigentlichen Konvergenz, dass $\lim\limits_{n\to\infty}(n^2-5n) = +\infty$.
\end{enumerate}''',
   'solution': r'''(a) \emph{Schmierzettel:} $\Bigl|\frac{4n-1}{2n+5}-2\Bigr| = \Bigl|\frac{4n-1-4n-10}{2n+5}\Bigr| = \frac{11}{2n+5}<\frac{11}{n}$, und $\frac{11}n<\varepsilon\iff n>\frac{11}\varepsilon$.\\
\emph{Beweis:} Sei $\varepsilon>0$ beliebig. Nach dem Archimedischen Axiom gibt es ein $n_0\in\N$ mit $n_0>\frac{11}\varepsilon$. Für alle $n\ge n_0$ gilt
\[ \Bigl|\frac{4n-1}{2n+5}-2\Bigr| = \frac{11}{2n+5}<\frac{11}n\le\frac{11}{n_0}<\varepsilon. \]
Also gilt $\lim\limits_{n\to\infty}\frac{4n-1}{2n+5} = 2$.\\
(b) Sei $c\in\R$ beliebig. Nach dem Archimedischen Axiom gibt es ein $n_0\in\N$ mit $n_0>\max\{c+5,\,5\}$. Für alle $n\ge n_0$ ist $n-5>0$ und $n\ge1$, also
\[ n^2-5n = n(n-5)\ge1\cdot(n-5) = n-5>c. \]
Nach Def.~3.10 gilt $\lim\limits_{n\to\infty}(n^2-5n) = +\infty$.'''},
 ]},
  {'id': 'monoton', 'title': 'Monotone Folgen, Teilfolgen, Häufungswerte, limsup/liminf', 'secs': ['ana-3-1-folgen-und-ihre-grenzwerte', 'ana-3-2-der-satz-von-bolzano-weierstrass'],
 'must': r'''\begin{itemize}
\item Monotonie (Def.~3.12). Monotone Folgen konvergieren in $\overline\R$ (Satz~3.13), beschränkte monotone Folgen in $\R$ (Kor.~3.14).
\item Rekursive Folgen: Schranke und Monotonie per Induktion, Kor.~3.14, dann Grenzwert aus der Fixpunktgleichung, falsche Lösung mit Kor.~3.9 ausschließen.
\item Teilfolge (Def.~3.15) wörtlich. Teilfolgen konvergenter Folgen haben denselben Grenzwert, zwei verschiedene Teilfolgengrenzwerte $\Rightarrow$ divergent.
\item Häufungswert (Def.~3.16) wörtlich. Häufungswerte $=$ Grenzwerte von Teilfolgen (Satz~3.17).
\item $\limsup$ und $\liminf$ (Def.~3.18): $\limsup = \inf_n\sup_{k\ge n}a_k$. Größter bzw.\ kleinster Häufungswert (Satz~3.19\,(4)).
\item Beschränkte Folge: konvergent $\iff\liminf = \limsup$ (Kor.~3.20). Bolzano-Weierstraß (Satz~3.21).
\end{itemize}''',
 'tasks': [
  {'kind': 'Definition', 'title': 'Teilfolge, Häufungswert, Limes superior',
   'statement': r'''Sei $(a_n)_{n\in\N}$ eine Folge reeller Zahlen.
\begin{enumerate}[label=(\alph*)]
\item Definieren Sie den Begriff \emph{Teilfolge} von $(a_n)$.
\item Definieren Sie, wann $a\in\R$ ein \emph{Häufungswert} von $(a_n)$ ist, und geben Sie die Charakterisierung über Teilfolgen an.
\item Definieren Sie $\limsup\limits_{n\to\infty}a_n$ für eine nach oben beschränkte Folge.
\end{enumerate}''',
   'solution': r'''(a) Ist $(n_k)_{k\in\N}$ eine streng monoton wachsende Folge natürlicher Zahlen, so heißt $(a_{n_k})_{k\in\N}$ eine Teilfolge von $(a_n)$ (Def.~3.15).\\
(b) $a$ heißt Häufungswert, wenn es zu jedem $\varepsilon>0$ und jedem $n\in\N$ ein $m>n$ mit $a_m\in U_\varepsilon(a)$ gibt (Def.~3.16). Nach Satz~3.17 ist das äquivalent dazu, dass eine Teilfolge $(a_{n_k})$ mit $\lim_{k\to\infty}a_{n_k} = a$ existiert.\\
(c) $\limsup\limits_{n\to\infty}a_n = \inf\bigl\{\sup\{a_k\mid k\ge n\}\bigm|n\in\N\bigr\}$ (Def.~3.18). Die Folge $b_n = \sup\{a_k\mid k\ge n\}$ ist monoton fallend, der $\limsup$ ist ihr (eigentlicher oder uneigentlicher) Grenzwert.'''},
  {'kind': 'Rechnen', 'title': 'Häufungswerte, limsup und liminf',
   'statement': r'''Bestimmen Sie (mit Begründung) alle Häufungswerte sowie $\limsup$ und $\liminf$ der Folgen
\[ x_n = (-1)^n\,\frac{2n}{n+3}\qquad\text{und}\qquad y_n = \bigl(1+(-1)^n\bigr)\,n+\frac1n\qquad(n\in\N). \]
Sind die Folgen konvergent?''',
   'solution': r'''\textbf{$(x_n)$:} Gerade Indizes: $x_{2k} = \frac{4k}{2k+3} = \frac4{2+\frac3k}\to2$. Ungerade Indizes: $x_{2k-1} = -\frac{2(2k-1)}{2k+2} = -\frac{4-\frac2k}{2+\frac2k}\to-2$. Nach Satz~3.17 sind $2$ und $-2$ Häufungswerte.\\
Keine weiteren: Ist $a'$ ein Häufungswert, gibt es eine Teilfolge $\to a'$. Unendlich viele ihrer Indizes sind gerade oder unendlich viele ungerade. Diese Glieder bilden eine Teilfolge von $(x_{2k})$ bzw.\ $(x_{2k-1})$, konvergieren also gegen $2$ bzw.\ $-2$. Wegen der Eindeutigkeit (Satz~3.4) ist $a'\in\{2,-2\}$.\\
Die Folge ist beschränkt ($|x_n|<2$). Nach Satz~3.19\,(4) bzw.\ Kor.~3.20 ist $\limsup x_n = 2$ (größter Häufungswert) und $\liminf x_n = -2$ (kleinster). Wegen $\liminf\neq\limsup$ ist $(x_n)$ divergent (Kor.~3.20), alternativ: zwei Teilfolgen mit verschiedenen Grenzwerten.\\
\textbf{$(y_n)$:} Für ungerade $n$ ist $y_n = \frac1n\to0$, also ist $0$ ein Häufungswert. Für gerade $n$ ist $y_n = 2n+\frac1n\ge2n$, diese Teilfolge geht gegen $+\infty$ und hat keine konvergente Teilfolge. Mit demselben Argument wie oben ist $0$ der einzige Häufungswert.\\
$(y_n)$ ist nach oben unbeschränkt, also $\limsup y_n = +\infty$ (Satz~3.19\,(2)) und $(y_n)$ divergent (Satz~3.5).\\
Es gilt $y_n>0$ für alle $n$, und für jedes $n$ ist $\inf\{y_k\mid k\ge n\} = 0$, denn alle $y_k$ sind positiv und die ungeraden $y_k = \frac1k$ werden beliebig klein. Also $\liminf y_n = \sup\{0\} = 0$, passend zum kleinsten Häufungswert.'''},
  {'kind': 'Wahr/Falsch', 'title': 'Monotonie, Teilfolgen, Häufungswerte',
   'statement': r'''Entscheiden Sie (mit Begründung bzw.\ Gegenbeispiel), ob die folgenden Aussagen für reelle Folgen wahr sind:
\begin{enumerate}[label=(\alph*)]
\item Jede beschränkte Folge ist konvergent.
\item Ist $(a_n)$ monoton wachsend und besitzt eine konvergente Teilfolge, so ist $(a_n)$ konvergent.
\item Jede Teilfolge einer divergenten Folge ist divergent.
\item Gilt $\liminf\limits_{n\to\infty}a_n = \limsup\limits_{n\to\infty}a_n\in\R$, so ist $(a_n)$ konvergent.
\end{enumerate}''',
   'solution': r'''(a) Falsch. $a_n = (-1)^n$ ist beschränkt, aber divergent. (Richtig ist: Sie besitzt eine konvergente Teilfolge, Bolzano-Weierstraß, Satz~3.21.)\\
(b) Wahr. Sei $a_{n_k}\to a$. Da $(a_{n_k})_k$ monoton wachsend ist, gilt $a_{n_k}\le a$ für alle $k$ (sonst wäre ab einem $k_0$ der Abstand zu $a$ mindestens $a_{n_{k_0}}-a>0$). Zu jedem $n$ gilt wegen $n_n\ge n$ und der Monotonie $a_n\le a_{n_n}\le a$. Also ist $(a_n)$ nach oben beschränkt, monoton wachsend und nach Kor.~3.14 konvergent.\\
(c) Falsch. $a_n = (-1)^n$ ist divergent, aber die Teilfolge $(a_{2k})_k = (1,1,1,\dots)$ konvergiert.\\
(d) Wahr. Ist $\limsup a_n\in\R$, so ist $(a_n)$ nach oben beschränkt (Satz~3.19\,(2)). Ist $\liminf a_n = -\limsup(-a_n)\in\R$, so ist $(-a_n)$ nach oben, also $(a_n)$ nach unten beschränkt (Satz~3.19\,(1),(2)). Für beschränkte Folgen gilt nach Kor.~3.20: $\liminf = \limsup\Rightarrow(a_n)$ konvergent.'''},
  {'kind': 'Beweis', 'title': 'Eine rekursive Folge',
   'statement': r'''Die Folge $(x_n)_{n\in\N}$ sei rekursiv definiert durch
\[ x_1 := 1,\qquad x_{n+1} := \frac{x_n^2+6}5\quad(n\in\N). \]
Zeigen Sie, dass $(x_n)$ konvergiert, und bestimmen Sie den Grenzwert.''',
   'solution': r'''\emph{Vermutung:} $x_2 = \frac75$, $x_3 = \frac{199}{125}\approx1{,}59$. Fixpunkte: $x = \frac{x^2+6}5\iff x^2-5x+6 = 0\iff(x-2)(x-3) = 0$. Vermutung: wachsend gegen $2$.\\
\textbf{Schranke: $0<x_n<2$ für alle $n$.} IA: $x_1 = 1$. IS: Aus $0<x_n<2$ folgt $0<x_n^2<4$, also $\frac65<x_{n+1}<\frac{4+6}5 = 2$, insbesondere $0<x_{n+1}<2$.\\
\textbf{Monotonie:} Für alle $n$ gilt
\[ x_{n+1}-x_n = \frac{x_n^2-5x_n+6}5 = \frac{(x_n-2)(x_n-3)}5>0, \]
da wegen $x_n<2$ beide Faktoren negativ sind. Also ist $(x_n)$ streng monoton wachsend.\\
\textbf{Konvergenz:} $(x_n)$ ist monoton wachsend und nach oben beschränkt, nach Kor.~3.14 existiert $x := \lim x_n\in\R$. Aus $1\le x_n<2$ (Monotonie und Schranke) folgt mit Kor.~3.9: $1\le x\le2$.\\
\textbf{Grenzwert:} Auch $x_{n+1}\to x$. Mit Satz~3.6 und~3.7 folgt aus $x_{n+1} = \frac{x_n^2+6}5$ im Grenzwert $x = \frac{x^2+6}5$, also $x\in\{2,3\}$. Wegen $x\le2$ ist $\lim\limits_{n\to\infty}x_n = 2$.'''},
 ]},
  {'id': 'cauchy', 'title': 'Bolzano-Weierstraß, Cauchyfolgen, Vollständigkeit',
 'secs': ['ana-3-2-der-satz-von-bolzano-weierstrass', 'ana-3-3-vollstaendigkeit-der-reellen-zahlen'],
 'must': r'''\begin{itemize}
\item Bolzano-Weierstraß (Satz~3.21): Jede beschränkte reelle Folge besitzt einen Häufungswert und damit eine konvergente Teilfolge. Anwenden heißt: Beschränktheit zeigen, Satz zitieren, keinen Grenzwert „ablesen“.
\item Cauchyfolge (Def.~3.22) wörtlich: $\forall\varepsilon>0\ \exists N\in\N\ \forall m,n\ge N:\ |a_n-a_m|<\varepsilon$, und ihre Verneinung.
\item Satz~3.23 (konvergent $\Rightarrow$ Cauchy) mit dem $\frac\varepsilon2$-Beweis aufschreiben können.
\item Jede Cauchyfolge ist beschränkt (Schritt~1 im Beweis von Satz~3.25, mit $\varepsilon = 1$).
\item Vollständigkeit (Def.~3.24) und Satz~3.25: In $\R$ gilt konvergent $\iff$ Cauchy. Beweisidee: beschränkt, Bolzano-Weierstraß, Häufungswert ist Grenzwert.
\item $\Q$ ist nicht vollständig: rationale Folge mit Grenzwert $\sqrt2$ (Heron-Verfahren) ist Cauchy, konvergiert aber nicht in $\Q$.
\item Zusammenhang: Dedekind-Axiom $\Rightarrow$ Supremum (Satz~2.17) $\Rightarrow$ monoton + beschränkt konvergiert (Kor.~3.14), $\limsup$ existiert $\Rightarrow$ Bolzano-Weierstraß $\Rightarrow$ Vollständigkeit.
\end{itemize}''',
 'tasks': [
  {'kind': 'Definition', 'title': 'Cauchyfolge und Vollständigkeit',
   'statement': r'''\begin{enumerate}[label=(\alph*)]
\item Definieren Sie, wann eine Folge $(a_n)$ in einem angeordneten Körper $K$ eine Cauchyfolge heißt, und formulieren Sie die Verneinung.
\item Definieren Sie, wann ein angeordneter Körper vollständig heißt.
\item Formulieren Sie den Satz von Bolzano-Weierstraß.
\item Geben Sie eine Cauchyfolge in $\Q$ an, die in $\Q$ nicht konvergiert, und begründen Sie kurz.
\end{enumerate}''',
   'solution': r'''(a) $(a_n)$ heißt Cauchyfolge, falls zu jedem $\varepsilon>0$ ein $N\in\N$ existiert mit $|a_n-a_m|<\varepsilon$ für alle $m,n\ge N$ (Def.~3.22).\\
Verneinung: Es gibt ein $\varepsilon>0$, so dass es zu jedem $N\in\N$ Indizes $m,n\ge N$ gibt mit $|a_n-a_m|\ge\varepsilon$.\\
(b) $K$ heißt vollständig, wenn jede Cauchyfolge in $K$ konvergent ist (Def.~3.24).\\
(c) Jede beschränkte Folge reeller Zahlen besitzt einen Häufungswert und daher eine in $\R$ konvergente Teilfolge (Satz~3.21).\\
(d) Zum Beispiel die abgeschnittenen Dezimalentwicklungen von $\sqrt2$: $a_n := \frac{\lfloor10^n\sqrt2\rfloor}{10^n}\in\Q$, also $1;\ 1{,}4;\ 1{,}41;\ 1{,}414;\dots$ Es gilt $0\le\sqrt2-a_n<10^{-n}$, also $a_n\to\sqrt2$ in $\R$. Nach Satz~3.23 ist $(a_n)$ eine Cauchyfolge, und zwar auch in $\Q$, denn die Abstände $|a_n-a_m|$ sind dieselben. Konvergierte $(a_n)$ in $\Q$ gegen ein $q$, dann auch in $\R$, und wegen der Eindeutigkeit des Grenzwerts (Satz~3.4) wäre $q = \sqrt2\notin\Q$. Widerspruch.\\
(Ebenso richtig: die Heron-Folge $x_1 = 1$, $x_{n+1} = \frac12(x_n+\frac2{x_n})$ aus der Vorlesung.)'''},
  {'kind': 'Kurzbeweis', 'title': 'Konvergent, Cauchy, beschränkt',
   'statement': r'''Sei $(a_n)$ eine Folge reeller Zahlen. Zeigen Sie direkt mit den Definitionen:
\begin{enumerate}[label=(\alph*)]
\item Ist $(a_n)$ konvergent, so ist $(a_n)$ eine Cauchyfolge.
\item Ist $(a_n)$ eine Cauchyfolge, so ist $(a_n)$ beschränkt.
\end{enumerate}''',
   'solution': r'''(a) Sei $a = \lim a_n$ und $\varepsilon>0$. Dann gibt es $N\in\N$ mit $|a_n-a|<\frac\varepsilon2$ für alle $n\ge N$. Für alle $m,n\ge N$ folgt mit der Dreiecksungleichung
\[ |a_n-a_m| = |(a_n-a)+(a-a_m)|\le|a_n-a|+|a_m-a|<\frac\varepsilon2+\frac\varepsilon2 = \varepsilon . \]
Also ist $(a_n)$ eine Cauchyfolge.\\
(b) Zu $\varepsilon = 1$ gibt es $n_0\in\N$ mit $|a_n-a_m|<1$ für alle $m,n\ge n_0$, insbesondere $|a_n-a_{n_0}|<1$ für alle $n\ge n_0$. Für diese $n$ gilt
\[ |a_n|\le|a_n-a_{n_0}|+|a_{n_0}|<1+|a_{n_0}| . \]
Mit $S := \max\{|a_1|,\dots,|a_{n_0-1}|,\ |a_{n_0}|+1\}$ gilt also $|a_n|\le S$ für alle $n\in\N$, d.\,h.\ $(a_n)$ ist beschränkt.'''},
  {'kind': 'Wahr/Falsch', 'title': 'Vier Aussagen über Cauchyfolgen',
   'statement': r'''Entscheiden Sie (mit Begründung bzw.\ Gegenbeispiel), ob die folgenden Aussagen wahr oder falsch sind.
\begin{enumerate}[label=(\alph*)]
\item Jede beschränkte Folge reeller Zahlen ist eine Cauchyfolge.
\item Jede Teilfolge einer Cauchyfolge ist eine Cauchyfolge.
\item Ist $(a_n)$ eine Cauchyfolge mit $a_n\in\Q$ für alle $n$, so gibt es ein $q\in\Q$ mit $a_n\to q$.
\item Besitzt eine reelle Cauchyfolge $(a_n)$ eine Teilfolge, die gegen $a$ konvergiert, so konvergiert $(a_n)$ gegen $a$.
\end{enumerate}''',
   'solution': r'''(a) Falsch. $a_n = (-1)^n$ ist beschränkt, aber für $\varepsilon = 1$ und jedes $N$ ist $|a_{N+1}-a_N| = 2\ge1$. (Richtig ist nur: Cauchy $\Rightarrow$ beschränkt, und beschränkt $\Rightarrow$ konvergente Teilfolge.)\\
(b) Wahr. Sei $(a_{n_k})_k$ eine Teilfolge, $\varepsilon>0$, und $N$ wie in Def.~3.22 für $(a_n)$. Da $(n_k)$ streng monoton wachsend ist, gilt $n_k\ge k$. Für $k,\ell\ge N$ ist also $n_k,n_\ell\ge N$ und damit $|a_{n_k}-a_{n_\ell}|<\varepsilon$.\\
(c) Falsch. $\Q$ ist nicht vollständig: Die Heron-Folge $x_1 = 1$, $x_{n+1} = \frac12(x_n+\frac2{x_n})$ besteht aus rationalen Zahlen und konvergiert in $\R$ gegen $\sqrt2$, ist also Cauchy (Satz~3.23). Ein Grenzwert $q\in\Q$ wäre auch Grenzwert in $\R$, also $q = \sqrt2\notin\Q$.\\
(d) Wahr. Sei $\varepsilon>0$. Wähle $N$ mit $|a_n-a_m|<\frac\varepsilon2$ für alle $m,n\ge N$. Wegen $a_{n_k}\to a$ und $n_k\ge k$ gibt es ein $k$ mit $n_k\ge N$ und $|a_{n_k}-a|<\frac\varepsilon2$. Für alle $n\ge N$ folgt
\[ |a_n-a|\le|a_n-a_{n_k}|+|a_{n_k}-a|<\frac\varepsilon2+\frac\varepsilon2 = \varepsilon . \]
(Das ist Schritt~3 im Beweis von Satz~3.25.)'''},
  {'kind': 'Beweis', 'title': 'Cauchy oder nicht?',
   'statement': r'''\begin{enumerate}[label=(\alph*)]
\item Sei $s_n := \sum_{k=1}^n\frac1{k^2}$. Zeigen Sie direkt mit Def.~3.22, dass $(s_n)$ eine Cauchyfolge ist, und folgern Sie, dass $(s_n)$ konvergiert.\\
\emph{Hinweis:} $\frac1{k^2}\le\frac1{k(k-1)}$ für $k\ge2$.
\item Sei $b_n := \sum_{k=1}^n\frac1{\sqrt k}$. Zeigen Sie, dass $(b_n)$ keine Cauchyfolge ist.
\end{enumerate}''',
   'solution': r'''(a) Für $k\ge2$ gilt $\frac1{k^2}\le\frac1{k(k-1)} = \frac1{k-1}-\frac1k$. Für $m>n\ge1$ folgt (Teleskopsumme)
\[ |s_m-s_n| = \sum_{k=n+1}^m\frac1{k^2}\le\sum_{k=n+1}^m\Bigl(\frac1{k-1}-\frac1k\Bigr) = \frac1n-\frac1m<\frac1n . \]
Sei $\varepsilon>0$. Wähle (Archimedes) $N\in\N$ mit $N>\frac1\varepsilon$. Für $m,n\ge N$ mit $m>n$ gilt $|s_m-s_n|<\frac1n\le\frac1N<\varepsilon$; für $m<n$ vertauscht man die Rollen, für $m = n$ ist der Abstand $0$. Also ist $(s_n)$ eine Cauchyfolge und nach Satz~3.25 in $\R$ konvergent. (Den Grenzwert muss man dafür nicht kennen.)\\
(b) Für jedes $n\in\N$ gilt, da jeder der $n$ Summanden mindestens $\frac1{\sqrt{2n}}$ ist,
\[ b_{2n}-b_n = \sum_{k=n+1}^{2n}\frac1{\sqrt k}\ \ge\ n\cdot\frac1{\sqrt{2n}} = \sqrt{\frac n2}\ \ge\ \frac1{\sqrt2}>\frac12 . \]
Wähle $\varepsilon = \frac12$. Zu jedem $N\in\N$ sind $n = N$ und $m = 2N$ Indizes $\ge N$ mit $|b_m-b_n|>\frac12$. Das ist die Verneinung von Def.~3.22, also ist $(b_n)$ keine Cauchyfolge (und nach Satz~3.23 auch nicht konvergent).'''},
 ]},
  {'id': 'komplex', 'title': 'Komplexe Zahlen und komplexe Folgen',
 'secs': ['ana-4-die-komplexen-zahlen'],
 'must': r'''\begin{itemize}
\item Rechnen in $\C$: $i^2 = -1$, Potenzen von $i$ (Periode $4$), Division durch Erweitern mit dem Konjugierten des Nenners.
\item $\Real z$, $\Imag z$ (beide reell!), $\overline z$, $|z| = \sqrt{(\Real z)^2+(\Imag z)^2}$ und die Regeln aus Satz~4.2: $z\overline z = |z|^2$, $|zw| = |z||w|$, $|z+w|\le|z|+|w|$, $\max\{|\Real z|,|\Imag z|\}\le|z|\le|\Real z|+|\Imag z|$; daraus $|z^n| = |z|^n$.
\item Satz~4.1: $\C$ lässt sich nicht anordnen. Beweisidee: sonst $-1 = i^2>0$, Widerspruch zu $1>0$.
\item Konvergenz komplexer Folgen (Def.~4.3) wörtlich: $\forall\varepsilon>0\ \exists n_0\ \forall n\ge n_0:\ |z_n-z|<\varepsilon$.
\item Satz~4.4: $(z_n)$ konvergent (bzw.\ Cauchy) $\iff$ $(\Real z_n)$ und $(\Imag z_n)$ konvergent (bzw.\ Cauchy). Korollar~4.5: $\C$ ist vollständig. Satz~4.6: Bolzano-Weierstraß in $\C$.
\item Geometrische Folge: $z^n\to0$ für $|z|<1$; divergent für $|z|>1$ und für $|z| = 1$, $z\neq1$; konstant für $z = 1$.
\end{itemize}''',
 'tasks': [
  {'kind': 'Rechnen', 'title': 'Rechnen in $\\C$',
   'statement': r'''Sei $z = \dfrac{3+i}{1-2i}$.
\begin{enumerate}[label=(\alph*)]
\item Bestimmen Sie $\Real z$, $\Imag z$, $\overline z$ und $|z|$.
\item Schreiben Sie $\frac1z$ in der Form $a+ib$ mit $a,b\in\R$.
\item Berechnen Sie $i^{2027}$.
\end{enumerate}''',
   'solution': r'''(a) Mit dem Konjugierten des Nenners erweitern:
\[ z = \frac{(3+i)(1+2i)}{(1-2i)(1+2i)} = \frac{3+6i+i+2i^2}{1+4} = \frac{1+7i}5 . \]
Also $\Real z = \frac15$, $\Imag z = \frac75$, $\overline z = \frac15-\frac75i$, $|z| = \frac15\sqrt{1+49} = \frac{\sqrt{50}}5 = \sqrt2$.\\
\emph{Kontrolle:} $|z| = \frac{|3+i|}{|1-2i|} = \frac{\sqrt{10}}{\sqrt5} = \sqrt2$. \checkmark\\
(b) $\frac1z = \frac{\overline z}{|z|^2} = \frac12\Bigl(\frac15-\frac75i\Bigr) = \frac1{10}-\frac7{10}i$. (Oder direkt: $\frac1z = \frac{1-2i}{3+i} = \frac{(1-2i)(3-i)}{10} = \frac{1-7i}{10}$.)\\
(c) $2027 = 4\cdot506+3$, also $i^{2027} = (i^4)^{506}\cdot i^3 = 1\cdot(-i) = -i$.'''},
  {'kind': 'Rechnen', 'title': 'Grenzwerte komplexer Folgen',
   'statement': r'''Untersuchen Sie die folgenden Folgen auf Konvergenz und bestimmen Sie gegebenenfalls den Grenzwert (mit Begründung):
\begin{enumerate}[label=(\alph*)]
\item $z_n = \dfrac{in^2-3n}{2n^2+i}$,
\item $z_n = \Bigl(\dfrac{1+2i}3\Bigr)^n$,
\item $z_n = \Bigl(\dfrac{1+3i}{3-i}\Bigr)^n$.
\end{enumerate}''',
   'solution': r'''(a) Durch $n^2$ teilen: $z_n = \dfrac{i-\frac3n}{2+\frac i{n^2}}$. Es gilt $\frac3n\to0$ und $\bigl|\frac i{n^2}\bigr| = \frac1{n^2}\to0$. Nach den Grenzwertsätzen (die in $\C$ genauso gelten, z.\,B.\ über Satz~4.4) folgt $z_n\to\frac{i-0}{2+0} = \frac i2$.\\
(b) $q = \frac{1+2i}3$ hat $|q| = \frac{\sqrt{1+4}}3 = \frac{\sqrt5}3<1$ (da $5<9$). Also $|z_n-0| = |q^n| = |q|^n\to0$, d.\,h.\ $z_n\to0$.\\
(c) Erst die Basis vereinfachen: $q = \dfrac{(1+3i)(3+i)}{(3-i)(3+i)} = \dfrac{3+i+9i+3i^2}{10} = \dfrac{10i}{10} = i$. Also $z_n = i^n$, und das ist der Fall $|q| = 1$, $q\neq1$: divergent.\\
\emph{Begründung direkt:} $\Real z_n = \Real(i^n)$ durchläuft $0,-1,0,1,\dots$; die Teilfolgen $\Real z_{4k} = 1$ und $\Real z_{4k+2} = -1$ haben verschiedene Grenzwerte, also divergiert $(\Real z_n)$ und nach Satz~4.4 auch $(z_n)$.'''},
  {'kind': 'Kurzbeweis', 'title': '$\\C$ ist nicht angeordnet',
   'statement': r'''\begin{enumerate}[label=(\alph*)]
\item Zeigen Sie, dass es keine Relation $\le$ auf $\C$ gibt, mit der $(\C,+,\cdot,\le)$ ein angeordneter Körper ist. Sie dürfen Rechenregeln in angeordneten Körpern (Satz~2.5) benutzen.
\item Erklären Sie kurz, warum man „monoton wachsend“ nicht für komplexe Folgen definieren kann, „beschränkt“ aber schon.
\end{enumerate}''',
   'solution': r'''(a) Angenommen, $\le$ wäre eine Anordnung auf $\C$. In jedem angeordneten Körper gilt $a^2>0$ für $a\neq0$ und $1>0$ (Satz~2.5\,(6),(7)). Wegen $i\neq0$ folgt $-1 = i^2>0$. Addiert man $1$ (Satz~2.5\,(2)), erhält man $0>1$, im Widerspruch zu $1>0$. Also lässt sich $\C$ nicht anordnen (Satz~4.1).\\
(b) „Monoton wachsend“ heißt $z_n\le z_{n+1}$ und braucht eine Anordnung auf $\C$, die es nach (a) nicht gibt. „Beschränkt“ dagegen heißt: Es gibt ein $C\ge0$ mit $|z_n|\le C$ für alle $n$. Hier wird nur der Betrag $|z_n|$ verglichen, und der ist eine reelle Zahl.'''},
  {'kind': 'Beweis', 'title': 'Konjugierte und Beträge konvergenter Folgen',
   'statement': r'''Sei $(z_n)$ eine komplexe Folge mit $z_n\to z\in\C$.
\begin{enumerate}[label=(\alph*)]
\item Zeigen Sie mit Def.~4.3, dass $\overline{z_n}\to\overline z$.
\item Zeigen Sie, dass $|z_n|\to|z|$.
\item Gilt die Umkehrung von (b), d.\,h.\ folgt aus der Konvergenz von $(|z_n|)$ die Konvergenz von $(z_n)$? Beweisen Sie Ihre Antwort.
\end{enumerate}''',
   'solution': r'''(a) Für $w = a+ib$ ist $|\overline w| = \sqrt{a^2+(-b)^2} = |w|$, und $\overline{z_n}-\overline z = \overline{z_n-z}$ (Satz~4.2\,(2)). Sei $\varepsilon>0$ und $n_0$ mit $|z_n-z|<\varepsilon$ für $n\ge n_0$. Dann gilt für $n\ge n_0$
\[ |\overline{z_n}-\overline z| = |\overline{z_n-z}| = |z_n-z|<\varepsilon . \]
(b) Mit der Dreiecksungleichung (Satz~4.2\,(7)): $|z_n| = |(z_n-z)+z|\le|z_n-z|+|z|$ und $|z|\le|z-z_n|+|z_n|$. Zusammen $\bigl||z_n|-|z|\bigr|\le|z_n-z|$. Ist also $|z_n-z|<\varepsilon$ für $n\ge n_0$, so auch $\bigl||z_n|-|z|\bigr|<\varepsilon$ für $n\ge n_0$.\\
(c) Nein. Gegenbeispiel $z_n = i^n$: Es ist $|z_n| = 1$ für alle $n$, also konvergiert $(|z_n|)$ gegen $1$. Angenommen, $z_n\to w$. Dann auch $z_{n+1}\to w$, andererseits $z_{n+1} = i\cdot z_n\to iw$. Wegen der Eindeutigkeit des Grenzwerts ist $w = iw$, also $(1-i)w = 0$ und $w = 0$. Nach (b) wäre dann $1 = |z_n|\to|w| = 0$, Widerspruch. Also divergiert $(i^n)$.'''},
 ]},
  {'id': 'reihen', 'title': 'Reihen: Grundbegriffe und Cauchykriterium', 'secs': ['ana-5-1-reihen', 'ana-5-2-konvergenzkriterien'],
 'must': r'''\begin{itemize}
\item Definition Reihe (Abschnitt~5.1): Partialsummen $S_n = \sum_{j=0}^na_j$, die Reihe ist die Folge $(S_n)$, konvergent heißt $(S_n)$ konvergiert. Wörtlich aufschreiben können.
\item Geometrische Reihe: $\sum_{j=0}^\infty q^j = \frac1{1-q}$ für $|q|<1$, divergent für $|q|\ge1$. Mit Indexverschiebung: $\sum_{n=N}^\infty q^n = \frac{q^N}{1-q}$.
\item Teleskopreihe $\sum_{n=1}^\infty\frac1{n(n+1)} = 1$ über Partialbruchzerlegung und geschlossene Partialsumme.
\item Satz~5.1: konvergent $\Rightarrow$ $a_n\to0$ (mit Beweis). Benutzung nur als Divergenztest; die Umkehrung ist falsch.
\item Harmonische Reihe $\sum\frac1k$ divergiert (Blockargument $S_{2^m}\ge1+\frac m2$), $\sum\frac1{k^2}$ konvergiert (Partialsummen monoton und $<2$).
\item Satz~5.2: Summen und Vielfache konvergenter Reihen; Aufteilen nur, wenn beide Teile konvergieren.
\item Satz~5.3 (Cauchykriterium) wörtlich und im $\varepsilon$-$n_0$-Beweis anwenden.
\end{itemize}''',
 'tasks': [
  {'kind': 'Definition', 'title': 'Reihe und Cauchykriterium',
   'statement': r'''\begin{enumerate}[label=\alph*)]
\item Sei $(a_n)_{n\ge0}$ eine Folge in $\C$. Definieren Sie, was die Partialsummen und die Reihe $\sum_{n=0}^\infty a_n$ sind und wann die Reihe konvergiert.
\item Formulieren Sie das Cauchykriterium für Reihen (Satz~5.3).
\item Formulieren Sie Satz~5.1 und geben Sie an, ob die Umkehrung gilt (mit Begründung).
\end{enumerate}''',
   'solution': r'''a) $S_n := \sum_{j=0}^na_j$ heißen Partialsummen. Die Folge $(S_n)_n$ heißt (unendliche) Reihe und wird mit $\sum_{j=0}^\infty a_j$ bezeichnet. Konvergiert $(S_n)$ gegen $S\in\C$, so heißt die Reihe konvergent, und man schreibt $\sum_{j=0}^\infty a_j = S$. Sonst heißt sie divergent.\\
b) $\sum a_n$ konvergiert genau dann, wenn es zu jedem $\varepsilon>0$ ein $n_0\in\N$ gibt mit $\bigl|\sum_{k=n}^ma_k\bigr|<\varepsilon$ für alle $m\ge n\ge n_0$.\\
c) Satz~5.1: Konvergiert $\sum a_n$, so ist $(a_n)$ eine Nullfolge. Die Umkehrung ist falsch: $\frac1n\to0$, aber die harmonische Reihe $\sum\frac1n$ divergiert.'''},
  {'kind': 'Rechnen', 'title': 'Werte von Reihen bestimmen',
   'statement': r'''Bestimmen Sie jeweils den Wert der Reihe. Geben Sie bei b) die Partialsummen $S_N$ in geschlossener Form an.
\begin{enumerate}[label=\alph*)]
\item $\displaystyle\sum_{n=3}^\infty\Bigl(-\frac12\Bigr)^n$,
\item $\displaystyle\sum_{n=1}^\infty\frac1{(2n-1)(2n+1)}$,
\item $\displaystyle\sum_{n=0}^\infty\frac{2^{n+1}-1}{5^n}$.
\end{enumerate}''',
   'solution': r'''a) Geometrische Reihe mit $q = -\frac12$, $|q|<1$. Erstes Glied $q^3 = -\frac18$:
\[ \sum_{n=3}^\infty\Bigl(-\frac12\Bigr)^n = \frac{-1/8}{1-(-1/2)} = \frac{-1/8}{3/2} = -\frac1{12}. \]
b) Partialbruchzerlegung: $\frac1{(2n-1)(2n+1)} = \frac12\Bigl(\frac1{2n-1}-\frac1{2n+1}\Bigr)$ (Probe: $\frac12\cdot\frac{(2n+1)-(2n-1)}{(2n-1)(2n+1)}$ \checkmark). Teleskopsumme:
\[ S_N = \frac12\Bigl[\Bigl(1-\frac13\Bigr)+\Bigl(\frac13-\frac15\Bigr)+\dots+\Bigl(\frac1{2N-1}-\frac1{2N+1}\Bigr)\Bigr] = \frac12\Bigl(1-\frac1{2N+1}\Bigr) = \frac N{2N+1}\to\frac12 . \]
Also ist der Wert $\frac12$.\\
c) $\frac{2^{n+1}-1}{5^n} = 2\bigl(\frac25\bigr)^n-\bigl(\frac15\bigr)^n$. Beide geometrischen Reihen konvergieren ($\frac25,\frac15<1$), also darf man nach Satz~5.2 aufteilen:
\[ \sum_{n=0}^\infty\frac{2^{n+1}-1}{5^n} = 2\cdot\frac1{1-\frac25}-\frac1{1-\frac15} = \frac{10}3-\frac54 = \frac{25}{12}. \]'''},
  {'kind': 'Wahr/Falsch', 'title': 'Vier Aussagen über Reihen',
   'statement': r'''Entscheiden Sie (mit Begründung bzw.\ Gegenbeispiel), ob die Aussage wahr oder falsch ist.
\begin{enumerate}[label=\alph*)]
\item Ist $(a_n)$ eine Nullfolge, so konvergiert $\sum a_n$.
\item Die Reihe $\sum_{n=1}^\infty\frac n{2n+1}$ divergiert.
\item Sind $\sum a_n$ und $\sum b_n$ divergent, so ist auch $\sum(a_n+b_n)$ divergent.
\item Konvergiert $\sum_{n=0}^\infty a_n$, so konvergiert auch $\sum_{n=5}^\infty a_n$.
\end{enumerate}''',
   'solution': r'''a) Falsch. $a_n = \frac1n$ ist eine Nullfolge, aber die harmonische Reihe divergiert (Blockargument: $S_{2^m}\ge1+\frac m2\to\infty$).\\
b) Wahr. $\frac n{2n+1} = \frac1{2+\frac1n}\to\frac12\neq0$. Nach Satz~5.1 divergiert die Reihe.\\
c) Falsch. $a_n = 1$, $b_n = -1$: beide Reihen divergieren (Glieder keine Nullfolge), aber $\sum(a_n+b_n) = \sum0 = 0$ konvergiert.\\
d) Wahr. Mit $S_n = \sum_{k=0}^na_k$ und $T_n = \sum_{k=5}^na_k$ gilt für $n\ge5$: $T_n = S_n-(a_0+\dots+a_4)$. Die Klammer ist eine feste Zahl, also konvergiert $(T_n)$ gegen $\sum_{k=0}^\infty a_k-(a_0+\dots+a_4)$.'''},
  {'kind': 'Beweis', 'title': 'Cauchykriterium anwenden',
   'statement': r'''Zeigen Sie mit dem Cauchykriterium (Satz~5.3), dass die Reihe $\displaystyle\sum_{k=1}^\infty\frac1{k\,2^k}$ konvergiert. Sie dürfen $2^{n-1}\ge n$ für alle $n\in\N$ verwenden.''',
   'solution': r'''\emph{Abschätzung:} Für $m\ge n\ge1$ gilt wegen $k\ge1$ und der geometrischen Summenformel
\[ \Bigl|\sum_{k=n}^m\frac1{k\,2^k}\Bigr| = \sum_{k=n}^m\frac1{k\,2^k}\le\sum_{k=n}^m\frac1{2^k} = \frac1{2^n}\cdot\frac{1-(1/2)^{m-n+1}}{1-\frac12}<\frac2{2^n} = \frac1{2^{n-1}}\le\frac1n . \]
\emph{Beweis:} Sei $\varepsilon>0$ beliebig. Nach dem Archimedischen Axiom gibt es $n_0\in\N$ mit $n_0>\frac1\varepsilon$. Für alle $m\ge n\ge n_0$ folgt mit der Abschätzung
\[ \Bigl|\sum_{k=n}^m\frac1{k\,2^k}\Bigr|<\frac1n\le\frac1{n_0}<\varepsilon . \]
Nach dem Cauchykriterium (Satz~5.3) konvergiert $\sum_{k=1}^\infty\frac1{k\,2^k}$.\\
(Zu $2^{n-1}\ge n$: Bernoulli, $2^{n-1} = (1+1)^{n-1}\ge1+(n-1) = n$.)'''},
 ]},
  {'id': 'vergleich', 'title': 'Vergleichskriterien, absolute Konvergenz, Leibniz', 'secs': ['ana-5-2-konvergenzkriterien'],
 'must': r'''\begin{itemize}
\item Bei $a_n\ge0$ sind die Partialsummen monoton wachsend: $\sum a_n$ konvergent $\iff$ $(S_n)$ beschränkt (Satz~3.13, Kor.~3.14).
\item Majorantenkriterium (Satz~5.4): $|a_n|\le b_n$ für $n\ge N$ und $\sum b_n$ konvergent $\Rightarrow$ $\sum a_n$ absolut konvergent. Beweis mit Satz~5.3.
\item Minorantenkriterium: $0\le b_n\le a_n$ und $\sum b_n$ divergent $\Rightarrow$ $\sum a_n$ divergent.
\item Vergleichsreihen: $\sum q^n$ ($|q|<1$), $\sum\frac1{n^2}$ konvergent; $\sum\frac1n$, $\sum\frac1{\sqrt n}$ divergent. Abschätzen: für Konvergenz Zähler größer, Nenner kleiner.
\item Absolute Konvergenz (Def.~5.5: $\sum|a_n|$ konvergent) $\Rightarrow$ Konvergenz (Satz~5.6), $|\sum a_n|\le\sum|a_n|$. Beweis mit Cauchykriterium und Dreiecksungleichung.
\item Leibnizkriterium (Satz~5.7): $(a_n)$ monoton fallende Nullfolge $\Rightarrow$ $\sum(-1)^na_n$ konvergent mit $|S-S_n|\le a_{n+1}$. Alle drei Voraussetzungen prüfen; ohne Monotonie falsch.
\item Bedingt konvergent: $\sum\frac{(-1)^n}n$, $\sum\frac{(-1)^n}{\sqrt{n+1}}$ (Vorlesung 22.12.).
\end{itemize}''',
 'tasks': [
  {'kind': 'Kurzbeweis', 'title': 'Absolut konvergent heißt konvergent',
   'statement': r'''\begin{enumerate}[label=\alph*)]
\item Definieren Sie, wann eine Reihe $\sum a_n$ mit $a_n\in\C$ absolut konvergent und wann sie bedingt konvergent heißt.
\item Zeigen Sie mit dem Cauchykriterium (Satz~5.3): Ist $\sum a_n$ absolut konvergent, so ist $\sum a_n$ konvergent und $\bigl|\sum_{n=0}^\infty a_n\bigr|\le\sum_{n=0}^\infty|a_n|$.
\end{enumerate}''',
   'solution': r'''a) $\sum a_n$ heißt absolut konvergent, wenn $\sum|a_n|$ konvergiert. Bedingt konvergent heißt: $\sum a_n$ konvergiert, aber $\sum|a_n|$ divergiert.\\
b) Sei $\varepsilon>0$. Da $\sum|a_n|$ konvergiert, gibt es nach Satz~5.3 ein $n_0\in\N$ mit $\sum_{k=n}^m|a_k| = \bigl|\sum_{k=n}^m|a_k|\bigr|<\varepsilon$ für alle $m\ge n\ge n_0$. Mit der Dreiecksungleichung folgt für diese $m,n$:
\[ \Bigl|\sum_{k=n}^ma_k\Bigr|\le\sum_{k=n}^m|a_k|<\varepsilon . \]
Nach Satz~5.3 (Richtung „$\Leftarrow$“) konvergiert $\sum a_n$.\\
Für jedes $n$ gilt $\bigl|\sum_{k=0}^na_k\bigr|\le\sum_{k=0}^n|a_k|$ (Dreiecksungleichung). Beide Seiten konvergieren für $n\to\infty$ (links wegen der Stetigkeit des Betrags: aus $S_n\to S$ folgt $|S_n|\to|S|$), und Grenzwerte erhalten $\le$. Also $\bigl|\sum_{n=0}^\infty a_n\bigr|\le\sum_{n=0}^\infty|a_n|$.'''},
  {'kind': 'Rechnen', 'title': 'Majorante oder Minorante finden',
   'statement': r'''Entscheiden Sie (mit Begründung), ob die Reihe konvergiert. Geben Sie jeweils die verwendete Vergleichsreihe und die Abschätzung an.
\begin{enumerate}[label=\alph*)]
\item $\displaystyle\sum_{n=1}^\infty\frac1{n^2+3n}$,
\item $\displaystyle\sum_{n=1}^\infty\frac{2n+1}{n^3+n}$,
\item $\displaystyle\sum_{n=1}^\infty\frac1{\sqrt{n^2+1}}$,
\item $\displaystyle\sum_{n=1}^\infty\frac{\sin n}{n^2}$.
\end{enumerate}''',
   'solution': r'''a) Konvergent. $n^2+3n\ge n^2$, also $0<\frac1{n^2+3n}\le\frac1{n^2}$. $\sum\frac1{n^2}$ konvergiert, Majorantenkriterium.\\
b) Konvergent. Für $n\ge1$ ist $2n+1\le3n$ und $n^3+n\ge n^3$, also $0<\frac{2n+1}{n^3+n}\le\frac{3n}{n^3} = \frac3{n^2}$. $\sum\frac3{n^2}$ konvergiert (Satz~5.2), Majorantenkriterium.\\
c) Divergent. Für $n\ge1$ ist $n^2+1\le2n^2$, also $\sqrt{n^2+1}\le\sqrt2\,n$ und $\frac1{\sqrt{n^2+1}}\ge\frac1{\sqrt2}\cdot\frac1n\ge0$. Da $\sum\frac1n$ divergiert, divergiert auch $\frac1{\sqrt2}\sum\frac1n$ (sonst wäre $\sum\frac1n = \sqrt2\cdot\frac1{\sqrt2}\sum\frac1n$ nach Satz~5.2 konvergent). Minorantenkriterium.\\
d) Absolut konvergent, also konvergent. $\bigl|\frac{\sin n}{n^2}\bigr|\le\frac1{n^2}$ wegen $|\sin n|\le1$. Majorantenkriterium mit $\sum\frac1{n^2}$. (Die Glieder haben wechselnde Vorzeichen, deshalb schätzt man den Betrag ab; das Minorantenkriterium wäre hier nicht anwendbar.)'''},
  {'kind': 'Wahr/Falsch', 'title': 'Absolut, bedingt oder divergent?',
   'statement': r'''Entscheiden Sie (mit Begründung bzw.\ Gegenbeispiel), ob die Aussage wahr oder falsch ist.
\begin{enumerate}[label=\alph*)]
\item $\sum_{n=1}^\infty\frac{(-1)^n}{n^2}$ ist absolut konvergent.
\item Jede konvergente Reihe ist absolut konvergent.
\item $\sum_{n=1}^\infty(-1)^n\frac n{n+1}$ konvergiert nach dem Leibnizkriterium.
\item Ist $b_n>0$ für alle $n$ und $b_n\to0$, so konvergiert $\sum_{n=1}^\infty(-1)^{n+1}b_n$.
\end{enumerate}''',
   'solution': r'''a) Wahr. $\bigl|\frac{(-1)^n}{n^2}\bigr| = \frac1{n^2}$, und $\sum\frac1{n^2}$ konvergiert.\\
b) Falsch. $\sum_{n=1}^\infty\frac{(-1)^{n+1}}n$ konvergiert nach Leibniz ($\frac1n$ ist eine monoton fallende Nullfolge), aber $\sum\frac1n$ divergiert.\\
c) Falsch. $\frac n{n+1}\to1$, also ist $\bigl((-1)^n\frac n{n+1}\bigr)$ keine Nullfolge. Leibniz ist nicht anwendbar, und nach Satz~5.1 divergiert die Reihe sogar.\\
d) Falsch, die Monotonie fehlt. Gegenbeispiel: $b_{2k-1} = \frac1k$, $b_{2k} = \frac1{k^2}$. Dann $b_n>0$, $b_n\to0$, aber
\[ S_{2K} = \sum_{k=1}^K\Bigl(\frac1k-\frac1{k^2}\Bigr)\ge\sum_{k=1}^K\frac1k-2\to\infty \]
(wegen $\sum_{k=1}^K\frac1{k^2}<2$). Die Partialsummen sind unbeschränkt, die Reihe divergiert.'''},
  {'kind': 'Beweis', 'title': 'Leibnizkriterium mit Fehlerabschätzung',
   'statement': r'''Betrachten Sie $\displaystyle\sum_{n=0}^\infty\frac{(-1)^n}{2n+1}$.
\begin{enumerate}[label=\alph*)]
\item Zeigen Sie, dass die Reihe konvergiert. Prüfen Sie alle Voraussetzungen des verwendeten Kriteriums.
\item Zeigen Sie, dass die Reihe nicht absolut konvergiert.
\item Sei $S$ der Wert der Reihe und $S_N = \sum_{n=0}^N\frac{(-1)^n}{2n+1}$. Bestimmen Sie mit der Fehlerabschätzung das kleinste $N$, für das sie $|S-S_N|\le\frac1{100}$ garantiert.
\end{enumerate}''',
   'solution': r'''a) Leibnizkriterium mit $a_n = \frac1{2n+1}$: (1) $a_n>0$, die Reihe ist also $\sum(-1)^na_n$ alternierend. (2) Monoton fallend: $2(n+1)+1 = 2n+3>2n+1$, also $a_{n+1} = \frac1{2n+3}<\frac1{2n+1} = a_n$. (3) Nullfolge: $2n+1\to\infty$, also $a_n\to0$. Nach dem Leibnizkriterium konvergiert die Reihe.\\
b) $\sum\bigl|\frac{(-1)^n}{2n+1}\bigr| = \sum\frac1{2n+1}$. Für $n\ge1$ ist $2n+1\le3n$, also $\frac1{2n+1}\ge\frac13\cdot\frac1n\ge0$. Da $\sum\frac1n$ divergiert, divergiert $\sum_{n\ge1}\frac1{2n+1}$ nach dem Minorantenkriterium (das Glied $n = 0$ ändert daran nichts). Die Reihe ist also bedingt konvergent.\\
c) Nach Leibniz gilt $|S-S_N|\le a_{N+1} = \frac1{2N+3}$. Es ist $\frac1{2N+3}\le\frac1{100}\iff2N+3\ge100\iff N\ge48{,}5$. Das kleinste solche $N$ ist $N = 49$ (also $50$ Summanden). Für $N = 48$ liefert die Abschätzung nur $\frac1{99}>\frac1{100}$.'''},
 ]},
  {'id': 'qw', 'title': 'Quotienten- und Wurzelkriterium, Strategie für Konvergenzaufgaben', 'secs': ['ana-5-2-konvergenzkriterien'],
 'must': r'''\begin{itemize}
\item Quotientenkriterium (Satz~5.8) genau formulieren: $a_n\neq0$ für fast alle $n$, es gibt ein \emph{festes} $q<1$ mit $\bigl|\frac{a_{n+1}}{a_n}\bigr|\le q$ für fast alle $n$ $\Rightarrow$ $\sum a_n$ absolut konvergent; $\bigl|\frac{a_{n+1}}{a_n}\bigr|\ge1$ für fast alle $n$ $\Rightarrow$ divergent. (Nummer im Skript fehlt, Vorlesung vom 15.12.\ liegt nicht vor.)
\item Grenzwertform: $L = \lim\bigl|\frac{a_{n+1}}{a_n}\bigr|<1$ absolut konvergent, $L>1$ divergent, $L = 1$ keine Aussage.
\item Wurzelkriterium (Satz~5.9) mit $\limsup$: $\limsup\sqrt[n]{|a_n|}<1$ absolut konvergent, $>1$ divergent, $=1$ keine Aussage ($\limsup$ als größter Häufungswert, Satz~3.19).
\item Beweisidee: Vergleich mit der geometrischen Reihe $\sum q^n$ (Majorantenkriterium), Divergenzteil über Satz~5.1 (keine Nullfolge).
\item Warum $1$ nichts entscheidet: $\sum\frac1n$ divergent, $\sum\frac1{n^2}$ konvergent, beide mit Grenzwert $1$. „Quotient $<1$ für alle $n$“ reicht nicht.
\item Nützliche Grenzwerte: $\sqrt[n]n\to1$, $\sqrt[n]c\to1$, $(1+\frac1n)^n\to e$, $(\frac n{n+1})^n\to\frac1e$.
\item Strategie: keine Nullfolge $\to$ divergent; Polynombrüche $\to$ Vergleich; alternierend $\to$ Leibniz; Fakultäten/Exponentiale $\to$ Quotient; Ausdruck hoch $n$ $\to$ Wurzel.
\end{itemize}''',
 'tasks': [
  {'kind': 'Definition', 'title': 'Die beiden Kriterien',
   'statement': r'''Formulieren Sie das Quotientenkriterium (mit fester Schranke) und das Wurzelkriterium (in der $\limsup$-Form) für eine Reihe $\sum_{n=0}^\infty a_n$ mit $a_n\in\C$. Geben Sie jeweils an, was im Fall „Grenzwert bzw.\ $\limsup$ gleich $1$“ gilt.''',
   'solution': r'''\textbf{Quotientenkriterium:} Sei $a_n\neq0$ für fast alle $n$. Gibt es ein $q$ mit $0<q<1$ und ein $n_0\in\N$ mit $\bigl|\frac{a_{n+1}}{a_n}\bigr|\le q$ für alle $n\ge n_0$, so ist $\sum a_n$ absolut konvergent. Gilt $\bigl|\frac{a_{n+1}}{a_n}\bigr|\ge1$ für alle $n\ge n_0$, so ist $\sum a_n$ divergent.\\
\textbf{Wurzelkriterium:} Sei $\rho = \limsup_{n\to\infty}\sqrt[n]{|a_n|}\in[0,\infty]$. Ist $\rho<1$, so ist $\sum a_n$ absolut konvergent; ist $\rho>1$, so ist $\sum a_n$ divergent.\\
\textbf{Fall $1$:} Ist $\lim\bigl|\frac{a_{n+1}}{a_n}\bigr| = 1$ bzw.\ $\rho = 1$, so ist keine Aussage möglich: Für $a_n = \frac1n$ und $a_n = \frac1{n^2}$ sind beide Grenzwerte $1$ (wegen $\sqrt[n]n\to1$), aber $\sum\frac1n$ divergiert und $\sum\frac1{n^2}$ konvergiert.'''},
  {'kind': 'Rechnen', 'title': 'Konvergent oder divergent?',
   'statement': r'''Entscheiden Sie (mit Begründung), ob die folgenden Reihen konvergieren:
\begin{enumerate}[label=\alph*)]
\item $\displaystyle\sum_{n=0}^\infty\frac{(2n)!}{(n!)^2\,5^n}$,
\item $\displaystyle\sum_{n=1}^\infty2^n\Bigl(\frac n{n+1}\Bigr)^{n^2}$,
\item $\displaystyle\sum_{n=1}^\infty\frac{n!}{7^n}$.
\end{enumerate}''',
   'solution': r'''a) Fakultäten, also Quotientenkriterium. Mit $(2n+2)! = (2n+2)(2n+1)(2n)!$ und $((n+1)!)^2 = (n+1)^2(n!)^2$:
\[ \Bigl|\frac{a_{n+1}}{a_n}\Bigr| = \frac{(2n+2)(2n+1)}{(n+1)^2\cdot5} = \frac{2(2n+1)}{5(n+1)} = \frac{4+\frac2n}{5+\frac5n}\xrightarrow[n\to\infty]{}\frac45<1. \]
Also ist die Reihe absolut konvergent.\\
b) Der Ausdruck enthält $n$-te Potenzen, also Wurzelkriterium:
\[ \sqrt[n]{|a_n|} = 2\Bigl(\frac n{n+1}\Bigr)^{n^2/n} = 2\Bigl(\frac n{n+1}\Bigr)^n = \frac2{(1+\frac1n)^n}\xrightarrow[n\to\infty]{}\frac2e<1, \]
da $(1+\frac1n)^n\to e>2$. Also ist die Reihe absolut konvergent.\\
c) Quotientenkriterium: $\bigl|\frac{a_{n+1}}{a_n}\bigr| = \frac{(n+1)!}{7^{n+1}}\cdot\frac{7^n}{n!} = \frac{n+1}7\to\infty>1$. Die Reihe divergiert. (Genauer: Für $n\ge6$ ist der Quotient $\ge1$, also ist $(a_n)$ ab dort monoton wachsend und positiv, keine Nullfolge, Satz~5.1.)'''},
  {'kind': 'Wahr/Falsch', 'title': 'Vier Aussagen',
   'statement': r'''Entscheiden Sie, ob die Aussage wahr oder falsch ist. Begründen Sie oder geben Sie ein Gegenbeispiel an. Dabei sei $a_n>0$ für alle $n\in\N$.
\begin{enumerate}[label=\alph*)]
\item Gilt $\frac{a_{n+1}}{a_n}<1$ für alle $n$, so konvergiert $\sum a_n$.
\item Gilt $\lim_{n\to\infty}\sqrt[n]{a_n} = 1$, so divergiert $\sum a_n$.
\item Gilt $\lim_{n\to\infty}\frac{a_{n+1}}{a_n} = \frac12$, so konvergiert $\sum a_n$.
\item Konvergiert $\sum a_n$, so gilt $\limsup_{n\to\infty}\sqrt[n]{a_n}<1$.
\end{enumerate}''',
   'solution': r'''a) Falsch. $a_n = \frac1n$: $\frac{a_{n+1}}{a_n} = \frac n{n+1}<1$ für alle $n$, aber $\sum\frac1n$ divergiert. Es fehlt eine feste Schranke $q<1$.\\
b) Falsch. $a_n = \frac1{n^2}$: $\sqrt[n]{a_n} = (\sqrt[n]n)^{-2}\to1$, aber $\sum\frac1{n^2}$ konvergiert.\\
c) Wahr. Quotientenkriterium in Grenzwertform: Mit $q = \frac34$ gilt $\frac{a_{n+1}}{a_n}\le q$ für fast alle $n$ (wähle $\varepsilon = \frac14$ in der Grenzwertdefinition), also ist $\sum a_n$ (absolut) konvergent.\\
d) Falsch. $a_n = \frac1{n^2}$: Die Reihe konvergiert, aber $\limsup\sqrt[n]{a_n} = \lim\sqrt[n]{a_n} = 1$. Das Wurzelkriterium ist nur hinreichend.'''},
  {'kind': 'Kurzbeweis', 'title': 'Quotientenkriterium beweisen',
   'statement': r'''Sei $(a_n)$ eine Folge in $\C$, und es gebe $q\in(0,1)$ und $n_0\in\N$ mit $a_n\neq0$ und $\bigl|\frac{a_{n+1}}{a_n}\bigr|\le q$ für alle $n\ge n_0$. Zeigen Sie mithilfe des Majorantenkriteriums, dass $\sum a_n$ absolut konvergiert.''',
   'solution': r'''Für $n\ge n_0$ ist $|a_{n+1}|\le q|a_n|$. Per Induktion folgt $|a_n|\le q^{n-n_0}|a_{n_0}|$ für alle $n\ge n_0$:\\
\emph{Anfang} $n = n_0$: $|a_{n_0}|\le q^0|a_{n_0}|$ \quad\emph{Schritt:} $|a_{n+1}|\le q|a_n|\le q\cdot q^{n-n_0}|a_{n_0}| = q^{n+1-n_0}|a_{n_0}|$.\\
Mit $C := |a_{n_0}|q^{-n_0}$ gilt also $|a_n|\le Cq^n$ für alle $n\ge n_0$. Die Reihe $\sum_n Cq^n = C\sum_n q^n$ konvergiert, da $0<q<1$ (geometrische Reihe aus Abschnitt~5.1, Vorfaktor mit Satz~5.2). Nach dem Majorantenkriterium konvergiert $\sum_{n\ge n_0}|a_n|$, und da endlich viele Anfangsglieder die Konvergenz nicht beeinflussen, auch $\sum_{n=0}^\infty|a_n|$. Also ist $\sum a_n$ absolut konvergent.'''},
 ]},
  {'id': 'doppel', 'title': 'Umordnung, Doppelreihen, Cauchyprodukt', 'secs': ['ana-5-4-umordnungssaetze', 'ana-5-5-doppelreihen', 'ana-5-6-cauchyprodukt'],
 'must': r'''\begin{itemize}
\item Umordnungssatz (Satz~5.14): Absolut konvergente Reihen dürfen beliebig umgeordnet werden, der Wert bleibt. Riemannscher Umordnungssatz (Satz~5.15): Bedingt konvergente reelle Reihen lassen sich auf jeden Wert in $\R\cup\{\pm\infty\}$ umordnen. (Nummern im Skript fehlen, Vorlesung vom 15.12.\ liegt nicht vor.)
\item Doppelreihe (Def.~5.16) als Reihe $\sum_k a_{\delta(k)}$ über eine Bijektion $\delta\colon\N\to\N^2$; bei absoluter Konvergenz unabhängig von $\delta$.
\item Satz~5.17: Für $a_{m,n}\ge0$ sind Doppelreihe, „Zeilen zuerst“ und „Spalten zuerst“ gleichzeitig konvergent mit gleichem Wert.
\item Doppelreihensatz (Kor.~5.18): Für $a_{m,n}\in\C$ darf man vertauschen, sobald $\sum_m\sum_n|a_{m,n}|<\infty$.
\item Winkelsummen ($\max\{j,k\} = l$, $2l-1$ Felder) und Diagonalsummen ($j+k = l$, $l-1$ Felder) zum Abschätzen (Beispiele vom 22.12.).
\item Cauchyprodukt (Def.~5.19) $c_n = \sum_{k=0}^n a_kb_{n-k}$ wörtlich; Satz~5.20: beide absolut konvergent $\Rightarrow$ $\sum c_n$ absolut konvergent, $\sum c_n = \sum a_n\cdot\sum b_n$; Beweisidee über den Doppelreihensatz.
\item Standardrechnung $\sum(n+1)q^n = \frac1{(1-q)^2}$ für $|q|<1$; Gegenbeispiel $a_n = b_n = \frac{(-1)^n}{\sqrt{n+1}}$ (Cauchyprodukt divergent).
\end{itemize}''',
 'tasks': [
  {'kind': 'Definition', 'title': 'Cauchyprodukt und Produktsatz',
   'statement': r'''Definieren Sie das Cauchyprodukt zweier Reihen $\sum_{n=0}^\infty a_n$ und $\sum_{n=0}^\infty b_n$ und formulieren Sie Satz~5.20. Geben Sie $c_0$, $c_1$ und $c_2$ explizit in den $a_k,b_k$ an.''',
   'solution': r'''\textbf{Def.~5.19:} Ist $c_n := \sum_{k=0}^n a_kb_{n-k}$ für alle $n\in\N_0$, so heißt $\sum_{n=0}^\infty c_n$ das Cauchyprodukt von $\sum a_n$ und $\sum b_n$.\\
\textbf{Satz~5.20:} Sind $\sum a_n$ und $\sum b_n$ absolut konvergent, so ist auch $\sum c_n$ absolut konvergent, und es gilt $\sum_{n=0}^\infty a_n\cdot\sum_{n=0}^\infty b_n = \sum_{n=0}^\infty c_n$.\\
$c_0 = a_0b_0$, \quad $c_1 = a_0b_1+a_1b_0$, \quad $c_2 = a_0b_2+a_1b_1+a_2b_0$.'''},
  {'kind': 'Rechnen', 'title': 'Cauchyprodukt geometrischer Reihen',
   'statement': r'''\begin{enumerate}[label=\alph*)]
\item Berechnen Sie die Glieder $c_n$ des Cauchyprodukts von $\sum_{n=0}^\infty\bigl(\frac12\bigr)^n$ und $\sum_{n=0}^\infty\bigl(\frac13\bigr)^n$ in geschlossener Form und bestätigen Sie damit direkt, dass $\sum_{n=0}^\infty c_n = \sum\bigl(\frac12\bigr)^n\cdot\sum\bigl(\frac13\bigr)^n$ gilt.
\item Bestimmen Sie mit Satz~5.20 den Wert von $\displaystyle\sum_{n=0}^\infty(n+1)\Bigl(-\frac13\Bigr)^n$.
\end{enumerate}''',
   'solution': r'''a) Beide Reihen sind absolut konvergent (geometrisch mit $|q|<1$). Es ist
\[ c_n = \sum_{k=0}^n\Bigl(\frac12\Bigr)^k\Bigl(\frac13\Bigr)^{n-k} = \Bigl(\frac13\Bigr)^n\sum_{k=0}^n\Bigl(\frac32\Bigr)^k = \Bigl(\frac13\Bigr)^n\cdot\frac{(\frac32)^{n+1}-1}{\frac32-1} = 3\Bigl(\frac12\Bigr)^n-2\Bigl(\frac13\Bigr)^n. \]
(Probe: $c_0 = 1$, $c_1 = \frac12+\frac13 = \frac56 = \frac32-\frac23$.) Mit Satz~5.2:
\[ \sum_{n=0}^\infty c_n = 3\cdot\frac1{1-\frac12}-2\cdot\frac1{1-\frac13} = 6-3 = 3 = 2\cdot\frac32 = \sum\Bigl(\frac12\Bigr)^n\cdot\sum\Bigl(\frac13\Bigr)^n. \]
b) Mit $q = -\frac13$, $|q|<1$, ist $\sum q^n$ absolut konvergent mit Wert $\frac1{1-q} = \frac34$. Das Cauchyprodukt mit sich selbst hat $c_n = \sum_{k=0}^n q^kq^{n-k} = (n+1)q^n$. Nach Satz~5.20:
\[ \sum_{n=0}^\infty(n+1)\Bigl(-\frac13\Bigr)^n = \Bigl(\frac34\Bigr)^2 = \frac9{16}. \]'''},
  {'kind': 'Rechnen', 'title': 'Eine Reihe als Doppelreihe',
   'statement': r'''Setzen Sie $a_{m,n} := 3^{-n}$ für $m\le n$ und $a_{m,n} := 0$ für $m>n$ ($m,n\in\N$). Zeigen Sie mit Satz~5.17, dass $\displaystyle\sum_{n=1}^\infty\frac n{3^n} = \frac34$ gilt.''',
   'solution': r'''Alle $a_{m,n}\ge0$, also darf man nach Satz~5.17 in beiden Reihenfolgen summieren; konvergiert eine iterierte Reihe, so auch die andere mit demselben Wert.\\
\emph{Spalten zuerst} (fest $n$, Summe über $m$): $\sum_{m=1}^\infty a_{m,n} = \sum_{m=1}^n3^{-n} = \frac n{3^n}$. Die Spaltenreihe ist also genau $\sum_n\frac n{3^n}$.\\
\emph{Zeilen zuerst} (fest $m$, Summe über $n\ge m$):
\[ \sum_{n=1}^\infty a_{m,n} = \sum_{n=m}^\infty\frac1{3^n} = \frac1{3^m}\cdot\frac1{1-\frac13} = \frac32\cdot\frac1{3^m},\qquad\sum_{m=1}^\infty\frac32\cdot\frac1{3^m} = \frac32\cdot\frac{\frac13}{1-\frac13} = \frac32\cdot\frac12 = \frac34. \]
Die Zeilenreihe konvergiert gegen $\frac34$, nach Satz~5.17 also auch die Spaltenreihe, mit demselben Wert: $\sum_{n=1}^\infty\frac n{3^n} = \frac34$.'''},
  {'kind': 'Wahr/Falsch', 'title': 'Was darf man vertauschen?',
   'statement': r'''Entscheiden Sie, ob die Aussage wahr oder falsch ist, und begründen Sie (Satz oder Gegenbeispiel).
\begin{enumerate}[label=\alph*)]
\item Jede Umordnung einer konvergenten Reihe konvergiert gegen denselben Wert.
\item Sind $\sum a_n$ und $\sum b_n$ konvergent, so ist ihr Cauchyprodukt konvergent.
\item Sind $a_{m,n}\ge0$ und gilt $\sum_m\bigl(\sum_n a_{m,n}\bigr) = 5$, so gilt auch $\sum_n\bigl(\sum_m a_{m,n}\bigr) = 5$.
\item Existieren beide iterierten Reihen $\sum_m\bigl(\sum_n a_{m,n}\bigr)$ und $\sum_n\bigl(\sum_m a_{m,n}\bigr)$ (mit $a_{m,n}\in\R$), so sind sie gleich.
\end{enumerate}''',
   'solution': r'''a) Falsch. Die alternierende harmonische Reihe $\sum\frac{(-1)^{n+1}}n = \log2$ konvergiert, aber nicht absolut; nach dem Riemannschen Umordnungssatz gibt es Umordnungen mit anderem Wert (z.\,B.\ „ein positives, zwei negative Glieder“ ergibt $\frac12\log2$). Richtig ist die Aussage nur für absolut konvergente Reihen (Umordnungssatz).\\
b) Falsch. $a_n = b_n = \frac{(-1)^n}{\sqrt{n+1}}$: Beide Reihen konvergieren (Leibniz), aber für das Cauchyprodukt gilt $|c_n| = \sum_{k=0}^n\frac1{\sqrt{(k+1)(n-k+1)}}\ge\frac{2(n+1)}{n+2}\ge1$, da $(k+1)(n-k+1)\le(\frac n2+1)^2$. Also ist $(c_n)$ keine Nullfolge und $\sum c_n$ divergiert (Satz~5.1).\\
c) Wahr. Satz~5.17: Bei nichtnegativen Gliedern konvergieren mit einer iterierten Reihe auch die Doppelreihe und die andere iterierte Reihe, alle mit demselben Wert $5$.\\
d) Falsch. $a_{m,m} = 1$, $a_{m,m+1} = -1$, sonst $a_{m,n} = 0$. Jede Zeilensumme ist $1-1 = 0$, also $\sum_m(\sum_n a_{m,n}) = 0$. Spalte $1$ hat Summe $1$, jede Spalte $n\ge2$ hat $-1+1 = 0$, also $\sum_n(\sum_m a_{m,n}) = 1$. Der Doppelreihensatz greift nicht, da $\sum_m\sum_n|a_{m,n}| = \sum_m2 = \infty$.'''},
 ]},
 ],
 'probe': {'minutes': 60, 'tasks': [
  {'kind': 'Definition', 'title': 'Drei Definitionen (8 Min.)',
   'statement': r'''Sei $A\subseteq\R$ nichtleer und $(a_n)$ eine Folge in $\R$. Definieren Sie:
\begin{enumerate}[label=\alph*)]
\item $s = \sup A$,
\item $(a_n)$ konvergiert gegen $a\in\R$,
\item $(a_n)$ ist eine Cauchyfolge.
\end{enumerate}''',
   'solution': r'''a) $s$ ist obere Schranke von $A$ ($x\le s$ für alle $x\in A$), und für jede obere Schranke $t$ von $A$ gilt $s\le t$ (kleinste obere Schranke, Def.~2.16). Gleichwertig: $s$ ist obere Schranke, und zu jedem $\varepsilon>0$ gibt es $x\in A$ mit $x>s-\varepsilon$.\\
b) Zu jedem $\varepsilon>0$ gibt es ein $n_0\in\N$ mit $|a_n-a|<\varepsilon$ für alle $n\ge n_0$ (Def.~3.3).\\
c) Zu jedem $\varepsilon>0$ gibt es ein $N\in\N$ mit $|a_n-a_m|<\varepsilon$ für alle $m,n\ge N$ (Def.~3.22).'''},
  {'kind': 'Rechnen', 'title': 'Supremum und Infimum (8 Min.)',
   'statement': r'''Bestimmen Sie Supremum und Infimum der Menge
\[ M = \Bigl\{\frac{n-1}{n+1}\Bigm| n\in\N\Bigr\} \]
und entscheiden Sie, ob es sich um Maximum bzw.\ Minimum handelt. Beweisen Sie Ihre Aussagen.''',
   'solution': r'''Es ist $\frac{n-1}{n+1} = 1-\frac2{n+1}$, also streng monoton wachsend in $n$.\\
\emph{Infimum:} Für $n = 1$ ergibt sich $0\in M$, und $1-\frac2{n+1}\ge1-\frac22 = 0$ für alle $n\ge1$. Also ist $0$ untere Schranke und liegt in $M$: $\inf M = \min M = 0$.\\
\emph{Supremum:} $1-\frac2{n+1}<1$ für alle $n$, also ist $1$ obere Schranke, aber $1\notin M$. Sei $\varepsilon>0$. Nach Archimedes gibt es $n\in\N$ mit $n+1>\frac2\varepsilon$, also $\frac2{n+1}<\varepsilon$ und damit $\frac{n-1}{n+1}>1-\varepsilon$. Also ist keine Zahl $1-\varepsilon$ obere Schranke: $\sup M = 1$. Ein Maximum gibt es nicht, weil $1\notin M$.'''},
  {'kind': 'Beweis', 'title': 'Grenzwert mit ε (8 Min.)',
   'statement': r'''Zeigen Sie mit der Definition der Konvergenz (ohne Grenzwertsätze):
\[ \lim_{n\to\infty}\frac{3n+1}{n+2} = 3. \]''',
   'solution': r'''\emph{Schmierzettel:} $\bigl|\frac{3n+1}{n+2}-3\bigr| = \bigl|\frac{3n+1-3n-6}{n+2}\bigr| = \frac5{n+2}<\frac5n$.\\
\emph{Reinschrift:} Sei $\varepsilon>0$. Nach dem Archimedischen Axiom gibt es $n_0\in\N$ mit $n_0>\frac5\varepsilon$. Für alle $n\ge n_0$ gilt dann
\[ \Bigl|\frac{3n+1}{n+2}-3\Bigr| = \frac5{n+2}<\frac5n\le\frac5{n_0}<\varepsilon . \]
Also konvergiert die Folge gegen $3$ (Def.~3.3).'''},
  {'kind': 'Beweis', 'title': 'Rekursive Folge (10 Min.)',
   'statement': r'''Es sei $a_1 := 1$ und $a_{n+1} := \sqrt{3+2a_n}$ für $n\in\N$. Zeigen Sie, dass $(a_n)$ konvergiert, und bestimmen Sie den Grenzwert.''',
   'solution': r'''\emph{Beschränkt:} Behauptung $0\le a_n<3$ für alle $n$. $a_1 = 1$. Gilt $0\le a_n<3$, so ist $3\le3+2a_n<9$, also $0<a_{n+1} = \sqrt{3+2a_n}<3$ (Wurzel ist monoton, Lemma~2.21). Induktion.\\
\emph{Monoton wachsend:} $a_{n+1}>a_n\iff3+2a_n>a_n^2$ (beide Seiten $\ge0$, Lemma~2.21) $\iff a_n^2-2a_n-3<0\iff(a_n-3)(a_n+1)<0$. Das gilt wegen $0\le a_n<3$.\\
\emph{Konvergenz:} Monoton und beschränkt, also konvergent (Kor.~3.14), $a := \lim a_n$, und $a\in[1,3]$ (Satz~3.8, $a_n\ge a_1 = 1$).\\
\emph{Grenzwert:} Aus $a_{n+1}^2 = 3+2a_n$ folgt mit den Grenzwertsätzen $a^2 = 3+2a$, also $(a-3)(a+1) = 0$. Da $a\ge1$, ist $a = 3$.'''},
  {'kind': 'Rechnen', 'title': 'Komplexe Zahl und Folge (6 Min.)',
   'statement': r'''Sei $z = \dfrac{2+i}{1-i}$. Bestimmen Sie $\Real z$, $\Imag z$ und $|z|$. Konvergiert die Folge $(z^n)_{n\in\N}$?''',
   'solution': r'''Mit dem konjugierten Nenner: $z = \frac{(2+i)(1+i)}{(1-i)(1+i)} = \frac{2+2i+i-1}2 = \frac{1+3i}2$. Also $\Real z = \frac12$, $\Imag z = \frac32$, $|z| = \frac{\sqrt{1+9}}2 = \frac{\sqrt{10}}2>1$.\\
Dann $|z^n| = |z|^n\to\infty$. Die Folge ist unbeschränkt und konvergiert daher nicht (konvergente Folgen sind beschränkt, wie Satz~3.5 in $\C$).'''},
  {'kind': 'Rechnen', 'title': 'Vier Reihen (14 Min.)',
   'statement': r'''Entscheiden Sie mit Begründung, ob die Reihe konvergiert. Bei (c) bestimmen Sie auch den Wert.
\begin{enumerate}[label=(\alph*)]
\item $\displaystyle\sum_{n=1}^\infty\frac{n+1}{n^2+3}$,
\item $\displaystyle\sum_{n=0}^\infty\frac{(-1)^n}{3n+2}$ (konvergent? absolut konvergent?),
\item $\displaystyle\sum_{n=1}^\infty\frac{2^n+3^n}{6^n}$,
\item $\displaystyle\sum_{n=1}^\infty\frac{3^n\,n!}{(2n)!}$.
\end{enumerate}''',
   'solution': r'''(a) Divergent. Für $n\ge1$ ist $n^2+3\le4n^2$ und $n+1\ge n$, also $\frac{n+1}{n^2+3}\ge\frac n{4n^2} = \frac14\cdot\frac1n\ge0$. Minorantenkriterium mit der harmonischen Reihe.\\
(b) $b_n = \frac1{3n+2}$ ist positiv, monoton fallend und eine Nullfolge, also konvergiert die Reihe nach Leibniz. Nicht absolut: $\frac1{3n+2}\ge\frac1{5n}$ für $n\ge1$, und $\sum\frac1n$ divergiert (Minorante).\\
(c) $\frac{2^n+3^n}{6^n} = \bigl(\frac13\bigr)^n+\bigl(\frac12\bigr)^n$. Zwei konvergente geometrische Reihen, also nach Satz~5.2
\[ \sum_{n=1}^\infty\Bigl(\frac13\Bigr)^n+\sum_{n=1}^\infty\Bigl(\frac12\Bigr)^n = \frac{1/3}{1-1/3}+\frac{1/2}{1-1/2} = \frac12+1 = \frac32 . \]
(d) Quotientenkriterium: $\frac{a_{n+1}}{a_n} = \frac{3^{n+1}(n+1)!}{(2n+2)!}\cdot\frac{(2n)!}{3^nn!} = \frac{3(n+1)}{(2n+2)(2n+1)} = \frac3{2(2n+1)}\to0<1$. Absolut konvergent.'''},
  {'kind': 'Kurzbeweis', 'title': 'Betrag einer konvergenten Folge (6 Min.)',
   'statement': r'''\begin{enumerate}[label=\alph*)]
\item Zeigen Sie: Gilt $a_n\to a$, so gilt $|a_n|\to|a|$.
\item Gilt auch die Umkehrung? Beweis oder Gegenbeispiel.
\end{enumerate}''',
   'solution': r'''a) Inverse Dreiecksungleichung (Kor.~2.11, angewandt auf $a_n$ und $-a$): $\bigl||a_n|-|a|\bigr|\le|a_n-a|$. Zu $\varepsilon>0$ wähle $n_0$ mit $|a_n-a|<\varepsilon$ für $n\ge n_0$. Dann $\bigl||a_n|-|a|\bigr|<\varepsilon$ für $n\ge n_0$.\\
b) Nein: $a_n = (-1)^n$. Dann $|a_n| = 1\to1$, aber $(a_n)$ hat die Häufungswerte $1$ und $-1$ und konvergiert nicht (Satz~3.17, Teilfolgen). Richtig ist die Umkehrung nur für $a = 0$: $|a_n|\to0\iff a_n\to0$.'''},
 ]},
 'merk': r'''\textbf{Definitionen, die du wörtlich aufschreiben können musst}
\begin{itemize}
\item Angeordneter Körper (Def.~2.4), Betrag (Def.~2.8), Archimedisches Axiom (Def.~2.12).
\item Obere Schranke, Supremum, Infimum, Maximum (Def.~2.16) und die $\varepsilon$-Form: $s = \sup A\iff$ $s$ obere Schranke und $\forall\varepsilon>0\ \exists x\in A$: $x>s-\varepsilon$.
\item Konvergenz (Def.~3.3), uneigentliche Konvergenz (Def.~3.10), monoton (Def.~3.12), Teilfolge (Def.~3.15), Häufungswert (Def.~3.16), $\limsup$/$\liminf$ (Def.~3.18), Cauchyfolge (Def.~3.22), vollständig (Def.~3.24).
\item Reihe = Folge der Partialsummen; absolut konvergent; Cauchyprodukt (Def.~5.19).
\end{itemize}
\textbf{Sätze mit Namen}
\begin{itemize}
\item Bernoulli (Satz~2.7): $(1+x)^n>1+nx$ für $x>-1$, $x\neq0$, $n\ge2$. Dreiecksungleichung (Satz~2.10) und inverse Dreiecksungleichung (Kor.~2.11).
\item Monoton und beschränkt $\Rightarrow$ konvergent (Kor.~3.14). Bolzano-Weierstraß (Satz~3.21): beschränkt $\Rightarrow$ konvergente Teilfolge. $\R$ und $\C$ sind vollständig (Satz~3.25, Kor.~4.5).
\item $z_n\to z\iff\Real z_n\to\Real z$ und $\Imag z_n\to\Imag z$ (Satz~4.4).
\item Satz~5.1: $\sum a_n$ konvergent $\Rightarrow a_n\to0$ (Umkehrung falsch). Cauchykriterium (Satz~5.3).
\item Majorantenkriterium (Satz~5.4, Umkehrung: Minorante), absolut konvergent $\Rightarrow$ konvergent (Satz~5.6), Leibniz (Satz~5.7), Quotientenkriterium (Satz~5.8), Wurzelkriterium (Satz~5.9), Verdichtung (Satz~5.10: $\sum\frac1{n^s}$ konvergiert $\iff s>1$), Umordnung (Satz~5.14, 5.15).
\item Doppelreihensatz (Kor.~5.18), Produktsatz (Satz~5.20): beide absolut konvergent $\Rightarrow$ $\sum c_n = \sum a_n\cdot\sum b_n$.
\end{itemize}
\textbf{Standardgrenzwerte und Standardreihen}
\begin{itemize}
\item $\frac1n\to0$, $q^n\to0$ für $|q|<1$, $\sqrt[n]n\to1$, $\sqrt[n]c\to1$ ($c>0$), $\bigl(1+\frac1n\bigr)^n\to e$, $\sqrt{n+1}-\sqrt n = \frac1{\sqrt{n+1}+\sqrt n}\to0$.
\item $\sum_{n=0}^\infty q^n = \frac1{1-q}$ ($|q|<1$), $\sum\frac1{n(n+1)} = 1$ (Teleskop), $\sum\frac1{n^2}$ konvergent, $\sum\frac1n$ und $\sum\frac1{\sqrt n}$ divergent, $\sum\frac{(-1)^n}n$ konvergent, aber nicht absolut.
\end{itemize}
\textbf{Die Standardargumente}
\begin{itemize}
\item \emph{$\varepsilon$-Beweis:} Schmierzettel $|a_n-a|\le\frac Cn$, dann $n_0>\frac C\varepsilon$ (Archimedes), Reinschrift „Sei $\varepsilon>0$ … für alle $n\ge n_0$ …“.
\item \emph{Supremum beweisen:} (i) obere Schranke, (ii) zu $\varepsilon>0$ ein Element über $s-\varepsilon$ angeben.
\item \emph{Rekursive Folge:} Beschränktheit und Monotonie per Induktion, dann Kor.~3.14, Grenzwert aus der Fixpunktgleichung, falsche Lösung ausschließen.
\item \emph{Divergenz einer Folge:} zwei Teilfolgen mit verschiedenen Grenzwerten, oder unbeschränkt.
\item \emph{Reihe:} Nullfolge? $\to$ Vergleich mit bekannter Reihe $\to$ alternierend: Leibniz $\to$ Fakultäten: Quotient $\to$ hoch $n$: Wurzel. Grenzwert $1$ heißt: anderes Kriterium nehmen.
\item \emph{Komplex:} durch $\overline{\text{Nenner}}$ erweitern, $|z^n| = |z|^n$.
\end{itemize}
\textbf{Am Testtag:} Erst alle Aufgaben überfliegen, mit Definitionen und Rechenaufgaben anfangen. Bei Beweisen immer hinschreiben, was zu zeigen ist und welche Definition benutzt wird; Teilpunkte gibt es auch für einen sauberen Ansatz.''',
},
]


# Zusätzliche Aufgaben aus den Büchern (Formulierung in eigenen Worten, siehe books.py)
import books as _BK
_EXTRA = {'ua': ['f-2.1-2'], 'basis': ['b-1.5-1'], 'dim': ['f-1.5-6'], 'rang': ['b-1.5-8'], 'summe': ['b-1.6-1']}
_EXB = {e['id']: e for e in _BK.EX}
for _t in TESTS:
    for _x in _t['topics']:
        for _eid in _EXTRA.get(_x['id'], []):
            _e = _EXB[_eid]
            _x['tasks'].append({'kind': _e['kind'], 'title': _e['title'], 'statement': _e['statement'], 'solution': _e['solution']})


def build(tex2html, add_xrefs):
    def h(s, c):
        return add_xrefs(tex2html(s), c)
    out = []
    for t in TESTS:
        c = t['course']
        def tasks(lst, pre):
            return [{'id': '%s-%s-%d' % (t['id'], pre, k), 'kind': x['kind'], 'title': x['title'],
                     'statement': h(x['statement'], c), 'solution': h(x['solution'], c)} for k, x in enumerate(lst)]
        out.append({'id': t['id'], 'course': c, 'title': t['title'], 'date': t['date'], 'time': t['time'], 'room': t['room'],
                    'scope': h(t['scope'], c), 'days': t['days'],
                    'topics': [{'id': x['id'], 'title': x['title'], 'secs': x['secs'], 'lesson': x.get('lesson', '%s-%s' % (t['id'], x['id'])), 'must': h(x['must'], c),
                                'tasks': tasks(x['tasks'], x['id'])} for x in t['topics']],
                    'probe': {'minutes': t['probe']['minutes'], 'tasks': tasks(t['probe']['tasks'], 'probe')},
                    'merk': h(t['merk'], c)})
    return out
