"""Vectoriza los símbolos de región (originales/*.png|jpg) a SVG de un solo color.

Uso: python3 vectorizar.py
Salida:
  svg/<region>.svg      un archivo por región, fill=currentColor, viewBox 0 0 100 100
  simbolos.svg          sprite con un <symbol id="sim-<region>"> por región, para <use> en el mapa
  simbolos.json         {region: d} por si el mapa prefiere el path en línea
  comparacion.png       original frente a vectorizado, para revisar
Solo usa numpy y Pillow (marching squares propio, sin potrace).
"""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageChops, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
ORIG = os.path.join(AQUI, 'originales')
LADO = 640          # resolución de trabajo
UMBRAL = 0.45       # fracción de la "tinta" máxima
AREA_MIN = 0.0012   # contornos menores que esto (fracción del área) se descartan: ruido y marcas de agua
TOL = 0.9           # tolerancia de simplificación, en px de trabajo
ESQUINA = 140       # ángulo (grados) por debajo del cual un vértice es esquina

# Ajustes por símbolo (umbral) cuando el genérico no basta
AJUSTE = {'aret': 0.35, 'thuay': 0.5, 'zenit': 0.55, 'fireon': 0.5}


def campo(path, umbral):
    im = Image.open(path).convert('RGBA')
    bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im)
    im = bg.convert('RGB')
    k = LADO / max(im.size)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    im = im.filter(ImageFilter.GaussianBlur(1.2))
    a = np.asarray(im).astype(float)
    borde = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    fondo = np.median(borde, axis=0)
    d = np.sqrt(((a - fondo) ** 2).sum(-1))
    d /= max(d.max(), 1e-6)
    f = d - umbral                      # >0 = tinta
    f = np.pad(f, 2, constant_values=-1)  # contornos siempre cerrados
    return f


def marching(f):
    """Contornos de f=0. Devuelve lista de polilíneas cerradas (x,y)."""
    h, w = f.shape
    b = f > 0
    c = (b[:-1, :-1].astype(int) << 3) | (b[:-1, 1:].astype(int) << 2) | (b[1:, 1:].astype(int) << 1) | b[1:, :-1].astype(int)

    def pt(e):
        kind, i, j = e
        if kind == 'h':  # entre (i,j) y (i,j+1)
            a0, a1 = f[i, j], f[i, j + 1]; t = a0 / (a0 - a1); return (j + t, i)
        a0, a1 = f[i, j], f[i + 1, j]; t = a0 / (a0 - a1); return (j, i + t)

    adj = {}
    def link(e1, e2):
        adj.setdefault(e1, []).append(e2); adj.setdefault(e2, []).append(e1)

    ys, xs = np.nonzero((c != 0) & (c != 15))
    for i, j in zip(ys, xs):
        k = c[i, j]
        T, R, B, L = ('h', i, j), ('v', i, j + 1), ('h', i + 1, j), ('v', i, j)
        tabla = {1: [(L, B)], 2: [(B, R)], 3: [(L, R)], 4: [(T, R)], 6: [(T, B)], 7: [(L, T)],
                 8: [(L, T)], 9: [(T, B)], 11: [(T, R)], 12: [(L, R)], 13: [(B, R)], 14: [(L, B)]}
        if k in (5, 10):
            centro = (f[i, j] + f[i, j + 1] + f[i + 1, j] + f[i + 1, j + 1]) / 4 > 0
            if k == 5:
                segs = [(L, T), (B, R)] if centro else [(T, R), (L, B)]
            else:
                segs = [(T, R), (L, B)] if centro else [(L, T), (B, R)]
        else:
            segs = tabla[k]
        for s in segs:
            link(*s)

    vistos, lazos = set(), []
    for e0 in adj:
        if e0 in vistos:
            continue
        lazo, prev, e = [], None, e0
        while True:
            vistos.add(e); lazo.append(pt(e))
            sig = [n for n in adj[e] if n != prev]
            if not sig:
                break
            prev, e = e, sig[0]
            if e == e0:
                break
        if len(lazo) > 3:
            lazos.append(np.array(lazo))
    return lazos


def area(p):
    x, y = p[:, 0], p[:, 1]
    return 0.5 * (np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def rdp(p, tol):
    if len(p) < 3:
        return p
    a, b = p[0], p[-1]
    ab = b - a; n = math.hypot(*ab)
    if n == 0:
        d = np.hypot(*(p - a).T)
    else:
        d = np.abs(ab[0] * (p[:, 1] - a[1]) - ab[1] * (p[:, 0] - a[0])) / n
    i = int(np.argmax(d))
    if d[i] > tol:
        return np.vstack([rdp(p[:i + 1], tol)[:-1], rdp(p[i:], tol)])
    return np.array([a, b])


def simplificar(lazo, tol):
    # partir el lazo por el punto más lejano al primero para que RDP funcione en cerrado
    i = int(np.argmax(np.hypot(*(lazo - lazo[0]).T)))
    a = rdp(lazo[:i + 1], tol); b = rdp(np.vstack([lazo[i:], lazo[:1]]), tol)
    return np.vstack([a[:-1], b[:-1]])


def a_bezier(p, esc, off):
    n = len(p)
    q = (p - off) * esc
    tang = []
    for k in range(n):
        a, b, c = q[k - 1], q[k], q[(k + 1) % n]
        v1, v2 = a - b, c - b
        ang = math.degrees(math.atan2(abs(v1[0] * v2[1] - v1[1] * v2[0]), v1 @ v2))
        tang.append(np.zeros(2) if ang < ESQUINA else (c - a) / 6)
    out = [f'M{q[0][0]:.1f} {q[0][1]:.1f}']
    for k in range(n):
        p1, p2 = q[k], q[(k + 1) % n]
        t1, t2 = tang[k], tang[(k + 1) % n]
        if not t1.any() and not t2.any():
            out.append(f'L{p2[0]:.1f} {p2[1]:.1f}')
        else:
            c1, c2 = p1 + t1, p2 - t2
            out.append(f'C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}')
    return ''.join(out) + 'Z'


def vectorizar(nombre, path):
    f = campo(path, AJUSTE.get(nombre, UMBRAL))
    total = f.shape[0] * f.shape[1]
    lazos = [l for l in marching(f) if abs(area(l)) > AREA_MIN * total]
    lazos = [simplificar(l, TOL) for l in lazos]
    lazos = [l for l in lazos if len(l) >= 3]
    todo = np.vstack(lazos)
    mn, mx = todo.min(0), todo.max(0)
    esc = 92 / max(mx - mn)
    off = mn - ((100 / esc) - (mx - mn)) / 2   # centrado en 100x100
    d = ''.join(a_bezier(l, esc, off) for l in lazos)
    return d, [((l - off) * esc) for l in lazos]


def rasterizar(polis, lado=200):
    acc = Image.new('1', (lado, lado), 0)
    for p in polis:
        m = Image.new('1', (lado, lado), 0)
        ImageDraw.Draw(m).polygon([tuple(x * lado / 100) for x in p], fill=1)
        acc = ImageChops.logical_xor(acc, m)
    return acc.convert('L').point(lambda v: 0 if v else 245)


def main():
    os.makedirs(os.path.join(AQUI, 'svg'), exist_ok=True)
    archivos = sorted(os.listdir(ORIG))
    datos, filas = {}, []
    for a in archivos:
        nombre = os.path.splitext(a)[0]
        d, polis = vectorizar(nombre, os.path.join(ORIG, a))
        datos[nombre] = d
        with open(os.path.join(AQUI, 'svg', nombre + '.svg'), 'w') as fh:
            fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><path fill="currentColor" fill-rule="evenodd" d="{d}"/></svg>\n')
        filas.append((nombre, os.path.join(ORIG, a), polis))
        print(f'{nombre:12s} {len(polis):3d} contornos  {len(d)/1024:5.1f} KB')
    with open(os.path.join(AQUI, 'simbolos.json'), 'w') as fh:
        json.dump(datos, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(AQUI, 'simbolos.svg'), 'w') as fh:
        fh.write('<svg xmlns="http://www.w3.org/2000/svg" style="display:none">\n')
        for n, d in datos.items():
            fh.write(f'  <symbol id="sim-{n}" viewBox="0 0 100 100"><path fill="currentColor" fill-rule="evenodd" d="{d}"/></symbol>\n')
        fh.write('</svg>\n')
    # hoja de comparación
    C, L = 6, 200
    filas_n = math.ceil(len(filas) / C)
    hoja = Image.new('RGB', (C * (2 * L + 20), filas_n * (L + 28)), (225, 225, 220))
    dr = ImageDraw.Draw(hoja)
    try:
        fnt = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 16)
    except Exception:
        fnt = None
    for k, (n, p, polis) in enumerate(filas):
        x, y = (k % C) * (2 * L + 20), (k // C) * (L + 28)
        o = Image.open(p).convert('RGBA'); bg = Image.new('RGBA', o.size, (255, 255, 255, 255)); bg.alpha_composite(o)
        o = bg.convert('RGB'); o.thumbnail((L, L))
        hoja.paste(o, (x + (L - o.width) // 2, y + (L - o.height) // 2))
        hoja.paste(rasterizar(polis, L).convert('RGB'), (x + L + 4, y))
        dr.text((x + 4, y + L + 4), n, fill=(20, 20, 20), font=fnt)
    hoja.save(os.path.join(AQUI, 'comparacion.png'))


if __name__ == '__main__':
    main()
