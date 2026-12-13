"""EiP-Bereich: build/eip.md -> site/data/eip.js (window.EIP = [{id,title,tag,html}])."""
import json, re, markdown, os

def build(root):
    src = open(os.path.join(root, 'build', 'eip.md'), encoding='utf-8').read()
    src = re.sub(r'<!--.*?-->', '', src, flags=re.S)
    parts = re.split(r'^## (.+)$', src, flags=re.M)
    out = []
    for i in range(1, len(parts), 2):
        sid, title, tag = [x.strip() for x in parts[i].split('|')]
        md = markdown.Markdown(extensions=['fenced_code', 'tables', 'md_in_html', 'codehilite'],
                               extension_configs={'codehilite': {'guess_lang': False, 'css_class': 'hl'}})
        html = md.convert(parts[i + 1])
        out.append({'id': sid, 'title': title, 'tag': tag, 'html': html})
    with open(os.path.join(root, 'site', 'data', 'eip.js'), 'w', encoding='utf-8') as f:
        f.write('window.EIP=' + json.dumps(out, ensure_ascii=False) + ';')
    return len(out)

if __name__ == '__main__':
    print(build(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
