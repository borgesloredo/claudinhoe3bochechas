"""Ilustracoes geradas por codigo (PIL) nas cores da marca."""
import math, textwrap
from PIL import Image, ImageDraw, ImageFont
FD = '/usr/share/fonts/truetype/liberation/'
def F(sz, bold=False, mono=False):
    name = ('LiberationMono-' if mono else 'LiberationSans-') + ('Bold' if bold else 'Regular') + '.ttf'
    return ImageFont.truetype(FD + name, sz)
AZUL, VERDE, TEAL, ESC, CLARO, CINZA = '#1C75BC', '#2BA84A', '#2E9C9A', '#12344D', '#EAF3FA', '#5B6770'
PAL = [AZUL, VERDE, TEAL, '#3B6FB5', '#7BBF4A', '#178A6B']
W = 1600

def _wrap(d, text, font, maxw):
    out = []
    for para in text.split('\\n'):
        cur = ''
        for w in para.split():
            t = (cur + ' ' + w).strip()
            if d.textlength(t, font=font) <= maxw or not cur: cur = t
            else: out.append(cur); cur = w
        out.append(cur)
    return out

def _box(d, xy, fill, text, font, color='white', r=18, pad=18, align='center', title=None, tfont=None):
    x0, y0, x1, y1 = xy
    d.rounded_rectangle(xy, r, fill=fill)
    lines = []
    if title:
        lines += [(l, tfont) for l in _wrap(d, title, tfont, x1 - x0 - 2 * pad)]
    lines += [(l, font) for l in _wrap(d, text, font, x1 - x0 - 2 * pad)] if text else []
    hs = [f.size * 1.25 for _, f in lines]
    y = y0 + ((y1 - y0) - sum(hs)) / 2
    for (l, f), h in zip(lines, hs):
        w = d.textlength(l, font=f)
        x = x0 + ((x1 - x0) - w) / 2 if align == 'center' else x0 + pad
        d.text((x, y), l, font=f, fill=color); y += h

def _height(d, text, font, maxw, title=None, tfont=None):
    h = len(_wrap(d, text, font, maxw)) * font.size * 1.25 if text else 0
    if title: h += len(_wrap(d, title, tfont, maxw)) * tfont.size * 1.25
    return h

def _arrow(d, a, b, color=CINZA, w=6):
    d.line([a, b], fill=color, width=w)
    ang = math.atan2(b[1] - a[1], b[0] - a[0]); L = 22
    p1 = (b[0] - L * math.cos(ang - 0.45), b[1] - L * math.sin(ang - 0.45))
    p2 = (b[0] - L * math.cos(ang + 0.45), b[1] - L * math.sin(ang + 0.45))
    d.polygon([b, p1, p2], fill=color)

def _split(l):
    if ':' in l:
        a, b = l.split(':', 1); return a.strip(), b.strip()
    return l.strip(), ''

def _canvas(h):
    im = Image.new('RGB', (W, int(h)), 'white'); return im, ImageDraw.Draw(im)

def fluxo(lines):
    tmp = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    f, tf = F(30), F(34, True)
    items = [_split(l) for l in lines]
    bw = 1100; hs = [max(110, _height(tmp, b, f, bw - 40, a, tf) + 44) for a, b in items]
    gap = 56; H = sum(hs) + gap * (len(items) - 1) + 60
    im, d = _canvas(H); y = 30; x0 = (W - bw) // 2
    for i, ((a, b), h) in enumerate(zip(items, hs)):
        _box(d, (x0, y, x0 + bw, y + h), PAL[i % 2 * 1] if False else (AZUL if i % 2 == 0 else TEAL), b, f, title=a, tfont=tf)
        d.ellipse((x0 - 90, y + h / 2 - 34, x0 - 22, y + h / 2 + 34), fill=VERDE)
        n = str(i + 1); nf = F(34, True); d.text((x0 - 56 - d.textlength(n, font=nf) / 2, y + h / 2 - 21), n, font=nf, fill='white')
        if i < len(items) - 1: _arrow(d, (W // 2, y + h + 6), (W // 2, y + h + gap - 6))
        y += h + gap
    return im

def camadas(lines):
    tmp = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    f, tf = F(30), F(34, True); items = [_split(l) for l in lines]
    bw = 1300; hs = [max(120, _height(tmp, b, f, bw - 60, a, tf) + 44) for a, b in items]
    H = sum(hs) + 14 * (len(items) - 1) + 60; im, d = _canvas(H); y = 30
    cols = [AZUL, '#2C86B8', TEAL, '#2FA27A', VERDE, '#5DB548', '#178A6B']
    for i, ((a, b), h) in enumerate(zip(items, hs)):
        inset = 0
        _box(d, ((W - bw) // 2 + inset, y, (W + bw) // 2 - inset, y + h), cols[i % len(cols)], b, f, title=a, tfont=tf, r=10)
        y += h + 14
    return im

def ciclo(lines):
    items = [_split(l) for l in lines]; n = len(items)
    H = 1100; im, d = _canvas(H); cx, cy, R = W // 2, H // 2, 370
    bw, bh = 430, 190; f, tf = F(25), F(29, True); pts = []
    for i in range(n):
        ang = -math.pi / 2 + 2 * math.pi * i / n
        pts.append((cx + R * 1.35 * math.cos(ang), cy + R * math.sin(ang)))
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
        s = 0.5 * math.hypot(bw, bh) * 0.62 / L
        _arrow(d, (a[0] + dx * s * 1.2, a[1] + dy * s * 1.2), (b[0] - dx * s * 1.2, b[1] - dy * s * 1.2))
    for i, (a, b) in enumerate(items):
        x, y = pts[i]
        _box(d, (x - bw / 2, y - bh / 2, x + bw / 2, y + bh / 2), PAL[i % len(PAL)], b, f, title=a, tfont=tf)
    return im

def arvore(lines):
    f = F(30, mono=True); lh = 46; H = len(lines) * lh + 80; im, d = _canvas(H)
    d.rounded_rectangle((60, 20, W - 60, H - 20), 16, fill=CLARO, outline=AZUL, width=3)
    lv = [(len(l) - len(l.lstrip(' '))) // 2 for l in lines]
    for i, l in enumerate(lines):
        y = 44 + i * lh; x = 120 + lv[i] * 60
        txt = l.strip(); nome, desc = (txt.split('#', 1) + [''])[:2] if '#' in txt else (txt, '')
        if lv[i] > 0:
            d.line([(x - 40, y - lh + 30 if i else y), (x - 40, y + 18), (x - 8, y + 18)], fill=CINZA, width=3)
            j = i - 1
            while j >= 0 and lv[j] >= lv[i]:
                j -= 1
            if j >= 0: d.line([(x - 40, 44 + j * lh + 36), (x - 40, y + 18)], fill=CINZA, width=3)
        d.text((x, y), nome.strip(), font=F(30, True, True), fill=ESC)
        if desc.strip():
            d.text((x + d.textlength(nome.strip() + '  ', font=F(30, True, True)) + 10, y + 3), desc.strip(), font=F(26), fill=CINZA)
    return im

def terminal(lines):
    f = F(27, mono=True); lh = 40
    wrapped = []
    for l in lines:
        wrapped += textwrap.wrap(l, 88, subsequent_indent='    ', drop_whitespace=False) or ['']
    H = len(wrapped) * lh + 130; im, d = _canvas(H)
    d.rounded_rectangle((40, 10, W - 40, H - 10), 18, fill='#1E2A33')
    d.rounded_rectangle((40, 10, W - 40, 70), 18, fill='#33434F'); d.rectangle((40, 50, W - 40, 70), fill='#33434F')
    for k, c in enumerate(['#E5584F', '#E8B339', '#4CB05A']): d.ellipse((70 + k * 40, 28, 94 + k * 40, 52), fill=c)
    d.text((W // 2 - 60, 26), 'Terminal', font=F(24), fill='#C9D3DA')
    for i, l in enumerate(wrapped):
        col = '#7EE08A' if l.lstrip().startswith(('$', '#')) else '#E6EDF1'
        d.text((80, 92 + i * lh), l, font=f, fill=col)
    return im

def comparativo(lines):
    cols = []
    for l in lines:
        t, _, rest = l.partition('|'); cols.append((t.strip(), [x.strip() for x in rest.split(';') if x.strip()]))
    n = len(cols); gap = 30; cw = (W - 80 - gap * (n - 1)) // n
    tmp = ImageDraw.Draw(Image.new('RGB', (10, 10))); f = F(27); tf = F(31, True)
    hs = []
    for t, its in cols:
        h = 110 + sum(len(_wrap(tmp, i, f, cw - 80)) * 36 + 16 for i in its)
        hs.append(h)
    H = max(hs) + 80; im, d = _canvas(H)
    for k, (t, its) in enumerate(cols):
        x = 40 + k * (cw + gap); c = PAL[k % len(PAL)]
        d.rounded_rectangle((x, 30, x + cw, H - 30), 18, fill=CLARO, outline=c, width=4)
        d.rounded_rectangle((x, 30, x + cw, 120), 18, fill=c); d.rectangle((x, 90, x + cw, 120), fill=c)
        tl = _wrap(d, t, tf, cw - 30)
        ty = 75 - len(tl) * 19
        for l in tl:
            d.text((x + (cw - d.textlength(l, font=tf)) / 2, ty), l, font=tf, fill='white'); ty += 38
        y = 140
        for it in its:
            d.ellipse((x + 24, y + 10, x + 38, y + 24), fill=c)
            for l in _wrap(d, it, f, cw - 80):
                d.text((x + 54, y), l, font=f, fill=ESC); y += 36
            y += 16
    return im

def linha_tempo(lines):
    items = []
    for l in lines:
        a, _, b = l.partition('|'); items.append((a.strip(), b.strip()))
    tmp = ImageDraw.Draw(Image.new('RGB', (10, 10))); f = F(28); tf = F(34, True)
    hs = [max(96, len(_wrap(tmp, b, f, 1050)) * 36 + 36) for a, b in items]
    H = sum(hs) + 20 * len(items) + 60; im, d = _canvas(H); x = 330
    d.line([(x, 40), (x, H - 40)], fill=AZUL, width=8); y = 40
    for i, ((a, b), h) in enumerate(zip(items, hs)):
        cy = y + h / 2
        d.ellipse((x - 20, cy - 20, x + 20, cy + 20), fill=VERDE, outline='white', width=4)
        d.text((x - 50 - d.textlength(a, font=tf), cy - 21), a, font=tf, fill=AZUL)
        d.rounded_rectangle((x + 50, y, W - 60, y + h), 14, fill=CLARO)
        ty = y + (h - len(_wrap(d, b, f, 1050)) * 36) / 2
        for l in _wrap(d, b, f, 1050):
            d.text((x + 80, ty), l, font=f, fill=ESC); ty += 36
        y += h + 20
    return im

TIPOS = dict(fluxo=fluxo, camadas=camadas, ciclo=ciclo, arvore=arvore, terminal=terminal, comparativo=comparativo, linha_tempo=linha_tempo)

def render(tipo, lines, path):
    im = TIPOS[tipo](lines)
    im.save(path, 'PNG', optimize=True)
    return im.size

def capa(base, out, numero, nome, horas):
    im = Image.open(base).convert('RGB'); d = ImageDraw.Draw(im)
    x, y = 690, 1640
    d.line([(x, y), (1340, y)], fill='white', width=3)
    d.text((x, y + 30), 'MÓDULO %d' % numero, font=F(54, True), fill='white')
    yy = y + 105
    for l in _wrap(d, nome, F(44, True), 660)[:3]:
        d.text((x, yy), l, font=F(44, True), fill='white'); yy += 55
    d.text((x, y + 285), 'Carga horária: %d horas' % horas, font=F(38), fill='white')
    im.save(out, 'JPEG', quality=93)
