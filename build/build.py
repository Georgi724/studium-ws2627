import re, json, os, sys, glob, subprocess, html, hashlib, datetime
sys.path.insert(0, os.path.dirname(__file__))
import texconv as T
from texconv import grab, skipws, find_env_end, tex2html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = ROOT + '/tex'
SITE = ROOT + '/site'
FIGDIR = ROOT + '/build/figs'

BOX = {'definition': 'Definition', 'satz': 'Satz', 'prop': 'Proposition', 'lemma': 'Lemma',
       'korollar': 'Korollar', 'notation': 'Notation', 'bemerkung': 'Bemerkung', 'beispiel': 'Beispiel'}
OTHER = ['beweis', 'ergaenzung', 'zsf']
DAYS = {'Montag': 'Mo', 'Dienstag': 'Di', 'Mittwoch': 'Mi', 'Donnerstag': 'Do', 'Freitag': 'Fr'}

COURSES = {
    'ana': {'name': 'Analysis 1', 'short': 'Ana', 'prefix': 'ana1_'},
    'lag': {'name': 'Lineare Algebra 1', 'short': 'LAG', 'prefix': 'lag1_'},
}

def parse_header(s):
    m = re.search(r'\\skripttitel\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}\{', s)
    i = m.end() - 1
    topics, e = grab(s, i)
    q = ''
    mq = re.search(r'\\quelle\{', s)
    if mq:
        q, _ = grab(s, mq.end() - 1)
    week_day = m.group(2)
    wm = re.match(r'Woche (\d+), (\w+)', week_day)
    return dict(week=int(wm.group(1)), day=wm.group(2), date=m.group(3), topics_tex=topics, quelle_tex=q)

START_RE = re.compile(r'\\begin\{(' + '|'.join(list(BOX) + OTHER) + r')\}|\\luecke\{|\\(sub)?(sub)?section\*\{|\\begin\{center\}')

def parse_blocks(body):
    blocks = []
    i = 0
    def add_text(t):
        if t.strip():
            blocks.append({'kind': 'text', 'tex': t})
    while True:
        m = START_RE.search(body, i)
        if not m:
            add_text(body[i:]); break
        add_text(body[i:m.start()])
        tok = m.group(0)
        if tok.startswith('\\begin{center}'):
            be, after = find_env_end(body, 'center', m.end())
            blocks.append({'kind': 'text', 'tex': body[m.start():after]})
            i = after; continue
        if tok.startswith('\\luecke'):
            arg, j = grab(body, m.end() - 1)
            blocks.append({'kind': 'luecke', 'tex': arg})
            i = j; continue
        if 'section' in tok:
            arg, j = grab(body, m.end() - 1)
            lvl = 'h2' if tok.startswith('\\section') else ('h3' if tok.startswith('\\subsection') else 'h4')
            blocks.append({'kind': 'heading', 'level': lvl, 'tex': arg})
            i = j; continue
        env = m.group(1)
        j = m.end()
        if env in BOX:
            nr, j = grab(body, skipws(body, j))
            title, j = grab(body, skipws(body, j))
            be, after = find_env_end(body, env, j)
            blocks.append({'kind': env, 'nr': nr.strip(), 'title_tex': title, 'tex': body[j:be]})
        else:
            opt = ''
            j2 = skipws(body, j)
            if env == 'beweis' and j2 < len(body) and body[j2] == '[':
                opt, j = grab(body, j2, '[', ']')
            be, after = find_env_end(body, env, j)
            blocks.append({'kind': env, 'title_tex': opt, 'tex': body[j:be]})
        i = after
    return blocks

def collect_macros(files):
    mac = {
        '\\N': '\\mathbb{N}', '\\Z': '\\mathbb{Z}', '\\Q': '\\mathbb{Q}', '\\R': '\\mathbb{R}',
        '\\C': '\\mathbb{C}', '\\F': '\\mathbb{F}', '\\K': '\\mathbb{K}', '\\cls': '[#1]',
        '\\textcircled': '\\enclose{circle}{#1}',
    }
    for a, b in [('Real', 'Re'), ('Imag', 'Im'), ('Kern', 'ker'), ('Bild', 'im'), ('id', 'id'), ('Spann', 'span'), ('Rang', 'rang')]:
        mac['\\' + a] = '\\operatorname{%s}' % b
    for f in files:
        s = open(f).read()
        for a, b in re.findall(r'\\DeclareMathOperator\{\\(\w+)\}\{(\w+)\}', s):
            mac['\\' + a] = '\\operatorname{%s}' % b
    mac['\\sign'] = '\\operatorname{sign}'
    mac['\\textcircled'] = '\\textcircled{#1}'
    del mac['\\textcircled']
    return mac

XREF_RE = re.compile(r'(?<![\w>])(Satz|Sätze|Sätzen|Lemma|Lemmata|Proposition|Prop\.|Korollar|Kor\.|Definition|Def\.|Defn\.|Bemerkung|Bem\.|Beispiel|Bsp\.|Notation)((?:\s|\u00a0|&nbsp;)*)(\d+\.\d+)')

def add_xrefs(h, course):
    def rep(m):
        return '%s%s<a class="xref" data-ref="%s:%s">%s</a>' % (m.group(1), m.group(2), course, m.group(3), m.group(3))
    # only outside tags
    parts = re.split(r'(<[^>]+>)', h)
    return ''.join(p if p.startswith('<') else XREF_RE.sub(rep, p) for p in parts)

def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

def main():
    lectures = {}
    allfiles = []
    for c, meta in COURSES.items():
        files = sorted(f for f in glob.glob(SRC + '/' + meta['prefix'] + '1*.tex'))
        files = [f for f in files if re.search(r'_\d{4}\.tex$', f)]
        allfiles += files
        lst = []
        for f in files:
            s = open(f).read()
            hd = parse_header(s)
            body = s[s.index('\\begin{document}') + 16: s.index('\\end{document}')]
            body = re.sub(r'\\skripttitel\{[^}]*\}\{[^}]*\}\{[^}]*\}', '', body, count=1)
            # remove topics arg + quelle
            k = body.find('{')
            _, e = grab(body, k)
            body = body[:k] + body[e:]
            mq = re.search(r'\\quelle\{', body)
            if mq:
                _, e = grab(body, mq.end() - 1)
                body = body[:mq.start()] + body[e:]
            code = os.path.basename(f)[len(meta['prefix']):-4]  # e.g. 1124
            lid = '%s-%s' % (c, code)
            d, mth = int(code[2:]), int(code[:2])
            year = 2026
            lec = dict(id=lid, course=c, week=hd['week'], day=DAYS.get(hd['day'], hd['day']), dayLong=hd['day'],
                       date='%04d-%02d-%02d' % (year, mth, d), dateLabel=hd['date'],
                       topics=tex2html(hd['topics_tex']), quelle=tex2html(hd['quelle_tex']) if hd['quelle_tex'] else '',
                       blocks=[])
            for bi, b in enumerate(parse_blocks(body)):
                ob = {'kind': b['kind'], 'id': '%s-b%d' % (lid, bi)}
                if b['kind'] in BOX:
                    ob['nr'] = b['nr']; ob['label'] = BOX[b['kind']]
                    ob['title'] = tex2html(b['title_tex']).replace('<p>', '').replace('</p>', '') if b['title_tex'].strip() else ''
                    if b['nr']:
                        ob['id'] = '%s-%s-%s' % (c, b['kind'], b['nr'].replace('.', '_'))
                elif b['kind'] == 'beweis':
                    ob['title'] = tex2html(b['title_tex']).replace('<p>', '').replace('</p>', '') if b['title_tex'] else 'Beweis'
                elif b['kind'] == 'heading':
                    ob['level'] = b['level']
                    ob['html'] = add_xrefs(T.conv_inline(T.extract_math(b['tex'])), c)
                    lec['blocks'].append(ob); continue
                ob['html'] = add_xrefs(tex2html(b['tex']), c)
                sub = __import__("topics").SUBS.get(c, {}).get(ob.get('nr'))
                if sub and b['kind'] in BOX:
                    lec['blocks'].append({'kind': 'heading', 'level': 'h3', 'id': ob['id'] + '-sub', 'html': sub})
                lec['blocks'].append(ob)
            # titles from first heading
            lst.append(lec)
        lectures[c] = lst

    # ---- Nachbereiten-Seiten (tex/nach/<lec-id>.tex)
    NACH = {}
    nfiles = sorted(glob.glob(SRC + '/nach/*.tex'))
    allfiles += nfiles
    for f in nfiles:
        lid = os.path.basename(f)[:-4]; c = lid.split('-')[0]
        s = open(f).read()
        if '\\begin{document}' in s:
            s = s[s.index('\\begin{document}') + 16: s.index('\\end{document}')]
        bl = []
        for bi, b in enumerate(parse_blocks(s)):
            ob = {'kind': b['kind'], 'id': '%s-n%d' % (lid, bi)}
            if b['kind'] in BOX:
                ob['nr'] = b['nr']; ob['label'] = BOX[b['kind']]
                ob['title'] = tex2html(b['title_tex']).replace('<p>', '').replace('</p>', '') if b['title_tex'].strip() else ''
            elif b['kind'] == 'beweis':
                ob['title'] = tex2html(b['title_tex']).replace('<p>', '').replace('</p>', '') if b['title_tex'] else 'Beweis'
            elif b['kind'] == 'heading':
                ob['level'] = b['level']; ob['html'] = add_xrefs(T.conv_inline(T.extract_math(b['tex'])), c)
                bl.append(ob); continue
            ob['html'] = add_xrefs(tex2html(b['tex']), c)
            bl.append(ob)
        NACH[lid] = bl

    # ---- techniques
    tech = {}
    for c in COURSES:
        s = open('%s/tech_%s1.tex' % (SRC, c)).read()
        items = []
        for m in re.finditer(r'\\technik\{', s):
            t, e = grab(s, m.end() - 1)
            b, _ = grab(s, skipws(s, e))
            items.append({'title': T.conv_inline(T.extract_math(t)), 'html': add_xrefs(tex2html(b), c)})
        tech[c] = items

    # ---- exercises / sheets (authored in src/uebung.py)
    import uebung
    ueb = uebung.build(tex2html, add_xrefs)
    import tests as TS
    import eip as EIPB
    EIPB.build(ROOT if 'ROOT' in globals() else __import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))))
    tests = TS.build(tex2html, add_xrefs)

    # ---- figures
    figsvg = []
    pre = r"""\documentclass[tikz,border=3pt]{standalone}
\usepackage{amsmath,amssymb,mathtools}\usepackage{xcolor}
\usetikzlibrary{arrows.meta,calc,angles,quotes,decorations.pathreplacing}
\definecolor{defc}{HTML}{1F5FA8}\definecolor{satzc}{HTML}{B03A2E}\definecolor{bemc}{HTML}{5D6D7E}\definecolor{bspc}{HTML}{1E8449}\definecolor{ergc}{HTML}{B9770E}
\newcommand{\N}{\mathbb{N}}\newcommand{\Z}{\mathbb{Z}}\newcommand{\Q}{\mathbb{Q}}\newcommand{\R}{\mathbb{R}}\newcommand{\C}{\mathbb{C}}\newcommand{\F}{\mathbb{F}}\newcommand{\K}{\mathbb{K}}
\DeclareMathOperator{\Kern}{ker}\DeclareMathOperator{\Bild}{im}\DeclareMathOperator{\id}{id}
\begin{document}
"""
    os.makedirs(FIGDIR, exist_ok=True)
    for k, src in enumerate(T.FIGS):
        h = hashlib.md5(src.encode()).hexdigest()[:10]
        svg = '%s/%s.svg' % (FIGDIR, h)
        if not os.path.exists(svg):
            tex = '%s/%s.tex' % (FIGDIR, h)
            open(tex, 'w').write(pre + src + '\n\\end{document}\n')
            r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', h + '.tex'], cwd=FIGDIR, capture_output=True)
            if r.returncode != 0:
                print('FIG FAIL', k, r.stdout.decode()[-600:])
                figsvg.append('<div class="luecke">Abbildung konnte nicht erzeugt werden.</div>'); continue
            subprocess.run(['pdftocairo', '-svg', h + '.pdf', h + '.svg'], cwd=FIGDIR, check=True)
        data = open(svg).read()
        data = re.sub(r'<\?xml[^>]*>', '', data)
        def sc(m):
            return '%s="%.1fpt"' % (m.group(1), float(m.group(2)) * 1.55)
        data = re.sub(r'(width|height)="([\d.]+)(?:pt)?"', sc, data, count=2)
        # make ids unique
        data = re.sub(r'id="([^"]+)"', lambda m: 'id="f%s-%s"' % (h, m.group(1)), data)
        data = re.sub(r'(xlink:href|href)="#([^"]+)"', lambda m: '%s="#f%s-%s"' % (m.group(1), h, m.group(2)), data)
        data = re.sub(r'url\(#([^)]+)\)', lambda m: 'url(#f%s-%s)' % (h, m.group(1)), data)
        figsvg.append('<figure class="fig">%s</figure>' % data)

    # ---- render math
    macros = collect_macros(allfiles)
    rendered, errs = T.render_math(macros, ROOT)
    for e in errs:
        print('KATEX ERR', e)
    print('unknown cmds:', T.UNKNOWN)
    def F(x):
        if isinstance(x, str):
            return T.fill(x, rendered, figsvg)
        if isinstance(x, list):
            return [F(y) for y in x]
        if isinstance(x, dict):
            return {k: F(v) for k, v in x.items()}
        return x
    NACH = F(NACH)
    raw_lectures = lectures
    import topics as TP
    topics, block_sec = {}, {}
    for c in COURSES:
        topics[c], bs = TP.assign(c, lectures[c])
        block_sec.update(bs)
    lectures = F(lectures); tech = F(tech); ueb = F(ueb); tests = F(tests)

    # ---- index of numbered items (first occurrence wins, skip "Wiederholung")
    index = {}
    for c, lst in lectures.items():
        for lec in lst:
            for b in lec['blocks']:
                if b['kind'] in BOX and b.get('nr'):
                    key = '%s:%s' % (c, b['nr'])
                    rep = 'Wiederholung' in (b.get('title') or '')
                    if key not in index or (index[key]['rep'] and not rep):
                        index[key] = {'lec': lec['id'], 'id': b['id'], 'label': b['label'], 'rep': rep, 'sec': block_sec.get(b['id'])}

    import plan
    sched = plan.build(lectures, ueb)

    # ---- search index (plain text, math as LaTeX source)
    import html as H
    SYM = {'in': '∈', 'notin': '∉', 'le': '≤', 'leq': '≤', 'ge': '≥', 'geq': '≥', 'to': '→', 'mapsto': '↦', 'neq': '≠', 'cdot': '·', 'infty': '∞',
           'varepsilon': 'ε', 'epsilon': 'ε', 'delta': 'δ', 'lambda': 'λ', 'mu': 'μ', 'varphi': 'φ', 'phi': 'φ', 'psi': 'ψ', 'alpha': 'α', 'beta': 'β', 'sigma': 'σ', 'pi': 'π',
           'subseteq': '⊆', 'subsetneq': '⊊', 'supseteq': '⊇', 'cup': '∪', 'cap': '∩', 'setminus': '∖', 'emptyset': '∅', 'times': '×', 'circ': '∘',
           'forall': '∀', 'exists': '∃', 'Rightarrow': '⇒', 'Leftarrow': '⇐', 'iff': '⇔', 'Leftrightarrow': '⇔', 'mid': '|', 'sum': 'Σ', 'prod': 'Π',
           'N': 'ℕ', 'Z': 'ℤ', 'Q': 'ℚ', 'R': 'ℝ', 'C': 'ℂ', 'K': 'K', 'F': '𝔽', 'langle': '⟨', 'rangle': '⟩', 'dots': '…', 'ldots': '…', 'cong': '≅', 'sim': '∼', 'sqrt': '√', 'pm': '±'}
    def plainmath(t):
        t = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'(\1)/(\2)', t)
        t = re.sub(r'\\([a-zA-Z]+)', lambda m: SYM.get(m.group(1), '' if m.group(1) in ('left', 'right', 'bigl', 'bigr', 'Bigl', 'Bigr', 'big', 'Big', 'quad', 'qquad', 'text', 'mathrm', 'operatorname', 'mathbb', 'mathcal', 'displaystyle', 'limits', 'begin', 'end', 'tfrac', 'dfrac', 'binom', 'overset', 'underbrace', 'underset', 'xrightarrow', 'tag') else m.group(1)), t)
        t = re.sub(r'\\[,;!: ]|[{}]|\\\\|&', ' ', t)
        return t.replace('\\', '')
    def plain(x):
        x = re.sub('\x00M(\\d+)\x00', lambda m: ' ' + plainmath(T.MATH[int(m.group(1))][0]) + ' ', x)
        x = re.sub('\x00F(\\d+)\x00', ' ', x)
        x = re.sub(r'<[^>]+>', ' ', x)
        return re.sub(r'\s+', ' ', H.unescape(x)).strip()
    search = []
    for c, lst in raw_lectures.items():
        for lec in lst:
            for b in lec['blocks']:
                if b['kind'] == 'heading':
                    continue
                search.append([lec['id'], b['id'], b.get('label') or {'beweis': 'Beweis', 'ergaenzung': 'Ergänzung', 'zsf': 'Zusammenfassung', 'luecke': 'Lücke', 'text': ''}.get(b['kind'], ''), b.get('nr', ''), plain(b.get('title', '')), plain(b['html'])[:600]])

    meta = {}
    os.makedirs(SITE + '/data/lec', exist_ok=True)
    for c, lst in lectures.items():
        meta[c] = []
        for lec in lst:
            items = [{'id': b['id'], 'kind': b['kind'], 'label': b.get('label', ''), 'nr': b.get('nr', ''), 'title': b.get('title', '')}
                     for b in lec['blocks'] if b['kind'] in BOX]
            heads = [{'id': b['id'], 'level': b['level'], 'html': b['html']} for b in lec['blocks'] if b['kind'] == 'heading']
            m = {k: v for k, v in lec.items() if k != 'blocks'}
            m['items'] = items; m['heads'] = heads
            m['nach'] = lec['id'] in NACH
            m['secs'] = list(dict.fromkeys(block_sec[b['id']] for b in lec['blocks']))
            meta[c].append(m)
            open('%s/data/lec/%s.js' % (SITE, lec['id']), 'w').write(
                'window.__lec(%s,%s);' % (json.dumps(lec['id']), json.dumps(lec['blocks'], ensure_ascii=False, separators=(',', ':'))))
    os.makedirs(SITE + '/data/nach', exist_ok=True)
    for lid, bl in NACH.items():
        open('%s/data/nach/%s.js' % (SITE, lid), 'w').write('window.__nach(%s,%s);' % (json.dumps(lid), json.dumps(bl, ensure_ascii=False, separators=(',', ':'))))
    data = {'built': datetime.datetime.now().strftime('%d.%m.%Y %H:%M'),
            'courses': {c: {k: v for k, v in m.items() if k != 'prefix'} for c, m in COURSES.items()},
            'lectures': meta, 'topics': topics, 'blockSec': block_sec, 'tech': tech, 'index': index, 'ueb': ueb, 'tests': tests, 'plan': sched, 'search': search}
    js = 'window.DATA=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';'
    open(SITE + '/data/core.js', 'w').write(js)
    tot = sum(os.path.getsize(f) for f in glob.glob(SITE + '/data/lec/*.js'))
    print('core.js', len(js) // 1024, 'KB; lectures', tot // 1024, 'KB;', len(T.MATH), 'formulas;', len(figsvg), 'figs')

if __name__ == '__main__':
    main()
