#!/usr/bin/env python3
"""Acha a tela verde (chroma) de um render de celular e gera o matrix3d CSS que encaixa a UI HTML nela.

Uso:
  python3 screen_map.py phone.png --canvas 1920x1080 --ui 400x948 --out-img assets/img/phone.jpg
Saida (stdout, JSON): cantos em px do canvas, "css" com matrix3d (transform-origin:0 0) e "point" para mapear
um ponto da UI ao canvas (use na transform-origin do zoom). So precisa de Pillow.

Como funciona: ajusta uma reta em cada borda verde (ignora os cantos arredondados) e cruza as retas.
A imagem e posta no canvas em "cover" centralizado (object-fit:cover). Ponha a <img> no HTML com placement.left/top/width/height.
"""
import argparse, json
from PIL import Image

def isg(p, t):
    return p[1] > 140 and p[1] - p[0] > t and p[1] - p[2] > t

def fit(pts):
    n = len(pts); sv = sum(p[0] for p in pts); su = sum(p[1] for p in pts)
    svv = sum(p[0] ** 2 for p in pts); svu = sum(p[0] * p[1] for p in pts)
    a = (n * svu - sv * su) / (n * svv - sv * sv); return a, (su - a * sv) / n

def solve(A, b):
    n = len(A); M = [r[:] + [b[i]] for i, r in enumerate(A)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i:
                f = M[r][i] / M[i][i]
                for k in range(i, n + 1): M[r][k] -= f * M[i][k]
    return [M[i][n] / M[i][i] for i in range(n)]

ap = argparse.ArgumentParser()
ap.add_argument('img'); ap.add_argument('--canvas', default='1920x1080'); ap.add_argument('--ui', default='400x948')
ap.add_argument('--out-img'); ap.add_argument('--grow', type=float, default=1.006, help='expande a quad para cobrir a borda verde')
ap.add_argument('--fill', default='20,16,26', help='cor que substitui o verde na foto (RGB)')
ap.add_argument('--thr', type=int, default=70)
a = ap.parse_args()
CW, CH = map(int, a.canvas.split('x')); UW, UH = map(int, a.ui.split('x'))
im = Image.open(a.img).convert('RGB'); W, H = im.size; px = im.load()
xs, ys = [], []
for y in range(0, H, 4):
    for x in range(0, W, 4):
        if isg(px[x, y], a.thr): xs.append(x); ys.append(y)
if not xs: raise SystemExit('nenhum verde encontrado')
x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); hh, ww = y1 - y0, x1 - x0
L, R, T, B = [], [], [], []
for y in range(int(y0 + hh * .2), int(y1 - hh * .2), 3):
    row = [x for x in range(max(0, x0 - 10), min(W, x1 + 10)) if isg(px[x, y], a.thr)]
    if row: L.append((y, row[0])); R.append((y, row[-1] + 1))
for x in range(int(x0 + ww * .25), int(x1 - ww * .25), 2):
    col = [y for y in range(max(0, y0 - 10), min(H, y1 + 10)) if isg(px[x, y], a.thr)]
    if col: T.append((x, col[0])); B.append((x, col[-1] + 1))
la, lb = fit(L); ra, rb = fit(R); ta, tb = fit(T); ba, bb = fit(B)
def inter(xa, xb, ya, yb):
    x = (xa * yb + xb) / (1 - xa * ya); return (x, ya * x + yb)
C = [inter(la, lb, ta, tb), inter(ra, rb, ta, tb), inter(ra, rb, ba, bb), inter(la, lb, ba, bb)]
s = max(CW / W, CH / H); ox = (CW - W * s) / 2; oy = (CH - H * s) / 2
Q = [(x * s + ox, y * s + oy) for x, y in C]
cx = sum(p[0] for p in Q) / 4; cy = sum(p[1] for p in Q) / 4
Q = [(cx + (x - cx) * a.grow, cy + (y - cy) * a.grow) for x, y in Q]
src = [(0, 0), (UW, 0), (UW, UH), (0, UH)]; A, b = [], []
for (x, y), (u, v) in zip(src, Q):
    A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
    A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
h11, h12, h13, h21, h22, h23, h31, h32 = solve(A, b)
css = 'matrix3d(' + ','.join(f'{v:.8f}' for v in [h11, h21, 0, h31, h12, h22, 0, h32, 0, 0, 1, 0, h13, h23, 0, 1]) + ')'
def pt(x, y):
    w = h31 * x + h32 * y + 1; return ((h11 * x + h12 * y + h13) / w, (h21 * x + h22 * y + h23) / w)
if a.out_img:
    fill = tuple(int(c) for c in a.fill.split(','))
    for y in range(max(0, y0 - 20), min(H, y1 + 20)):
        for x in range(max(0, x0 - 20), min(W, x1 + 20)):
            r, g, bl = px[x, y]
            if g > 100 and g - r > 40 and g - bl > 40: px[x, y] = fill
    im.save(a.out_img, quality=93)
print(json.dumps({'img_size': [W, H], 'placement': {'scale': s, 'left': ox, 'top': oy, 'width': W * s, 'height': H * s},
                  'quad_canvas': Q, 'css': css, 'ui_center_on_canvas': pt(UW / 2, UH / 2)}, indent=1))
