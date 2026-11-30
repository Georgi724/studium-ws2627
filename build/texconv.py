"""Minimal LaTeX -> HTML converter for the lecture-script sources.

Math is NOT rendered here: it is replaced by placeholders \x00Mn\x00 and the
(latex, display) pairs are collected in MATH; render_math() runs KaTeX via node
in one batch afterwards and fill_math() substitutes the rendered HTML.
"""
import re, json, subprocess, html, os

MATH = []          # list of (latex, display)
UNKNOWN = {}       # unknown text-mode commands -> count
FIGS = []          # list of tikz sources (center bodies)

def grab(s, i, open_='{', close='}'):
    """s[i] == open_. Return (content, index after closing brace)."""
    assert s[i] == open_, (s[i:i+40])
    depth = 0
    j = i
    while j < len(s):
        c = s[j]
        if c == '\\':
            j += 2
            continue
        if c == open_:
            depth += 1
        elif c == close:
            depth -= 1
            if depth == 0:
                return s[i+1:j], j+1
        j += 1
    raise ValueError('unbalanced: ' + s[i:i+80])

def skipws(s, i):
    while i < len(s) and s[i] in ' \t':
        i += 1
    return i

def find_env_end(s, env, start):
    """start = index right after \\begin{env}... header. Return (body_end, after_end)."""
    b = '\\begin{%s}' % env
    e = '\\end{%s}' % env
    depth = 1
    i = start
    while True:
        nb = s.find(b, i)
        ne = s.find(e, i)
        if ne < 0:
            raise ValueError('no end for ' + env)
        if 0 <= nb < ne:
            depth += 1
            i = nb + len(b)
        else:
            depth -= 1
            if depth == 0:
                return ne, ne + len(e)
            i = ne + len(e)

# ---------------------------------------------------------------- math
def fix_math(m):
    m = re.sub(r'\\Zn\[([^\]]*)\]', r'\\mathbb{Z}/\1\\mathbb{Z}', m)
    m = re.sub(r'\\Zn(?![a-zA-Z])', r'\\mathbb{Z}/n\\mathbb{Z}', m)
    m = m.replace('\\nopagebreak', '')
    return m

def put_math(latex, display):
    MATH.append((fix_math(latex.strip()), display))
    return '\x00M%d\x00' % (len(MATH) - 1)

def extract_math(s):
    # display environments first
    def envrep(mo):
        env, body = mo.group(1), mo.group(2)
        if env.startswith('align'):
            return put_math('\\begin{aligned}' + body + '\\end{aligned}', True)
        if env.startswith('equation'):
            return put_math(body, True)
        if env.startswith('gather'):
            return put_math('\\begin{gathered}' + body + '\\end{gathered}', True)
        return put_math(body, True)
    s = re.sub(r'\\begin\{(align\*?|equation\*?|gather\*?)\}(.*?)\\end\{\1\}', envrep, s, flags=re.S)
    s = re.sub(r'\\\[(.*?)\\\]', lambda m: put_math(m.group(1), True), s, flags=re.S)
    s = re.sub(r'\$\$(.*?)\$\$', lambda m: put_math(m.group(1), True), s, flags=re.S)
    s = re.sub(r'\\\((.*?)\\\)', lambda m: put_math(m.group(1), False), s, flags=re.S)
    # inline $...$ (skip \$)
    out, i, n = [], 0, len(s)
    while i < n:
        c = s[i]
        if c == '\\' and i + 1 < n:
            out.append(s[i:i+2]); i += 2; continue
        if c == '$':
            j = i + 1
            while j < n:
                if s[j] == '\\':
                    j += 2; continue
                if s[j] == '$':
                    break
                j += 1
            out.append(put_math(s[i+1:j], False))
            i = j + 1
            continue
        out.append(c); i += 1
    return ''.join(out)

# ---------------------------------------------------------------- lists etc
def label_for(pattern, k):
    def alph(k): return 'abcdefghijklmnopqrstuvwxyz'[k-1]
    def roman(k):
        vals = [(10,'x'),(9,'ix'),(5,'v'),(4,'iv'),(1,'i')]; r=''
        for v,sym in vals:
            while k>=v: r+=sym; k-=v
        return r
    p = pattern
    p = p.replace('\\arabic*', str(k)).replace('\\alph*', alph(k)).replace('\\roman*', roman(k)).replace('\\Alph*', alph(k).upper())
    p = p.replace('\\textbf', '').replace('{', '').replace('}', '')
    return p

def conv_list(body, kind, opts):
    pattern = None
    m = re.search(r'label=([^,\]]+(?:\{[^}]*\})?[^,\]]*)', opts or '')
    if m:
        pattern = m.group(1).strip()
    elif kind == 'enumerate':
        pattern = '\\arabic*.'
    # split items at top level
    items = []
    i = 0
    depth_env = 0
    cur = None
    pos = 0
    toks = re.finditer(r'\\begin\{(enumerate|itemize)\}|\\end\{(enumerate|itemize)\}|\\item(?![a-zA-Z])', body)
    starts = []
    for t in toks:
        if t.group(1):
            depth_env += 1
        elif t.group(2):
            depth_env -= 1
        elif depth_env == 0:
            starts.append(t.start())
    if not starts:
        return conv_text(body)
    pre = body[:starts[0]]
    for a, b in zip(starts, starts[1:] + [len(body)]):
        items.append(body[a+5:b])
    out = []
    k = 0
    cls = 'enum' if kind == 'enumerate' else 'itemz'
    out.append('<ul class="%s">' % cls)
    for it in items:
        it = it.lstrip()
        custom = None
        if it.startswith('['):
            custom, e = grab(it, 0, '[', ']')
            it = it[e:]
        k += 1
        if custom is not None:
            lab = conv_inline(custom)
        elif kind == 'enumerate':
            lab = html.escape(label_for(pattern, k))
        else:
            lab = '•'
        if custom == '':
            out.append('<li class="nolab">%s</li>' % conv_text(it))
        else:
            out.append('<li><span class="lab">%s</span><div class="li-body">%s</div></li>' % (lab, conv_text(it)))
    out.append('</ul>')
    return conv_text(pre) + ''.join(out)

def conv_tabular(body):
    rows = [r for r in re.split(r'\\\\', body) if r.strip()]
    out = ['<div class="tbl"><table>']
    for r in rows:
        r = r.replace('\\hline', '')
        if not r.strip():
            continue
        cells = r.split('&')
        out.append('<tr>' + ''.join('<td>%s</td>' % conv_inline(c) for c in cells) + '</tr>')
    out.append('</table></div>')
    return ''.join(out)

# ---------------------------------------------------------------- text
CMD_WRAP = {
    'textbf': ('<b>', '</b>'), 'textit': ('<i>', '</i>'), 'emph': ('<em>', '</em>'),
    'underline': ('<u>', '</u>'), 'textsl': ('<i>', '</i>'), 'texttt': ('<code>', '</code>'),
    'textsuperscript': ('<sup>', '</sup>'), 'textsubscript': ('<sub>', '</sub>'),
    'mbox': ('', ''), 'fbox': ('<span class="fbox">', '</span>'), 'text': ('', ''),
    'textrm': ('', ''), 'textup': ('', ''), 'textnormal': ('', ''),
    'unsicher': ('<span class="unsicher" title="unsicher gelesen">', '<sup>[?]</sup></span>'),
    'underbar': ('<u>', '</u>'), 'textcircled': ('<span class="circ">', '</span>'),
}
DROP_ARG = {'hspace', 'vspace', 'label', 'setcounter', 'addtocounter', 'phantom', 'vphantom', 'hspace*', 'vspace*'}
DROP = {'noindent', 'medskip', 'smallskip', 'bigskip', 'clearpage', 'newpage', 'nopagebreak',
        'centering', 'small', 'footnotesize', 'scriptsize', 'large', 'Large', 'normalsize',
        'hfill', 'vfill', 'par', 'raggedright', 'itshape', 'bfseries', 'relax', 'linebreak', 'pagebreak', 'protect', 'tiny'}
SIMPLE = {'dots': '…', 'ldots': '…', 'checkmark': '✓', 'quad': '\u2003', 'qquad': '\u2003\u2003',
          'S': '§', 'ss': 'ß', 'glqq': '„', 'grqq': '“', 'LaTeX': 'LaTeX', 'textbackslash': '\\',
          'square': '□', 'enspace': '\u2002', 'textendash': '–', 'textemdash': '—', 'times': '×',
          'Rightarrow': '⇒', 'rightsquigarrow': '⇝', 'ast': '∗'}

def conv_inline(s):
    """convert a text fragment (math already extracted) into inline html."""
    out = []
    i, n = 0, len(s)
    while i < n:
        c = s[i]
        if c == '\\':
            m = re.match(r'\\([a-zA-Z]+\*?)', s[i:])
            if not m:
                nxt = s[i+1] if i + 1 < n else ''
                if nxt == '\\':
                    j = i + 2
                    if j < n and s[j] == '[':
                        _, j = grab(s, j, '[', ']')
                    out.append('<br>'); i = j; continue
                if nxt == ',':
                    out.append('\u2009'); i += 2; continue
                if nxt in ' ':
                    out.append(' '); i += 2; continue
                if nxt in '&%$#_{}':
                    out.append(html.escape(nxt)); i += 2; continue
                if nxt == '-':
                    i += 2; continue
                if nxt in ';:!':
                    out.append(' '); i += 2; continue
                out.append(html.escape(nxt)); i += 2; continue
            name = m.group(1)
            j = i + len(m.group(0))
            if name in CMD_WRAP:
                j = skipws(s, j)
                if j < n and s[j] == '{':
                    arg, j = grab(s, j)
                    a, b = CMD_WRAP[name]
                    out.append(a + conv_inline(arg) + b)
                else:
                    pass
                i = j; continue
            if name == 'textcolor':
                col, j = grab(s, skipws(s, j))
                arg, j = grab(s, skipws(s, j))
                cls = 'gray' if 'gray' in col else 'col'
                out.append('<span class="%s">%s</span>' % (cls, conv_inline(arg)))
                i = j; continue
            if name in DROP_ARG:
                j = skipws(s, j)
                if j < n and s[j] == '{':
                    _, j = grab(s, j)
                i = j; continue
            if name in DROP:
                i = j
                if name == 'par':
                    out.append('\n\n')
                continue
            if name in SIMPLE:
                out.append(SIMPLE[name]); i = j
                if j < n and s[j] == '{' and j + 1 < n and s[j+1] == '}':
                    i = j + 2
                continue
            if name == 'luecke':
                arg, j = grab(s, skipws(s, j))
                out.append('<div class="luecke"><b>Lücke:</b> %s</div>' % conv_text(arg))
                i = j; continue
            if name == 'quelle':
                arg, j = grab(s, skipws(s, j))
                i = j; continue
            if name in ('section*', 'subsection*', 'subsubsection*', 'paragraph*', 'section', 'subsection'):
                arg, j = grab(s, skipws(s, j))
                tag = {'section': 'h2', 'subsection': 'h3'}.get(name.rstrip('*'), 'h4')
                out.append('<%s class="sec">%s</%s>' % (tag, conv_inline(arg), tag))
                i = j; continue
            if name == 'item':
                i = j; continue
            UNKNOWN[name] = UNKNOWN.get(name, 0) + 1
            if name in ('begin','end'): print('UNK', repr(s[i:i+60]))
            i = j
            continue
        if c == '{' or c == '}':
            i += 1; continue
        if c == '~':
            out.append('\u00a0'); i += 1; continue
        if c == '-' and s.startswith('---', i):
            out.append('—'); i += 3; continue
        if c == '-' and s.startswith('--', i):
            out.append('–'); i += 2; continue
        if c == '`' and s.startswith('``', i):
            out.append('“'); i += 2; continue
        if c == "'" and s.startswith("''", i):
            out.append('”'); i += 2; continue
        if c == '%':
            k = s.find('\n', i)
            i = n if k < 0 else k + 1
            continue
        out.append(html.escape(c, quote=False))
        i += 1
    return ''.join(out)

ENV_RE = re.compile(r'\\begin\{(enumerate|itemize|center|tabular|flushleft|minipage|description|tikzpicture|zsf|ergaenzung)\}')

def conv_text(s):
    """block-level conversion: handles nested environments, paragraphs."""
    parts = []
    i = 0
    while True:
        m = ENV_RE.search(s, i)
        if not m:
            parts.append(('t', s[i:])); break
        parts.append(('t', s[i:m.start()]))
        env = m.group(1)
        j = m.end()
        opts = ''
        j2 = skipws(s, j)
        if j2 < len(s) and s[j2] == '[':
            opts, j = grab(s, j2, '[', ']')
        if env in ('tabular', 'minipage'):
            j2 = skipws(s, j)
            if j2 < len(s) and s[j2] == '{':
                _, j = grab(s, j2)
        be, after = find_env_end(s, env, j)
        body = s[j:be]
        if env in ('enumerate', 'itemize', 'description'):
            parts.append(('h', conv_list(body, 'itemize' if env == 'itemize' else 'enumerate', opts)))
        elif env == 'tabular':
            parts.append(('h', conv_tabular(body)))
        elif env == 'tikzpicture':
            FIGS.append('\\begin{tikzpicture}' + ('[' + opts + ']' if opts else '') + body + '\\end{tikzpicture}')
            parts.append(('h', '\x00F%d\x00' % (len(FIGS) - 1)))
        elif env in ('zsf', 'ergaenzung'):
            lab = 'Aus der Zusammenfassung' if env == 'zsf' else 'Ergänzung'
            parts.append(('h', '<div class="inl-%s"><div class="inl-lab">%s</div>%s</div>' % (env, lab, conv_text(body))))
        elif env == 'center':
            parts.append(('h', '<div class="center">%s</div>' % conv_text(body)))
        else:
            parts.append(('h', conv_text(body)))
        i = after
    out = []
    for kind, txt in parts:
        if kind == 'h':
            out.append(txt)
        else:
            out.append(conv_inline(txt))
    res = ''.join(out)
    # paragraphs
    paras = [p.strip() for p in re.split(r'\n\s*\n', res)]
    paras = [p for p in paras if p and p not in ('<br>',)]
    def wrap(p):
        p = re.sub(r'^(<br>\s*)+|(\s*<br>)+$', '', p)
        if re.match(r'^<(ul|div|h\d|table)', p) and re.search(r'</(ul|div|h\d|table)>$', p):
            return p
        return '<p>%s</p>' % p
    return '\n'.join(wrap(p) for p in paras)

TIKZ_RE = re.compile(r'\\begin\{tikzpicture\}(\[[^\]]*\])?(.*?)\\end\{tikzpicture\}', re.S)

def pull_tikz(s):
    def rep(m):
        FIGS.append(m.group(0))
        return '\x00F%d\x00' % (len(FIGS) - 1)
    return TIKZ_RE.sub(rep, s)

def tex2html(s):
    """full conversion of a TeX fragment (with math)."""
    return conv_text(extract_math(pull_tikz(s)))

# ---------------------------------------------------------------- render
def render_math(macros, workdir):
    inp = os.path.join(workdir, 'math_in.json')
    outp = os.path.join(workdir, 'math_out.json')
    json.dump({'items': MATH, 'macros': macros}, open(inp, 'w'))
    js = r"""
const katex=require('katex');const fs=require('fs');
const d=JSON.parse(fs.readFileSync(process.argv[2]));const errs=[];
const out=d.items.map(([t,disp],k)=>{try{return katex.renderToString(t,{displayMode:disp,throwOnError:true,macros:{...d.macros},strict:false,trust:false})}
catch(e){errs.push([k,t.slice(0,120),String(e.message).slice(0,160)]);return katex.renderToString(t,{displayMode:disp,throwOnError:false,macros:{...d.macros},strict:false})}});
fs.writeFileSync(process.argv[3],JSON.stringify({out,errs}));"""
    open(os.path.join(workdir, 'render.js'), 'w').write(js)
    subprocess.run(['node', os.path.join(workdir, 'render.js'), inp, outp], check=True, cwd=workdir)
    r = json.load(open(outp))
    return r['out'], r['errs']

def fill(s, rendered, figs):
    s = re.sub('\x00M(\\d+)\x00', lambda m: rendered[int(m.group(1))], s)
    s = re.sub('\x00F(\\d+)\x00', lambda m: figs[int(m.group(1))], s)
    return s
