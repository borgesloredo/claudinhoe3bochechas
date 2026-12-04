"""Gerador de figuras das apostilas de Libras (fichas de sinais, mãos, esquemas)."""
import os, hashlib, json, math, textwrap
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
MAOS = os.path.join(AQUI, '..', 'img', 'maos')
SAIDA = os.path.join(AQUI, '..', 'img', 'figuras')
os.makedirs(SAIDA, exist_ok=True)
FB = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
FI = '/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf'
AZUL = (23, 92, 153); VERDE = (38, 150, 78); CINZA = (90, 90, 90); LARANJA = (232, 120, 20)
CLARO = (236, 244, 250); PELE = (240, 208, 180); VERM = (200, 30, 30)
W = 1200  # largura padrão (equivale a 16 cm na página)


def fonte(tam, estilo='r'):
    return ImageFont.truetype({'r': FR, 'b': FB, 'i': FI}[estilo], tam)


def quebra(d, texto, f, largura):
    linhas = []
    for par in str(texto).split('\n'):
        atual = ''
        for p in par.split():
            t = (atual + ' ' + p).strip()
            if d.textlength(t, font=f) <= largura or not atual:
                atual = t
            else:
                linhas.append(atual); atual = p
        linhas.append(atual)
    return linhas


def salvar(im, chave):
    nome = hashlib.md5(chave.encode()).hexdigest()[:16] + '.jpg'
    cam = os.path.join(SAIDA, nome)
    im.convert('RGB').save(cam, quality=90, optimize=True)
    return cam


ALIAS = {'J': 'I', 'Z': '1', 'Ç': 'C', '5A': '5'}


def mao(cod, tam):
    c = ALIAS.get(cod, cod)
    cam = os.path.join(MAOS, c + '.png')
    if not os.path.exists(cam):
        return None
    return Image.open(cam).convert('RGB').resize((tam, tam), Image.LANCZOS)


NOME_CM = {'PLANA': 'mão plana', 'GARRA': 'mão em garra', 'PINCA': 'pinça', 'BICO': 'bico',
           'MEDIO': 'dedo médio flexionado', '5': 'mão aberta (5)', '1': 'indicador (1)'}


def rotulo_cm(c):
    return NOME_CM.get(c, c)


# ---------------------------------------------------------------- setas
def seta(d, p0, p1, cor=LARANJA, esp=6, cab=16):
    d.line([p0, p1], fill=cor, width=esp)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    a1, a2 = ang + math.radians(152), ang - math.radians(152)
    d.polygon([p1, (p1[0] + cab * math.cos(a1), p1[1] + cab * math.sin(a1)),
               (p1[0] + cab * math.cos(a2), p1[1] + cab * math.sin(a2))], fill=cor)


def curva(d, pts, cor=LARANJA, esp=6, cabeca=True):
    d.line(pts, fill=cor, width=esp, joint='curve')
    if cabeca:
        seta(d, pts[-2], pts[-1], cor, esp, 16)


MOV_TXT = {'sem': 'sem movimento (mão parada)', 'frente': 'para a frente', 'tras': 'em direção ao corpo',
           'cima': 'para cima', 'baixo': 'para baixo', 'lado': 'para o lado', 'circular': 'circular',
           'tremor': 'balanço curto e repetido', 'toque': 'um toque', 'toque-duplo': 'dois toques',
           'arco': 'em arco', 'ziguezague': 'em zigue-zague', 'abrir': 'a mão se abre', 'fechar': 'a mão se fecha',
           'girar': 'giro do punho', 'alternado': 'mãos alternadas', 'espiral': 'em espiral'}


def icone_mov(d, mov, x, y, s=64):
    """Desenha o ícone do movimento numa caixa s x s com canto em (x,y)."""
    cx, cy = x + s / 2, y + s / 2; r = s * 0.36
    if mov == 'sem':
        d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=LARANJA)
    elif mov == 'frente':
        seta(d, (x + 8, y + 12), (x + s - 8, y + s - 10))
    elif mov == 'tras':
        seta(d, (x + s - 8, y + s - 10), (x + 8, y + 12))
    elif mov == 'cima':
        seta(d, (cx, y + s - 6), (cx, y + 6))
    elif mov == 'baixo':
        seta(d, (cx, y + 6), (cx, y + s - 6))
    elif mov == 'lado':
        seta(d, (x + 6, cy), (x + s - 6, cy)); seta(d, (x + s - 14, cy), (x + 6, cy))
    elif mov in ('circular', 'espiral'):
        n = 26; vol = 1.75 if mov == 'espiral' else 0.86
        pts = [(cx + (r * (0.35 + 0.65 * i / n) if mov == 'espiral' else r) * math.cos(-math.pi / 2 + 2 * math.pi * vol * i / n),
                cy + (r * (0.35 + 0.65 * i / n) if mov == 'espiral' else r) * math.sin(-math.pi / 2 + 2 * math.pi * vol * i / n)) for i in range(n + 1)]
        curva(d, pts)
    elif mov == 'tremor':
        for k in (-1, 0, 1):
            pts = [(x + 10 + i * (s - 20) / 12, cy + k * 16 + 6 * math.sin(i * math.pi / 2)) for i in range(13)]
            d.line(pts, fill=LARANJA, width=5)
    elif mov in ('toque', 'toque-duplo'):
        for k in ([0] if mov == 'toque' else [-14, 14]):
            d.ellipse((cx + k - 9, cy - 9, cx + k + 9, cy + 9), fill=LARANJA)
            for a in range(0, 360, 45):
                d.line([(cx + k + 13 * math.cos(math.radians(a)), cy + 13 * math.sin(math.radians(a))),
                        (cx + k + 20 * math.cos(math.radians(a)), cy + 20 * math.sin(math.radians(a)))], fill=LARANJA, width=3)
    elif mov == 'arco':
        pts = [(x + 8 + i * (s - 16) / 14, y + s - 12 - (s - 26) * math.sin(math.pi * i / 14)) for i in range(15)]
        curva(d, pts)
    elif mov == 'ziguezague':
        pts = [(x + 8, y + 10), (x + s - 10, y + 10), (x + 10, y + s - 12), (x + s - 8, y + s - 12)]
        curva(d, pts)
    elif mov == 'abrir':
        for a in (-140, -90, -40, 40, 90, 140):
            seta(d, (cx + 8 * math.cos(math.radians(a)), cy + 8 * math.sin(math.radians(a))),
                 (cx + r * 1.2 * math.cos(math.radians(a)), cy + r * 1.2 * math.sin(math.radians(a))), esp=4, cab=10)
    elif mov == 'fechar':
        for a in (-140, -90, -40, 40, 90, 140):
            seta(d, (cx + r * 1.25 * math.cos(math.radians(a)), cy + r * 1.25 * math.sin(math.radians(a))),
                 (cx + 9 * math.cos(math.radians(a)), cy + 9 * math.sin(math.radians(a))), esp=4, cab=10)
    elif mov == 'girar':
        pts = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(200, 341, 10)]
        curva(d, pts)
        pts = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(20, 161, 10)]
        curva(d, pts)
    elif mov == 'alternado':
        seta(d, (cx - 14, y + s - 8), (cx - 14, y + 8)); seta(d, (cx + 14, y + 8), (cx + 14, y + s - 8))
    else:
        d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=LARANJA)


# ---------------------------------------------------------------- busto
LOCAIS = {  # coordenadas relativas (0-1) no painel do busto
    'cabeca': (0.5, 0.045, 'topo da cabeça'), 'testa': (0.5, 0.14, 'testa'), 'tempora': (0.365, 0.17, 'têmpora'),
    'olho': (0.435, 0.2, 'olho'), 'nariz': (0.5, 0.25, 'nariz'), 'bochecha': (0.4, 0.28, 'bochecha'),
    'orelha': (0.33, 0.22, 'orelha'), 'boca': (0.5, 0.315, 'boca'), 'queixo': (0.5, 0.375, 'queixo'),
    'pescoco': (0.5, 0.45, 'pescoço'), 'ombro': (0.24, 0.55, 'ombro'), 'peito': (0.5, 0.66, 'peito'),
    'barriga': (0.5, 0.84, 'barriga'), 'cintura': (0.5, 0.95, 'cintura'), 'braco': (0.13, 0.72, 'braço'),
    'antebraco': (0.2, 0.9, 'antebraço'), 'mao': (0.72, 0.86, 'mão de apoio'),
    'neutro': (0.5, 0.74, 'espaço neutro'),
}


def busto(larg, alt, local=None, todos=False):
    im = Image.new('RGB', (larg, alt), 'white'); d = ImageDraw.Draw(im)
    X = lambda v: v * larg; Y = lambda v: v * alt
    contorno = (70, 90, 110); corpo = (214, 226, 238)
    # tronco e ombros
    d.polygon([(X(0.06), Y(1.0)), (X(0.08), Y(0.6)), (X(0.2), Y(0.5)), (X(0.42), Y(0.47)), (X(0.58), Y(0.47)),
               (X(0.8), Y(0.5)), (X(0.92), Y(0.6)), (X(0.94), Y(1.0))], fill=corpo, outline=contorno)
    d.line([(X(0.2), Y(0.7)), (X(0.2), Y(1.0))], fill=contorno, width=2)
    d.line([(X(0.8), Y(0.7)), (X(0.8), Y(1.0))], fill=contorno, width=2)
    # pescoço
    d.rectangle((X(0.43), Y(0.38), X(0.57), Y(0.49)), fill=PELE, outline=contorno)
    # orelhas e cabeça
    d.ellipse((X(0.3), Y(0.17), X(0.36), Y(0.27)), fill=PELE, outline=contorno)
    d.ellipse((X(0.64), Y(0.17), X(0.7), Y(0.27)), fill=PELE, outline=contorno)
    d.ellipse((X(0.34), Y(0.03), X(0.66), Y(0.41)), fill=PELE, outline=contorno, width=2)
    # cabelo
    d.chord((X(0.34), Y(0.03), X(0.66), Y(0.165)), 180, 360, fill=(95, 70, 55))
    # rosto
    for ex in (0.435, 0.565):
        d.ellipse((X(ex) - 5, Y(0.2) - 4, X(ex) + 5, Y(0.2) + 4), fill=(50, 50, 50))
    d.line([(X(0.5), Y(0.215)), (X(0.49), Y(0.265)), (X(0.51), Y(0.265))], fill=contorno, width=2)
    d.arc((X(0.45), Y(0.28), X(0.55), Y(0.335)), 20, 160, fill=(150, 60, 60), width=3)
    # mão de apoio (silhueta)
    d.rounded_rectangle((X(0.62), Y(0.82), X(0.84), Y(0.9)), 10, fill=PELE, outline=contorno)
    # espaço neutro
    d.rounded_rectangle((X(0.3), Y(0.6), X(0.7), Y(0.88)), 12, outline=(150, 170, 190), width=1)
    if todos:
        f = fonte(max(15, int(larg * 0.034)), 'b')
        for k, (x, y, nome) in LOCAIS.items():
            d.ellipse((X(x) - 8, Y(y) - 8, X(x) + 8, Y(y) + 8), fill=LARANJA)
        return im
    if local in LOCAIS:
        x, y, _ = LOCAIS[local]; r = larg * (0.2 if local == 'neutro' else 0.085)
        ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
        do.ellipse((X(x) - r, Y(y) - r * (0.62 if local == 'neutro' else 1), X(x) + r, Y(y) + r * (0.62 if local == 'neutro' else 1)),
                   fill=(232, 120, 20, 105), outline=(200, 80, 0, 255), width=4)
        im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
    return im


# ---------------------------------------------------------------- fichas
def ficha(s, larg=W, alt=372):
    im = Image.new('RGB', (larg, alt), 'white'); d = ImageDraw.Draw(im)
    d.rounded_rectangle((3, 3, larg - 4, alt - 4), 16, outline=AZUL, width=3)
    # faixa do título
    d.rounded_rectangle((3, 3, larg - 4, 52), 16, fill=AZUL); d.rectangle((3, 30, larg - 4, 52), fill=AZUL)
    d.text((22, 28), str(s.get('sinal', '')).upper(), font=fonte(28, 'b'), fill='white', anchor='lm')
    if str(s.get('conf', 'alta')).lower() != 'alta':
        t = '[VERIFICAR]'; tw = d.textlength(t, font=fonte(22, 'b'))
        d.rounded_rectangle((larg - tw - 44, 10, larg - 16, 46), 8, fill='white'); d.text((larg - 30 - tw, 28), t, font=fonte(22, 'b'), fill=VERM, anchor='lm')
    elif str(s.get('maos', 1)) == '2':
        t = '2 mãos'; tw = d.textlength(t, font=fonte(22, 'b'))
        d.text((larg - 26 - tw, 28), t, font=fonte(22, 'b'), fill='white', anchor='lm')
    # painel 1: configuração de mão
    px, py, ps = 16, 62, 236
    cm = str(s.get('cm', '')).upper(); m = mao(cm, ps - 34)
    if m:
        im.paste(m, (px + 17, py + 2))
    else:
        d.text((px + ps / 2, py + ps / 2), cm, font=fonte(40, 'b'), fill=CINZA, anchor='mm')
    cm2 = str(s.get('cm2', '') or '').upper()
    if cm2 and cm2 != cm and mao(cm2, 80):
        im.paste(mao(cm2, 84), (px + ps - 80, py + 2)); d.rectangle((px + ps - 80, py + 2, px + ps + 4, py + 86), outline=(170, 170, 170))
    d = ImageDraw.Draw(im)
    rot = 'Configuração: ' + rotulo_cm(cm) + ((' + ' + rotulo_cm(cm2)) if cm2 and cm2 != cm else '')
    f = fonte(19, 'b')
    for i, l in enumerate(quebra(d, rot, f, ps + 10)[:3]):
        d.text((px + ps / 2, py + ps - 26 + i * 22), l, font=f, fill=AZUL, anchor='mm')
    # painel 2: busto
    bx, bw, bh = px + ps + 14, 214, 258
    loc = str(s.get('local', 'neutro')).lower()
    im.paste(busto(bw, bh, loc), (bx, py))
    d = ImageDraw.Draw(im)
    d.rectangle((bx, py, bx + bw, py + bh), outline=(200, 210, 220))
    d.text((bx + bw / 2, py + bh + 16), 'Local: ' + LOCAIS.get(loc, (0, 0, loc))[2], font=fonte(19, 'b'), fill=AZUL, anchor='mm')
    # painel 3: texto
    tx = bx + bw + 22; tw = larg - tx - 20; y = py + 2
    mov = str(s.get('mov', 'sem')).lower()
    icone_mov(d, mov, tx, y, 62)
    d.text((tx + 74, y + 14), 'Movimento', font=fonte(19, 'b'), fill=LARANJA)
    d.text((tx + 74, y + 36), MOV_TXT.get(mov, mov), font=fonte(22), fill=(30, 30, 30))
    y += 72
    fb, fr = fonte(21, 'b'), fonte(21)
    for rot, val in (('Orientação: ', s.get('orient', '')), ('Expressão: ', s.get('enm', '')), ('Como fazer: ', s.get('desc', ''))):
        if not val:
            continue
        linhas = quebra(d, rot + str(val), fr, tw)
        for i, l in enumerate(linhas):
            if y > alt - 30:
                break
            if i == 0:
                d.text((tx, y), rot, font=fb, fill=AZUL); d.text((tx + d.textlength(rot, font=fr) + 4, y), l[len(rot):], font=fr, fill=(30, 30, 30))
            else:
                d.text((tx, y), l, font=fr, fill=(30, 30, 30))
            y += 26
        y += 5
    return im


def fig_sinais(sinais):
    """Lista de até 4 sinais -> imagem com as fichas empilhadas."""
    fs = [ficha(s) for s in sinais]
    alt = sum(f.size[1] for f in fs) + 10 * (len(fs) - 1)
    im = Image.new('RGB', (W, alt), 'white'); y = 0
    for f in fs:
        im.paste(f, (0, y)); y += f.size[1] + 10
    return salvar(im, 'sinais' + json.dumps(sinais, sort_keys=True, ensure_ascii=False)), im.size


MOVS_LETRA = {'H': 'girar', 'J': 'arco', 'K': 'cima', 'X': 'tras', 'Z': 'ziguezague', 'Ç': 'tremor'}


def fig_maos(codigos, cols=None, prefixo='', chave='maos'):
    codigos = [c.strip().upper() for c in codigos if c.strip()]
    n = len(codigos); cols = cols or (n if n <= 4 else (6 if n > 12 else 4))
    cw = W // cols; ch = int(cw * 1.2); lin = (n + cols - 1) // cols
    im = Image.new('RGB', (W, lin * ch), 'white'); d = ImageDraw.Draw(im)
    for i, c in enumerate(codigos):
        x = (i % cols) * cw; y = (i // cols) * ch
        d.rounded_rectangle((x + 5, y + 5, x + cw - 6, y + ch - 6), 12, outline=AZUL, width=2)
        m = mao(c, cw - 46)
        if m:
            im.paste(m, (x + 23, y + 12)); d = ImageDraw.Draw(im)
        r = 20 if cols > 4 else 26
        d.ellipse((x + 12, y + 12, x + 12 + 2 * r, y + 12 + 2 * r), fill=AZUL)
        d.text((x + 12 + r, y + 12 + r), c if len(c) <= 2 else c[0], font=fonte(int(r * 1.15), 'b'), fill='white', anchor='mm')
        if c in MOVS_LETRA:
            icone_mov(d, MOVS_LETRA[c], x + cw - 62, y + 12, 50)
        rot = (prefixo + c) if len(c) <= 2 else rotulo_cm(c)
        if c in MOVS_LETRA:
            rot += ' (com movimento)'
        f = fonte(18 if cols > 4 else 22, 'b')
        ls = quebra(d, rot, f, cw - 20)
        for k, l in enumerate(ls[:2]):
            d.text((x + cw / 2, y + ch - (30 if len(ls) == 1 else 40) + k * 20), l, font=f, fill=AZUL, anchor='mm')
    return salvar(im, chave + ','.join(codigos) + prefixo), im.size


def fig_alfabeto():
    return fig_maos(list('ABC') + ['Ç'] + list('DEFGHIJKLMNOPQRSTUVWXYZ'), cols=6, chave='alfabeto')


def fig_numeros():
    return fig_maos(['0', '1', '2', '3', '4'], cols=5, chave='numeros')


def fig_fluxo(etapas):
    etapas = [e.strip() for e in etapas if e.strip()]
    n = len(etapas); bw = min(250, (W - 40 - (n - 1) * 50) // n); bh = 130
    im = Image.new('RGB', (W, bh + 40), 'white'); d = ImageDraw.Draw(im)
    total = n * bw + (n - 1) * 50; x = (W - total) // 2; f = fonte(22, 'b')
    for i, e in enumerate(etapas):
        cor = AZUL if i % 2 == 0 else VERDE
        d.rounded_rectangle((x, 20, x + bw, 20 + bh), 16, fill=cor)
        ls = quebra(d, e, f, bw - 24)[:4]; y0 = 20 + bh / 2 - (len(ls) - 1) * 13
        for k, l in enumerate(ls):
            d.text((x + bw / 2, y0 + k * 26), l, font=f, fill='white', anchor='mm')
        d.ellipse((x - 14, 6, x + 22, 42), fill='white', outline=cor, width=3)
        d.text((x + 4, 24), str(i + 1), font=fonte(20, 'b'), fill=cor, anchor='mm')
        if i < n - 1:
            seta(d, (x + bw + 8, 20 + bh / 2), (x + bw + 42, 20 + bh / 2), cor=CINZA, esp=6, cab=14)
        x += bw + 50
    return salvar(im, 'fluxo' + '|'.join(etapas)), im.size


def fig_linha(itens):
    itens = [(a.strip(), b.strip()) for a, b in itens]
    n = len(itens); cw = (W - 60) // n
    im0 = Image.new('RGB', (W, 400), 'white'); d = ImageDraw.Draw(im0); f = fonte(20)
    blocos = [quebra(d, t, f, cw - 22)[:7] for _, t in itens]
    alt = 110 + max(len(b) for b in blocos) * 25 + 20
    im = Image.new('RGB', (W, alt), 'white'); d = ImageDraw.Draw(im)
    d.line([(30, 70), (W - 30, 70)], fill=AZUL, width=6)
    for i, ((ano, _), b) in enumerate(zip(itens, blocos)):
        cx = 30 + cw * i + cw / 2; cor = AZUL if i % 2 == 0 else VERDE
        d.ellipse((cx - 15, 55, cx + 15, 85), fill=cor, outline='white', width=3)
        d.text((cx, 28), ano, font=fonte(28, 'b'), fill=cor, anchor='mm')
        for k, l in enumerate(b):
            d.text((cx, 112 + k * 25), l, font=f, fill=(30, 30, 30), anchor='mm')
    return salvar(im, 'linha' + json.dumps(itens, ensure_ascii=False)), im.size


def fig_parametros():
    im = Image.new('RGB', (W, 560), 'white'); d = ImageDraw.Draw(im)
    cx, cy = W / 2, 280
    itens = [('Configuração de mão', 'forma que a mão assume'), ('Ponto de articulação', 'lugar onde o sinal é feito'),
             ('Movimento', 'deslocamento da mão no espaço'), ('Orientação', 'direção da palma da mão'),
             ('Expressões não manuais', 'rosto, cabeça e tronco')]
    pos = [(200, 90), (W - 200, 90), (150, 420), (W - 150, 420), (W / 2, 490)]
    for (t, s), (x, y) in zip(itens, pos):
        d.line([(cx, cy), (x, y)], fill=(170, 185, 200), width=5)
    for i, ((t, s), (x, y)) in enumerate(zip(itens, pos)):
        cor = AZUL if i % 2 == 0 else VERDE
        d.rounded_rectangle((x - 185, y - 52, x + 185, y + 52), 18, fill=cor)
        d.text((x, y - 16), t, font=fonte(25, 'b'), fill='white', anchor='mm')
        d.text((x, y + 20), s, font=fonte(20), fill='white', anchor='mm')
    d.ellipse((cx - 105, cy - 105, cx + 105, cy + 105), fill=LARANJA, outline='white', width=6)
    d.text((cx, cy), 'SINAL', font=fonte(44, 'b'), fill='white', anchor='mm')
    return salvar(im, 'parametros-v1'), im.size


def fig_locais():
    bw, bh = 520, 640
    im = Image.new('RGB', (W, bh + 20), 'white')
    b = busto(bw, bh); ox = (W - bw) // 2; im.paste(b, (ox, 10)); d = ImageDraw.Draw(im)
    f = fonte(22, 'b')
    esq = ['tempora', 'orelha', 'bochecha', 'ombro', 'braco', 'antebraco', 'olho']
    ys_e = {}; ys_d = {}
    ordem = sorted(LOCAIS.items(), key=lambda kv: kv[1][1])
    ie = id_ = 0
    for k, (x, y, nome) in ordem:
        px, py = ox + x * bw, 10 + y * bh
        d.ellipse((px - 9, py - 9, px + 9, py + 9), fill=LARANJA, outline='white', width=2)
        if k in esq:
            ty = 40 + ie * 86; ie += 1
            d.line([(px, py), (250, ty)], fill=CINZA, width=2); d.text((240, ty), nome, font=f, fill=AZUL, anchor='rm')
        else:
            ty = 30 + id_ * 56; id_ += 1
            d.line([(px, py), (W - 300, ty)], fill=CINZA, width=2); d.text((W - 290, ty), nome, font=f, fill=AZUL, anchor='lm')
    return salvar(im, 'locais-v1'), im.size


if __name__ == '__main__':
    import sys
    ex = [{"sinal": "OBRIGADO", "cm": "PLANA", "maos": 1, "local": "testa", "mov": "frente", "orient": "palma para dentro", "enm": "sorriso leve", "desc": "Mão plana toca a testa e desce em arco para a frente do corpo, com um leve aceno de cabeça.", "conf": "alta"},
          {"sinal": "CASA", "cm": "PLANA", "maos": 2, "local": "neutro", "mov": "toque", "orient": "palmas voltadas uma para a outra", "enm": "neutra", "desc": "As pontas dos dedos das duas mãos se tocam à frente do corpo, formando o telhado de uma casa.", "conf": "media"}]
    print(fig_sinais(ex)); print(fig_alfabeto()); print(fig_numeros()); print(fig_fluxo(['Cumprimentar', 'Soletrar o nome', 'Mostrar o sinal pessoal', 'Perguntar o nome']))
    print(fig_linha([('2002', 'Lei nº 10.436'), ('2005', 'Decreto nº 5.626'), ('2015', 'Lei Brasileira de Inclusão')])); print(fig_parametros()); print(fig_locais()); print(fig_maos(['B', '5', 'S', 'L']))
