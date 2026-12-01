"""Terreno del atlas: iconos de bosque, montaña, desierto, etc., costas y Zonas Extasiadas.

Lee terreno.json (la propuesta editable) y devuelve fragmentos SVG para generar.py.
"""
import json, math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
W, H = 860, 1250
S = 2  # resolución de las máscaras de región

TINTA = '#3b2f24'
ZE = '#7a3e9d'

# Iconos de terreno. viewBox con el origen en la base del icono (centro abajo).
ICONOS = {
    'bosque': ('-5 -10 10 10', f'''<path d="M0-.2V-2.6" stroke="{TINTA}" stroke-width=".7"/>
<path d="M-3.4-3.3c-1.5-.3-1.7-2.8-.2-3.3c.1-1.9 2.5-2.8 3.6-1.4c1.4-1.1 3.5.1 3.2 1.9c1.4.7.9 3-.7 2.9c-.7 1.1-2.3 1.3-3.1.3c-1 .7-2.4.3-2.8-.4z" fill="#b9c79a" stroke="{TINTA}" stroke-width=".6"/>
<path d="M-1.6-5.6q.9-.9 2 0" fill="none" stroke="{TINTA}" stroke-width=".35" stroke-opacity=".6"/>'''),
    'pinar': ('-4 -11 8 11', f'''<path d="M0-.2V-1.8" stroke="{TINTA}" stroke-width=".7"/>
<path d="M0-10.4L2.4-6.6H1.2L3.3-3.4H1.6L3.6-1.6H-3.6L-1.6-3.4H-3.3L-1.2-6.6H-2.4Z" fill="#a9b98f" stroke="{TINTA}" stroke-width=".55" stroke-linejoin="round"/>'''),
    'selva': ('-5 -10 10 10', f'''<path d="M0-.2V-3" stroke="{TINTA}" stroke-width=".7"/>
<path d="M0-3.2C-1-5.6-3.8-5.4-4.4-3.6M0-3.2C1-5.6 3.8-5.4 4.4-3.6M0-3.4C-.6-6.4-2.6-8-4-7.4M0-3.4C.6-6.4 2.6-8 4-7.4M0-3.6V-8.8" fill="none" stroke="#56703f" stroke-width=".9" stroke-linecap="round"/>'''),
    'montana': ('-8 -12 16 12', f'''<path d="M-7.4 0L-1.2-10.4L.6-8.2L1.6-9.4L7.4 0Z" fill="#e7dbbb" stroke="{TINTA}" stroke-width=".7" stroke-linejoin="round"/>
<path d="M-1.2-10.4L.6-8.2L-.4-5.6L1.2-3.4L.2 0H7.4L1.6-9.4L.6-8.2" fill="{TINTA}" fill-opacity=".28"/>
<path d="M2.6-6.2l1.4 2M3.6-4l1.6 2.2M1.8-2.4l1.3 1.9" stroke="{TINTA}" stroke-width=".4" stroke-opacity=".55"/>'''),
    'volcan': ('-8 -14 16 14', f'''<path d="M-7.4 0L-2.2-8.8H2.2L7.4 0Z" fill="#d9c3a6" stroke="{TINTA}" stroke-width=".7" stroke-linejoin="round"/>
<path d="M-2.2-8.8Q0-7.6 2.2-8.8" fill="none" stroke="#9b3b22" stroke-width=".9"/>
<path d="M.2-9.6c-1.2-1-.2-2 .8-2.2c.4-1 1.8-1 2.2-.2" fill="none" stroke="{TINTA}" stroke-width=".5" stroke-opacity=".55"/>
<path d="M2.2-8.8L7.4 0H1.2L-.2-4Z" fill="{TINTA}" fill-opacity=".25"/>'''),
    'colinas': ('-6 -5 12 5', f'''<path d="M-5.6 0C-4.4-3.6-1.2-4.2 0-1.4C1.2-4.4 4.6-3.8 5.6 0" fill="none" stroke="{TINTA}" stroke-width=".65" stroke-linecap="round"/>
<path d="M-3.2-1.6l.8.9M2.6-1.8l.8.9" stroke="{TINTA}" stroke-width=".35" stroke-opacity=".6"/>'''),
    'rocoso': ('-5 -5 10 5', f'''<path d="M-4.6 0L-3.8-2.4L-2-3.4L-.6-1.8L-.4 0Z" fill="#d8cdb2" stroke="{TINTA}" stroke-width=".55" stroke-linejoin="round"/>
<path d="M.2 0L1-3.2L2.8-4.4L4.4-2.2L4.6 0Z" fill="#d8cdb2" stroke="{TINTA}" stroke-width=".55" stroke-linejoin="round"/>
<path d="M2.8-4.4L3.2-1.6L4.6 0M-2-3.4L-1.8-1" fill="none" stroke="{TINTA}" stroke-width=".35" stroke-opacity=".6"/>'''),
    'desierto': ('-6 -4 12 4', f'''<path d="M-5.6-.4Q-2.8-3.4 0-.4M-.6-1.4Q2.4-4.2 5.6-1.2" fill="none" stroke="#9a6b2f" stroke-width=".6" stroke-linecap="round"/>
<circle cx="-3.4" cy=".4" r=".3" fill="#9a6b2f"/><circle cx="2.6" cy=".2" r=".3" fill="#9a6b2f"/>'''),
    'pradera': ('-3 -4 6 4', f'''<path d="M-1.8 0L-2.6-2.6M-.4 0L-.6-3.4M.9 0L1.6-2.8M2 0L2.8-1.6" stroke="#6a7d3c" stroke-width=".45" stroke-linecap="round"/>'''),
    'estepa': ('-3 -3 6 3', f'''<path d="M-2.4 0L-2.8-1.8M-1.2 0V-2.4M0 0L.5-1.8M1.6 0Q2-1.4 2.6-1.6" fill="none" stroke="#8a7a4a" stroke-width=".4" stroke-linecap="round"/>'''),
    'pantano': ('-5 -4 10 4', f'''<path d="M-4.6 0H-1.2M.2 0H4.4M-3.4-1.3H2.6" stroke="#4f6d6a" stroke-width=".45" stroke-linecap="round"/>
<path d="M-.6-1.4L-1.1-3.4M0-1.4V-3.8M.6-1.4L1.2-3.2" stroke="#56703f" stroke-width=".4" stroke-linecap="round"/>'''),
    'hielo': ('-5 -6 10 6', f'''<path d="M-4.4 0L-2.6-4.4L-1.4-2.2L.2-5.6L2.2-1.6L3.2-3.2L4.6 0Z" fill="#eef4f6" stroke="#5b7c8c" stroke-width=".55" stroke-linejoin="round"/>
<path d="M.2-5.6L-.4-1.6M-2.6-4.4L-2-1" stroke="#5b7c8c" stroke-width=".35"/>'''),
    'pozos': ('-5 -5 10 5', f'''<ellipse cx="0" cy="-2.2" rx="4.4" ry="2.2" fill="#56703f" fill-opacity=".55" stroke="{TINTA}" stroke-width=".6"/>
<path d="M-4.4-2.2Q0 .8 4.4-2.2" fill="none" stroke="{TINTA}" stroke-width=".4" stroke-opacity=".6"/>'''),
    'ruinas': ('-5 -7 10 7', f'''<path d="M-3.8 0V-5.4H-2.4V-3.6M-.6 0V-6.6H.8V-4.8M2.4 0V-3.2H3.8V0M-4.6 0H4.6" fill="none" stroke="{TINTA}" stroke-width=".6"/>'''),
    'extasiada': ('-7 -7 14 14', f'''<circle r="5.6" fill="{ZE}" fill-opacity=".12" stroke="{ZE}" stroke-width=".5" stroke-dasharray="1.2 1"/>
<path d="M0-4.8L1.1-1.1L4.8 0L1.1 1.1L0 4.8L-1.1 1.1L-4.8 0L-1.1-1.1Z" fill="{ZE}"/>
<path d="M-2.6-2.6L2.6 2.6M2.6-2.6L-2.6 2.6" stroke="{ZE}" stroke-width=".5"/>
<circle r="1" fill="#f7f1ff"/>'''),
}

# separación (px de mapa) a densidad 1, y tamaño (ancho) de cada icono
PARAM = {
    'montana': (12, 10.5), 'volcan': (15, 14), 'pozos': (12, 9), 'ruinas': (20, 8),
    'rocoso': (8, 8), 'bosque': (5, 6.2), 'pinar': (5.5, 5.6), 'selva': (6, 6.4),
    'colinas': (10, 9), 'hielo': (9, 8), 'pantano': (10, 8), 'desierto': (10, 9),
    'estepa': (8, 4.6), 'pradera': (8, 4.4),
}
ORDEN = ['montana', 'volcan', 'pozos', 'ruinas', 'rocoso', 'hielo', 'bosque', 'pinar', 'selva',
         'colinas', 'pantano', 'desierto', 'estepa', 'pradera']
ZONAS = {'todo': [0, 0, 1, 1], 'norte': [0, 0, 1, .45], 'sur': [0, .55, 1, 1], 'este': [.55, 0, 1, 1],
         'oeste': [0, 0, .45, 1], 'centro': [.25, .25, .75, .75], 'noroeste': [0, 0, .5, .5],
         'noreste': [.5, 0, 1, .5], 'suroeste': [0, .5, .5, 1], 'sureste': [.5, .5, 1, 1]}


def defs():
    out = []
    for k, (vb, cuerpo) in ICONOS.items():
        out.append(f'<symbol id="t-{k}" viewBox="{vb}" overflow="visible">{cuerpo}</symbol>')
    return '\n'.join(out)


def poligonos(d):
    subs = []
    for s in d.replace('Z', '').split('M'):
        s = s.strip()
        if s:
            subs.append([tuple(float(v) for v in xy.split(',')) for xy in s.split()])
    return subs


def mascara_region(d):
    im = Image.new('L', (W * S, H * S), 0)
    dr = ImageDraw.Draw(im)
    for p in poligonos(d):
        dr.polygon([(x * S, y * S) for x, y in p], fill=255)
    return np.asarray(im) > 0


def caja_principal(m):
    """Rectángulo de la pieza más grande de la región (Geoda tiene una pieza suelta al suroeste)."""
    im = Image.fromarray(m[::S, ::S].astype(np.uint8) * 255).copy()
    mejor, caja = 0, None
    marca = 1
    while True:
        a = np.asarray(im)
        ys, xs = np.nonzero(a == 255)
        if not len(xs):
            break
        ImageDraw.floodfill(im, (int(xs[0]), int(ys[0])), marca)
        b = np.asarray(im) == marca
        if b.sum() > mejor:
            yy, xx = np.nonzero(b)
            mejor, caja = b.sum(), (xx.min(), yy.min(), xx.max(), yy.max())
        marca = marca + 1 if marca < 250 else 1
    return caja


def generar(regs, labs, tierra, exclusiones):
    """regs: {nombre: d}; labs: {nombre: (x,y)}; tierra: bool[H,W]; exclusiones: [(x0,y0,x1,y1)]"""
    cfg = json.load(open(os.path.join(AQUI, 'terreno.json')))
    tierra2 = np.asarray(Image.fromarray(tierra.astype(np.uint8) * 255).resize((W * S, H * S), Image.NEAREST)) > 0
    ocupado = np.zeros((H, W), bool)
    for x0, y0, x1, y1 in exclusiones:
        ocupado[max(0, int(y0)):int(y1), max(0, int(x0)):int(x1)] = True
    mascaras = {n: mascara_region(d) & tierra2 for n, d in regs.items()}
    cajas = {n: caja_principal(m) for n, m in mascaras.items()}

    iconos = []
    entradas = sorted(cfg['terreno'], key=lambda e: ORDEN.index(e['tipo']))
    for e in entradas:
        n, t = e['region'], e['tipo']
        if n not in mascaras:
            print('región desconocida en terreno.json:', n); continue
        m = mascaras[n]
        bx0, by0, bx1, by1 = cajas[n]
        z = ZONAS[e['zona']] if isinstance(e['zona'], str) else e['zona']
        zx0, zy0 = bx0 + z[0] * (bx1 - bx0), by0 + z[1] * (by1 - by0)
        zx1, zy1 = bx0 + z[2] * (bx1 - bx0), by0 + z[3] * (by1 - by0)
        sep, tam = PARAM[t]
        paso = sep / math.sqrt(max(e.get('densidad', 1), .05))
        rnd = random.Random(f'{n}-{t}-{e["zona"]}')
        fila = 0
        y = zy0 + paso / 2
        while y < zy1:
            x = zx0 + paso / 2 + (paso / 2 if fila % 2 else 0)
            while x < zx1:
                px = x + rnd.uniform(-.35, .35) * paso
                py = y + rnd.uniform(-.35, .35) * paso
                ix, iy = int(px * S), int(py * S)
                if 0 <= ix < W * S and 0 <= iy < H * S and m[iy, ix]:
                    # el icono entero tiene que caer en tierra de la región
                    base_ok = m[iy, max(0, int((px - tam * .4) * S))] and m[iy, min(W * S - 1, int((px + tam * .4) * S))]
                    cx, cy = int(px), int(py)
                    if base_ok and not ocupado[cy, cx]:
                        s = tam * rnd.uniform(.85, 1.15)
                        iconos.append((py, t, px, s))
                        r = max(1, int(s * .38))
                        ocupado[max(0, cy - r):cy + 1, max(0, cx - r):cx + r + 1] = True
                x += paso
            y += paso * .87
            fila += 1
    iconos.sort()
    capa = ['<g id="capa-terreno">']
    for py, t, px, s in iconos:
        vb = ICONOS[t][0].split()
        h = s * float(vb[3]) / float(vb[2])
        capa.append(f'<use href="#t-{t}" x="{px - s / 2:.0f}" y="{py - h:.0f}" width="{s:.1f}" height="{h:.1f}"/>')
    capa.append('</g>')

    # ---- costas: acantilado o playa ----
    blur = np.asarray(Image.fromarray(tierra.astype(np.uint8) * 255).filter(ImageFilter.GaussianBlur(2))).astype(float) / 255
    gy, gx = np.gradient(blur)
    borde = tierra & ~(np.roll(tierra, 1, 0) & np.roll(tierra, -1, 0) & np.roll(tierra, 1, 1) & np.roll(tierra, -1, 1))
    ys, xs = np.nonzero(borde)
    orden = list(range(len(xs)))
    random.Random(3).shuffle(orden)
    tomado = np.zeros((H, W), bool)
    acant, playa = [], []
    region_de = {}
    for n, tipo in cfg['costa'].items():
        if n in mascaras:
            region_de[n] = (tipo, np.asarray(Image.fromarray(mascaras[n].astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(9))) > 0)
    for k in orden:
        x, y = xs[k], ys[k]
        if tomado[y, x]:
            continue
        for n, (tipo, mm) in region_de.items():
            if mm[y * S, x * S]:
                break
        else:
            continue
        tomado[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = True
        nx, ny = gx[y, x], gy[y, x]
        nn = math.hypot(nx, ny) or 1
        nx, ny = nx / nn, ny / nn  # hacia tierra
        if tipo == 'acantilado':
            acant.append(f'M{x + .5 - nx * .3:.1f} {y + .5 - ny * .3:.1f}l{nx * 2.4:.1f} {ny * 2.4:.1f}')
        else:
            for j in range(2):
                d = 1.0 + j * 1.1
                playa.append(f'M{x + .5 - nx * d + (j - .5) * ny:.1f} {y + .5 - ny * d - (j - .5) * nx:.1f}h.01')
    costas = (f'<g id="capa-costas"><path d="{"".join(acant)}" stroke="{TINTA}" stroke-width=".55" stroke-linecap="round" stroke-opacity=".8"/>'
              f'<path d="{"".join(playa)}" stroke="#b08a4e" stroke-width=".8" stroke-linecap="round"/></g>')

    # ---- Zonas Extasiadas ----
    ze = ['<g id="capa-extasiadas">']
    for e in cfg['extasiadas']:
        n = e['region']
        bx0, by0, bx1, by1 = cajas[n]
        x = bx0 + e['punto'][0] * (bx1 - bx0)
        y = by0 + e['punto'][1] * (by1 - by0)
        m = mascaras[n]
        if not m[int(y * S), int(x * S)]:  # llevarla al punto más cercano dentro de la región
            yy, xx = np.nonzero(m)
            i = np.argmin((xx / S - x) ** 2 + (yy / S - y) ** 2)
            x, y = xx[i] / S, yy[i] / S
        ze.append(f'<g class="ze"><use href="#t-extasiada" x="{x - 6:.1f}" y="{y - 6:.1f}" width="12" height="12"/>'
                  f'<text class="ze-lab" x="{x:.1f}" y="{y + 9.5:.1f}">{e["nombre"]}</text></g>')
    ze.append('</g>')
    print('iconos de terreno', len(iconos), 'marcas de costa', len(acant) + len(playa) // 2, 'zonas extasiadas', len(cfg['extasiadas']))
    return defs(), '\n'.join(capa), costas, '\n'.join(ze)
