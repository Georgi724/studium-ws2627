import re,sys
fach,out,tech,files=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4:]
envs='definition|satz|prop|lemma|korollar|notation|bemerkung'
typ={'definition':'Def.','satz':'Satz','prop':'Prop.','lemma':'Lemma','korollar':'Kor.','notation':'Not.','bemerkung':'Bem.'}
ops=set(); items=[]
for f in files:
    s=open(f+'.tex').read()
    for m in re.findall(r'\\DeclareMathOperator\{\\(\w+)\}\{(\w+)\}',s): ops.add(m)
    m=re.search(r'\\skripttitel\{[^}]*\}\{([^}]*)\}\{([^}]*)\}',s); wo=m.group(1).replace('Woche ','W').replace(', ',' ')+' '+m.group(2)[:6]
    for m in re.finditer(r'\\begin\{('+envs+r')\}\{([^}]*)\}\{((?:[^{}]|\{[^{}]*\})*)\}(.*?)\\end\{\1\}',s,re.S):
        e,nr,name,body=m.groups()
        if e=='bemerkung' and not nr: continue
        body=re.sub(r'\\begin\{center\}.*?\\end\{center\}','',body,flags=re.S)
        items.append((wo,typ[e],nr,name,body.strip()))
pre=open('preamble.tex').read()
defs="".join(f"\\DeclareMathOperator{{\\{a}}}{{{b}}}\n" for a,b in sorted(ops))
rows=[]
for wo,t,nr,name,body in items:
    hd=f"\\textbf{{{t} {nr}}}"+(f" \\textit{{({name})}}" if name else "")+f"\\hfill{{\\scriptsize\\textcolor{{gray}}{{{wo}}}}}"
    rows.append(f"\\item[] {hd}\\\\\n{{\\small {body}}}\n")
doc=pre+defs+r"""
\renewcommand{\contentsname}{Inhalt}
\fancyhead[L]{\small """+fach+r""" · Übersicht}\fancyhead[R]{\small Sätze, Definitionen, Beweistechniken}
\begin{document}
\begin{center}{\LARGE\bfseries """+fach+r"""}\\[0.3em]{\large Übersicht: Definitionen, Sätze \& Beweistechniken}\\[0.3em]{\small Stand 23.11.2026 · alle Aussagen ohne Beweise · rechts steht, in welcher Vorlesung (Gesamtskript)}\end{center}
\hrule\medskip
\section*{Teil 1: Definitionen und Sätze}
\begin{itemize}[leftmargin=0pt,itemsep=0.6em]
"""+"".join(rows)+r"""\end{itemize}
\clearpage
\section*{Teil 2: Beweistechniken und Standardtricks}
\input{"""+tech+r"""}
\end{document}"""
open(out+'.tex','w').write(doc)
print(len(items))
