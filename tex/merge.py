import re,sys
fach,title,out,files=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4:]
ops=set(); bodies=[]
for f in files:
    s=open(f+'.tex').read()
    for m in re.findall(r'\\DeclareMathOperator\{\\(\w+)\}\{(\w+)\}',s): ops.add(m)
    b=s[s.index(r'\begin{document}')+len(r'\begin{document}'):s.index(r'\end{document}')]
    m=re.search(r'\\skripttitel\{[^}]*\}\{([^}]*)\}\{([^}]*)\}\{(.*)\}\n',b)
    head=f"\\section{{{m.group(1)} ({m.group(2)})}}\n{{\\small\\textit{{{m.group(3)}}}}}\\par\\medskip\n"
    b=b[:m.start()]+head+b[m.end():]
    b=b.replace(r'\subsection*{',r'\subsubsection*{').replace(r'\section*{',r'\subsection*{')
    bodies.append(b+"\n\\clearpage\n")
pre=open('preamble.tex').read()
defs="".join(f"\\DeclareMathOperator{{\\{a}}}{{{b}}}\n" for a,b in sorted(ops))
doc=pre+defs+r"""
\usepackage{tocloft}\renewcommand{\contentsname}{Inhalt}\setcounter{secnumdepth}{0}\setcounter{tocdepth}{1}
\fancyhead[L]{\small """+fach+r" · Gesamtskript}\fancyhead[R]{\small\leftmark}"+r"""
\renewcommand{\sectionmark}[1]{\markboth{#1}{}}
\begin{document}
\begin{titlepage}\centering\vspace*{4cm}
{\Huge\bfseries """+title+r"""\par}\vspace{1em}{\Large Gesamtskript nach Vorlesungen · WS 26/27\par}\vspace{2em}
{\small Abschrift der Tafelbilder, ergänzt durch Mitschrift und Zusammenfassung.\\
Stand: 28.11.2026\par}\vspace{2em}
\begin{minipage}{0.8\textwidth}\small
\textbf{Legende:}\\[0.3em]
\textcolor{ergc}{\rule{2.5pt}{8pt}} \textbf{Ergänzung}: eigene Erklärung, nicht von der Tafel\\
\textcolor{zsfc}{\rule{2.5pt}{8pt}} \textbf{Aus der Zusammenfassung}: Stoff, der nicht auf den Fotos ist\\
\textcolor{red!70!black}{\rule{2.5pt}{8pt}} \textbf{Lücke}: fehlt in allen Quellen
\end{minipage}
\end{titlepage}
\tableofcontents\clearpage
"""+"".join(bodies)+r"\end{document}"
open(out+'.tex','w').write(doc)
