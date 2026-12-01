"""Adornos del mapa a lápiz: contorno de bosques, ríos, rosa de los vientos, cartucho y marco."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

GRAF = '#3d3a35'
ROJO = '#8c2f22'
PAPEL = '#fdfcf9'


def f(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.') if abs(v - round(v)) > .04 else str(int(round(v)))


def contorno_bosques(arboles, W, H, G):
    """Línea ondulada alrededor de cada mancha de bosque (como en los mapas dibujados a mano)."""
    if not arboles:
        return ''
    k = 4
    im = Image.new('L', (W * k, H * k), 0)
    dr = ImageDraw.Draw(im)
    for x, y, s in arboles:
        r = s * .62 * k
        dr.ellipse((x * k - r, (y - s * .45) * k - r, x * k + r, (y - s * .45) * k + r), fill=255)
    im = im.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(3))
    fld = np.asarray(im).astype(float) / 255
    lazos = G.contornos(fld, .5, 60 * k * k, tol=.7)
    out = []
    rnd = random.Random(21)
    for l in lazos:
        pts = [((x - 2) / k, (y - 2) / k) for x, y in l]
        # remuestrear cada ~2.4 y dibujar festones hacia fuera
        res, acc = [pts[0]], 0
        for a, b in zip(pts, pts[1:] + pts[:1]):
            d = math.hypot(b[0] - a[0], b[1] - a[1])
            acc += d
            if acc >= 2.4:
                res.append(b); acc = 0
        if len(res) < 4:
            continue
        cx = sum(p[0] for p in res) / len(res); cy = sum(p[1] for p in res) / len(res)
        sgn = 1 if G.V.area(np.array(res)) > 0 else -1
        s = f'M{f(res[0][0])} {f(res[0][1])}'
        for a, b in zip(res, res[1:] + res[:1]):
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            dx, dy = b[0] - a[0], b[1] - a[1]
            L = math.hypot(dx, dy) or 1
            nx, ny = dy / L * sgn, -dx / L * sgn
            h = rnd.uniform(.7, 1.2)
            s += f'Q{f(mx + nx * h)} {f(my + ny * h)} {f(b[0])} {f(b[1])}'
        out.append(s + 'Z')
    return f'<path d="{"".join(out)}" fill="none" stroke="{GRAF}" stroke-width=".42" stroke-opacity=".8" stroke-linejoin="round"/>'


def rios(cfg, tierra, blanco, W, H):
    rnd = random.Random(8)
    capa, defs = ['<g id="capa-rios">'], []
    for i, r in enumerate(cfg.get('rios', [])):
        pts = [tuple(p) for p in r['puntos']]
        # prolongar el último tramo hasta el mar o el lago blanco
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy) or 1
        dx, dy = dx / L, dy / L
        x, y = x1, y1
        for _ in range(120):
            if not (0 <= int(x) < W and 0 <= int(y) < H) or not tierra[int(y), int(x)] or blanco[int(y), int(x)]:
                break
            x += dx; y += dy
        pts.append((x + dx, y + dy))
        # remuestrear y meandrear
        fino = []
        for a, b in zip(pts, pts[1:]):
            d = math.hypot(b[0] - a[0], b[1] - a[1])
            n = max(1, int(d / 1.6))
            for t in range(n):
                fino.append((a[0] + (b[0] - a[0]) * t / n, a[1] + (b[1] - a[1]) * t / n))
        fino.append(pts[-1])
        # cortar en cuanto el río llega al mar o al lago blanco
        for j, (x, y) in enumerate(fino):
            if not (0 <= int(x) < W and 0 <= int(y) < H) or not tierra[int(y), int(x)] or blanco[int(y), int(x)]:
                fino = fino[:j + 2]
                break
        fase = rnd.uniform(0, 6)
        mea = []
        for j, (x, y) in enumerate(fino):
            if 0 < j < len(fino) - 1:
                ax, ay = fino[j + 1][0] - fino[j - 1][0], fino[j + 1][1] - fino[j - 1][1]
                L = math.hypot(ax, ay) or 1
                o = math.sin(j * .55 + fase) * 1.1 + math.sin(j * 1.7 + fase) * .35
                x, y = x - ay / L * o, y + ax / L * o
            mea.append((x, y))
        d = 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in mea)
        n = len(mea)
        # grosor creciente hacia la desembocadura: tres tramos
        tramos = []
        for a, b, w in ((0, n // 3 + 1, .45), (n // 3, 2 * n // 3 + 1, .7), (2 * n // 3, n, 1.0)):
            seg = mea[a:b]
            tramos.append((('M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in seg)), w))
        capa.append(f'<path d="{d}" fill="none" stroke="{PAPEL}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>')
        for dd, w in tramos:
            capa.append(f'<path d="{dd}" fill="none" stroke="#2f4f63" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" stroke-opacity=".85"/>')
        pid = f'rio-{i}'
        medio = mea[n // 5: n // 5 + max(8, n // 2)]
        if medio[-1][0] < medio[0][0]:
            medio = medio[::-1]
        defs.append(f'<path id="{pid}" d="M' + 'L'.join(f'{f(x)} {f(y - 2.2)}' for x, y in medio) + '"/>')
        capa.append(f'<text class="rio-lab"><textPath href="#{pid}" startOffset="50%" text-anchor="middle">{r["nombre"]}</textPath></text>')
    capa.append('</g>')
    return '\n'.join(defs), '\n'.join(capa)


def rosa(cx, cy, R):
    out = [f'<g id="rosa" transform="translate({f(cx)} {f(cy)})">']
    out.append(f'<circle r="{f(R * .78)}" fill="none" stroke="{GRAF}" stroke-width=".5" stroke-opacity=".7"/>')
    out.append(f'<circle r="{f(R * .72)}" fill="none" stroke="{GRAF}" stroke-width=".3" stroke-opacity=".6"/>')
    ticks = ''.join(f'M{f(math.cos(a) * R * .72)} {f(math.sin(a) * R * .72)}L{f(math.cos(a) * R * (.78 if k % 2 else .82))} {f(math.sin(a) * R * (.78 if k % 2 else .82))}'
                    for k, a in enumerate([j * math.pi / 16 for j in range(32)]))
    out.append(f'<path d="{ticks}" stroke="{GRAF}" stroke-width=".3"/>')
    for k in range(8):
        a = k * math.pi / 4 - math.pi / 2
        largo = R if k % 2 == 0 else R * .55
        anc = R * (.13 if k % 2 == 0 else .09)
        px, py = math.cos(a) * largo, math.sin(a) * largo
        lx, ly = math.cos(a - math.pi / 2) * anc, math.sin(a - math.pi / 2) * anc
        rx, ry = -lx, -ly
        out.append(f'<path d="M0 0L{f(lx)} {f(ly)}L{f(px)} {f(py)}Z" fill="{PAPEL}" stroke="{GRAF}" stroke-width=".35" stroke-linejoin="round"/>')
        col = ROJO if k == 0 else GRAF
        out.append(f'<path d="M0 0L{f(rx)} {f(ry)}L{f(px)} {f(py)}Z" fill="{col}" fill-opacity="{.85 if k == 0 else .55}" stroke="{GRAF}" stroke-width=".35" stroke-linejoin="round"/>')
    out.append(f'<circle r="{f(R * .06)}" fill="{PAPEL}" stroke="{GRAF}" stroke-width=".35"/>')
    for letra, (x, y) in {'N': (0, -R - 4), 'S': (0, R + 6.5), 'E': (R + 5, 1.8), 'O': (-R - 5, 1.8)}.items():
        extra = f' fill="{ROJO}"' if letra == 'N' else ''
        out.append(f'<text x="{f(x)}" y="{f(y)}" class="rosa-lab"{extra}>{letra}</text>')
    out.append('</g>')
    return ''.join(out)


def cartucho(x, y, w, h, titulo, sub):
    """Cartucho con el símbolo de Aniradnam arriba, el título en rojo y el subtítulo en cursiva."""
    r = 6
    d = (f'M{f(x + r)} {f(y)}H{f(x + w - r)}Q{f(x + w)} {f(y)} {f(x + w)} {f(y + r)}V{f(y + h - r)}Q{f(x + w)} {f(y + h)} {f(x + w - r)} {f(y + h)}'
         f'H{f(x + r)}Q{f(x)} {f(y + h)} {f(x)} {f(y + h - r)}V{f(y + r)}Q{f(x)} {f(y)} {f(x + r)} {f(y)}Z')
    cx = x + w / 2
    e = 30  # tamaño del símbolo
    ye = y + 11
    lin = y + h * .72
    return (f'<g id="cartucho"><path d="{d}" fill="{PAPEL}" stroke="{GRAF}" stroke-width=".8"/>'
            f'<rect x="{f(x + 3.5)}" y="{f(y + 3.5)}" width="{f(w - 7)}" height="{f(h - 7)}" rx="3" fill="none" stroke="{GRAF}" stroke-width=".35"/>'
            f'<use href="#sim-aniradnam" x="{f(cx - e / 2)}" y="{f(ye)}" width="{f(e)}" height="{f(e * 862.19 / 841.89)}" color="{GRAF}"/>'
            f'<path d="M{f(cx - w * .32)} {f(lin)}H{f(cx - 5)}M{f(cx + 5)} {f(lin)}H{f(cx + w * .32)}" stroke="{GRAF}" stroke-width=".35"/>'
            f'<path d="M{f(cx)} {f(lin - 2.2)}l2.2 2.2l-2.2 2.2l-2.2-2.2z" fill="{ROJO}"/>'
            f'<text x="{f(cx)}" y="{f(y + h * .62)}" class="titulo">{titulo}</text>'
            f'<text x="{f(cx)}" y="{f(y + h * .88)}" class="subtitulo">{sub}</text></g>')


def marco(W, H):
    m1, m2 = 6, 11
    out = [f'<g id="marco" fill="none" stroke="{GRAF}">',
           f'<rect x="{m1}" y="{m1}" width="{W - 2 * m1}" height="{H - 2 * m1}" stroke-width="1.1"/>',
           f'<rect x="{m2}" y="{m2}" width="{W - 2 * m2}" height="{H - 2 * m2}" stroke-width=".4"/>']
    # escala alterna entre los dos filetes, como en los mapas antiguos
    seg = 20
    bloques = []
    for i in range(int((W - 2 * m2) / seg)):
        if i % 2 == 0:
            x = m2 + i * seg
            bloques.append(f'M{x} {m1 + 2.5}H{x + seg}M{x} {H - m1 - 2.5}H{x + seg}')
    for i in range(int((H - 2 * m2) / seg)):
        if i % 2 == 0:
            y = m2 + i * seg
            bloques.append(f'M{m1 + 2.5} {y}V{y + seg}M{W - m1 - 2.5} {y}V{y + seg}')
    out.append(f'<path d="{"".join(bloques)}" stroke-width="3.2" stroke-opacity=".75"/>')
    out.append('</g>')
    return ''.join(out)
