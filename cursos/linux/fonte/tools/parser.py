"""Parser do formato de conteudo (Markdown restrito) -> lista de blocos."""
import re

BOX = {'saiba': 'SAIBA MAIS', 'atencao': 'ATENÇÃO', 'exemplo': 'EXEMPLO PRÁTICO'}
FIG_TIPOS = {'fluxo', 'ciclo', 'camadas', 'arvore', 'terminal', 'comparativo', 'linha_tempo'}

def _attrs(s):
    d = {}
    for part in s.split('|'):
        part = part.strip()
        if '=' in part:
            k, v = part.split('=', 1)
            d[k.strip()] = v.strip()
        elif part:
            d.setdefault('titulo', part)
    return d

def _table(lines):
    rows = []
    for l in lines:
        l = l.strip()
        if not l.startswith('|'):
            continue
        cells = [c.strip() for c in l.strip('|').split('|')]
        if all(re.fullmatch(r':?-{2,}:?', c) for c in cells):
            continue
        rows.append(cells)
    return rows

def parse(text):
    lines = text.replace('\r', '').split('\n')
    blocks, i, n = [], 0, len(lines)
    para = []
    def flush():
        if para:
            blocks.append({'t': 'p', 'text': ' '.join(x.strip() for x in para)})
            para.clear()
    while i < n:
        l = lines[i]
        s = l.strip()
        if not s:
            flush(); i += 1; continue
        m = re.match(r'^(#{1,3})\s+(.*)$', s)
        if m:
            flush(); blocks.append({'t': 'h%d' % len(m.group(1)), 'text': m.group(2).strip()}); i += 1; continue
        if s.startswith('```'):
            flush(); i += 1; buf = []
            while i < n and not lines[i].strip().startswith('```'):
                buf.append(lines[i]); i += 1
            i += 1
            blocks.append({'t': 'code', 'lines': buf}); continue
        if s.startswith(':::'):
            flush()
            head = s[3:].strip()
            kind = head.split()[0] if head else ''
            rest = head[len(kind):].strip()
            i += 1; buf = []
            while i < n and lines[i].strip() != ':::':
                buf.append(lines[i]); i += 1
            i += 1
            if kind in BOX:
                blocks.append({'t': 'box', 'kind': kind, 'titulo': rest, 'blocks': parse('\n'.join(buf))})
            elif kind == 'figura':
                a = _attrs(rest)
                blocks.append({'t': 'fig', 'attrs': a, 'lines': [b for b in buf if b.strip()]})
            elif kind in ('quadro', 'tabela'):
                a = _attrs(rest)
                blocks.append({'t': kind, 'attrs': a, 'rows': _table(buf)})
            else:
                blocks.append({'t': 'erro', 'text': 'bloco desconhecido: ' + head})
            continue
        if s.startswith('>'):
            flush(); buf = []
            while i < n and lines[i].strip().startswith('>'):
                buf.append(lines[i].strip()[1:].strip()); i += 1
            blocks.append({'t': 'quote', 'text': ' '.join(buf)}); continue
        if re.match(r'^[-*]\s+', s):
            flush(); items = []
            while i < n and re.match(r'^\s*[-*]\s+', lines[i]):
                item = re.sub(r'^\s*[-*]\s+', '', lines[i]).strip(); i += 1
                while i < n and lines[i].startswith('  ') and lines[i].strip() and not re.match(r'^\s*[-*]\s+', lines[i]):
                    item += ' ' + lines[i].strip(); i += 1
                items.append(item)
            blocks.append({'t': 'ul', 'items': items}); continue
        if re.match(r'^\d+[.)]\s+', s):
            flush(); items = []
            while i < n and re.match(r'^\s*\d+[.)]\s+', lines[i]):
                item = re.sub(r'^\s*\d+[.)]\s+', '', lines[i]).strip(); i += 1
                while i < n and lines[i].startswith('  ') and lines[i].strip() and not re.match(r'^\s*\d+[.)]\s+', lines[i]):
                    item += ' ' + lines[i].strip(); i += 1
                items.append(item)
            blocks.append({'t': 'ol', 'items': items}); continue
        if re.match(r'^[a-e]\)\s+', s):
            flush(); blocks.append({'t': 'alt', 'text': s}); i += 1; continue
        if s.startswith('|'):
            flush(); buf = []
            while i < n and lines[i].strip().startswith('|'):
                buf.append(lines[i]); i += 1
            blocks.append({'t': 'quadro', 'attrs': {}, 'rows': _table(buf)}); continue
        para.append(l); i += 1
    flush()
    return blocks

CITE = re.compile(r'\[@(!?)([^\]]+)\]')

def cite_keys(text):
    keys = []
    for m in CITE.finditer(text):
        body = m.group(2).split('|')[0]
        for k in re.split(r'[\s,;]+', body):
            k = k.strip().lstrip('@')
            if k:
                keys.append(k)
    return keys

def walk_text(blocks):
    for b in blocks:
        if 'text' in b: yield b['text']
        for it in b.get('items', []): yield it
        for r in b.get('rows', []):
            for c in r: yield c
        if b['t'] == 'fig':
            yield b['attrs'].get('fonte', '') and '[@%s]' % b['attrs']['fonte'].lstrip('@')
        if b['t'] in ('quadro', 'tabela') and b['attrs'].get('fonte'):
            yield '[@%s]' % b['attrs']['fonte'].lstrip('@')
        if 'blocks' in b:
            yield from walk_text(b['blocks'])

def words(blocks):
    n = 0
    for t in walk_text(blocks):
        if t: n += len(re.findall(r'\w+', t))
    for b in blocks:
        if b['t'] == 'code': n += sum(len(x.split()) for x in b['lines'])
        if b['t'] == 'fig': n += sum(len(x.split()) for x in b['lines'])
    return n
