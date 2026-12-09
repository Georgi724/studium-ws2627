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
