"""Atlas de Anira dibujado «a lápiz»: trazos de grafito con temblor, sombreado por rayado,
cordilleras en cadena, bosques de copas apretadas, costa con líneas de agua.

Usa los mismos datos que generar.py (costa de mapa.png, regiones de mapa.svg, terreno.json)
pero dibuja cada elemento a mano, con formas distintas en cada instancia.

Uso: python3 lapiz.py            -> lapiz.svg
     python3 lapiz.py x0 y0 x1 y1 -> lapiz.svg recortado a esa ventana (muestra)
"""
import json, math, os, random, re, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import generar as G
import terreno as T
import adornos as A
V = G.V

W, H = G.W, G.H
GRAF = '#3d3a35'      # grafito
PAPEL = '#fdfcf9'
MAR = '#fdfcf9'
rnd = random.Random(11)


def f(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.') if abs(v - round(v)) > .04 else str(int(round(v)))


def temblor(pts, amp, r=rnd):
    return [(x + r.uniform(-amp, amp), y + r.uniform(-amp, amp)) for x, y in pts]


def trazo(pts, cerrar=False):
    """Polilínea suavizada (cuadráticas por puntos medios)."""
    if len(pts) < 2:
        return ''
    if cerrar:
        pts = pts + pts[:2]
    s = f'M{f(pts[0][0])} {f(pts[0][1])}'
    for i in range(1, len(pts) - 1):
        mx, my = (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2
        s += f'Q{f(pts[i][0])} {f(pts[i][1])} {f(mx)} {f(my)}'
    s += f'L{f(pts[-1][0])} {f(pts[-1][1])}'
    return s + ('Z' if cerrar else '')


def linea(a, b, n=3, amp=.15, r=rnd):
    pts = [(a[0] + (b[0] - a[0]) * t / n, a[1] + (b[1] - a[1]) * t / n) for t in range(n + 1)]
    return trazo(temblor(pts, amp, r))


# ---------- elementos dibujados ----------

def montana(cx, cy, s, r):
    h = s * r.uniform(.62, .9)
    wl, wr = s * r.uniform(.45, .6), s * r.uniform(.5, .7)
    px = cx + r.uniform(-.12, .12) * s
    pk = (px, cy - h)
    izq = temblor([(cx - wl, cy), (cx - wl * .55, cy - h * .45), (px - s * .08, cy - h * .86), pk], s * .025, r)
    der = temblor([pk, (px + s * .1, cy - h * .7), (cx + wr * .5, cy - h * .32), (cx + wr, cy)], s * .025, r)
    silueta = trazo(izq) + trazo(der)[0:0]
    cuerpo = trazo(izq + der[1:])
    relleno = f'<path d="{cuerpo}Z" fill="{PAPEL}" stroke="none"/>'
    out = [relleno, f'<path d="{trazo(izq)}" class="g1"/>', f'<path d="{trazo(der)}" class="g1"/>']
    # arista central y rayado de sombra en la ladera derecha
    ar = temblor([pk, (px + s * .04, cy - h * .5), (px - s * .02, cy - h * .18)], s * .02, r)
    out.append(f'<path d="{trazo(ar)}" class="g3"/>')
    n = int(4 + s / 4)
    ray = []
    for i in range(n):
        t = (i + .5) / n
        x0 = px + (cx + wr - px) * t * .95
        y0 = pk[1] + (cy - pk[1]) * t * .95
        x1 = x0 - s * .16 * (1 - t * .4)
        y1 = y0 + s * .2
        y1 = min(y1, cy - .3)
        ray.append(f'M{f(x0)} {f(y0)}L{f(x1 + r.uniform(-.3, .3))} {f(y1)}')
    out.append(f'<path d="{"".join(ray)}" class="g4"/>')
    return ''.join(out)


def volcan(cx, cy, s, r):
    base = montana(cx, cy, s, r)
    top = cy - s * .82
    humo = temblor([(cx, top), (cx - s * .1, top - s * .2), (cx + s * .08, top - s * .35), (cx - s * .05, top - s * .55)], s * .03, r)
    return base + f'<path d="{trazo(humo)}" class="g3"/>'


def arbol(cx, cy, s, r):
    n = r.randint(6, 8)
    rr = s / 2
    pts = []
    for i in range(n):
        a = -math.pi / 2 + i * 2 * math.pi / n + r.uniform(-.15, .15)
        k = rr * r.uniform(.85, 1.1)
        pts.append((cx + math.cos(a) * k, cy - rr + math.sin(a) * k * .9))
    d = f'M{f(pts[0][0])} {f(pts[0][1])}'
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        ox, oy = mx - cx, my - (cy - rr)
        L = math.hypot(ox, oy) or 1
        d += f'Q{f(mx + ox / L * rr * .32)} {f(my + oy / L * rr * .32)} {f(b[0])} {f(b[1])}'
    sombra = []
    for i in range(3):
        a = math.radians(20 + i * 28 + r.uniform(-6, 6))
        x0, y0 = cx + math.cos(a) * rr * .35, cy - rr + math.sin(a) * rr * .35
        sombra.append(f'M{f(x0)} {f(y0)}l{f(math.cos(a) * rr * .5)} {f(math.sin(a) * rr * .5)}')
    tronco = f'M{f(cx)} {f(cy - rr * .15)}L{f(cx + r.uniform(-.2, .2))} {f(cy + rr * .35)}'
    return f'<path d="{d}Z" fill="{PAPEL}" class="g2"/><path d="{"".join(sombra)}{tronco}" class="g4"/>'


def pino(cx, cy, s, r):
    h = s * 1.3
    pts = temblor([(cx - s * .38, cy), (cx, cy - h), (cx + s * .38, cy)], s * .03, r)
    d = trazo(pts)
    ray = ''.join(f'M{f(cx + .4)} {f(cy - h * t)}l{f(s * .25 * t)} {f(s * .18)}' for t in (.25, .45, .65))
    return f'<path d="{d}Z" fill="{PAPEL}" class="g2"/><path d="{ray}M{f(cx)} {f(cy)}v{f(s * .25)}" class="g4"/>'


def colina(cx, cy, s, r):
    w = s * r.uniform(.8, 1.1)
    pts = temblor([(cx - w / 2, cy), (cx - w * .25, cy - s * .32), (cx + w * .05, cy - s * .38), (cx + w * .3, cy - s * .25), (cx + w / 2, cy)], s * .02, r)
    ray = ''.join(f'M{f(cx + w * (.05 + i * .1))} {f(cy - s * (.3 - i * .06))}l{f(s * .05)} {f(s * .14)}' for i in range(3))
    return f'<path d="{trazo(pts)}" class="g2" fill="none"/><path d="{ray}" class="g4"/>'


def roca(cx, cy, s, r):
    out = []
    for k in range(r.randint(1, 3)):
        ox = cx + r.uniform(-.4, .4) * s
        w = s * r.uniform(.25, .45)
        h = w * r.uniform(.6, 1)
        pts = temblor([(ox - w, cy), (ox - w * .7, cy - h * .7), (ox - w * .1, cy - h), (ox + w * .6, cy - h * .6), (ox + w, cy)], w * .08, r)
        out.append(f'<path d="{trazo(pts)}Z" fill="{PAPEL}" class="g2"/><path d="M{f(ox - w * .1)} {f(cy - h)}L{f(ox + w * .2)} {f(cy)}" class="g4"/>')
    return ''.join(out)


def duna(cx, cy, s, r):
    w = s * r.uniform(1, 1.6)
    pts = temblor([(cx - w / 2, cy), (cx - w * .1, cy - s * .22), (cx + w * .2, cy - s * .2), (cx + w / 2, cy + s * .05)], s * .02, r)
    ray = ''.join(f'M{f(cx + w * (.0 + i * .09))} {f(cy - s * (.19 - i * .03))}l{f(s * .03)} {f(s * .12)}' for i in range(4))
    return f'<path d="{trazo(pts)}" class="g3"/><path d="{ray}" class="g5"/>'


def puntos_arena(cx, cy, s, r):
    return ''.join(f'M{f(cx + r.uniform(-s, s))} {f(cy + r.uniform(-s, s))}h.01' for _ in range(6))


def hierba(cx, cy, s, r):
    return ''.join(f'M{f(cx + dx)} {f(cy)}l{f(dx * .4 + r.uniform(-.2, .2))} {f(-s * r.uniform(.5, .9))}' for dx in (-s * .3, 0, s * .3))


def pantano(cx, cy, s, r):
    out = ''.join(f'M{f(cx - s * .6 + i * .2)} {f(cy + i * s * .22)}h{f(s * r.uniform(.6, 1.1))}' for i in range(3))
    return out + hierba(cx + s * .2, cy - .2, s * .6, r)


def hielo(cx, cy, s, r):
    pts = temblor([(cx - s * .5, cy), (cx - s * .25, cy - s * .55), (cx, cy - s * .3), (cx + s * .2, cy - s * .7), (cx + s * .5, cy)], s * .03, r)
    return f'<path d="{trazo(pts)}Z" fill="#f5f6f3" class="g2"/><path d="M{f(cx + s * .2)} {f(cy - s * .7)}L{f(cx + s * .05)} {f(cy)}" class="g4"/>'


def pozo(cx, cy, s, r):
    return (f'<ellipse cx="{f(cx)}" cy="{f(cy - s * .2)}" rx="{f(s * .45)}" ry="{f(s * .2)}" fill="#e3dcc8" class="g2"/>'
            f'<path d="M{f(cx - s * .3)} {f(cy - s * .18)}q{f(s * .3)} {f(s * .14)} {f(s * .6)} 0" class="g4"/>')


def ruina(cx, cy, s, r):
    d = ''.join(f'M{f(cx + dx)} {f(cy)}v{f(-s * r.uniform(.3, .7))}' for dx in (-s * .3, -s * .05, s * .25))
    return f'<path d="{d}M{f(cx - s * .45)} {f(cy)}h{f(s * .9)}" class="g3"/>'


DIBUJO = {'montana': montana, 'volcan': volcan, 'bosque': arbol, 'selva': arbol, 'pinar': pino,
          'colinas': colina, 'rocoso': roca, 'desierto': duna, 'pradera': None, 'estepa': None,
          'pantano': None, 'hielo': hielo, 'pozos': pozo, 'ruinas': ruina}
# separación, tamaño
PARAM = {'montana': (9, 20), 'volcan': (16, 22), 'bosque': (2.6, 3.4), 'selva': (2.8, 3.8), 'pinar': (3, 3.2),
         'colinas': (8, 9), 'rocoso': (6, 5), 'desierto': (12, 14), 'pradera': (7, 2.2), 'estepa': (7, 1.8),
         'pantano': (7, 4), 'hielo': (6, 6), 'pozos': (12, 8), 'ruinas': (16, 5)}
ORDEN = ['montana', 'volcan', 'hielo', 'pozos', 'ruinas', 'rocoso', 'bosque', 'pinar', 'selva', 'colinas',
         'pantano', 'desierto', 'estepa', 'pradera']


def ruido(semilla, celda=26):
    """Ruido de valor suave en [0,1] sobre el mapa: da bordes orgánicos a bosques, desiertos, etc."""
    g = np.random.default_rng(abs(hash(semilla)) % (2 ** 32)).random((H // celda + 3, W // celda + 3)).astype(np.float32)
    im = Image.fromarray(g).resize(((W // celda + 3) * celda, (H // celda + 3) * celda), Image.BICUBIC)
    return np.clip(np.asarray(im)[:H, :W], 0, 1)


def terreno(regs, labs, tierra, excl):
    cfg = json.load(open(os.path.join(AQUI, 'terreno.json')))
    S = T.S
    tierra2 = np.asarray(Image.fromarray(tierra.astype(np.uint8) * 255).resize((W * S, H * S), Image.NEAREST)) > 0
    ocup = np.zeros((H, W), bool)     # ya dibujado
    ocupL = np.zeros((H, W), bool)    # nombres: solo los bosques pasan por debajo
    for x0, y0, x1, y1 in excl:
        ocupL[max(0, int(y0)):int(y1), max(0, int(x0)):int(x1)] = True
    masc = {n: T.mascara_region(d) & tierra2 for n, d in regs.items()}
    cajas = {n: T.caja_principal(m) for n, m in masc.items()}
    items, finos, arboles = [], {'g5': [], 'arena': []}, []
    for e in sorted(cfg['terreno'], key=lambda e: ORDEN.index(e['tipo'])):
        n, t = e['region'], e['tipo']
        m = masc[n]
        bx0, by0, bx1, by1 = cajas[n]
        z = T.ZONAS[e['zona']] if isinstance(e['zona'], str) else e['zona']
        zx0, zy0, zx1, zy1 = bx0 + z[0] * (bx1 - bx0), by0 + z[1] * (by1 - by0), bx0 + z[2] * (bx1 - bx0), by0 + z[3] * (by1 - by0)
        sep, tam = PARAM[t]
        paso = sep / math.sqrt(max(e.get('densidad', 1), .05))
        r = random.Random(f'{n}{t}{e["zona"]}')
        rz = ruido(f'{n}{t}{e["zona"]}')
        parcial = z != [0, 0, 1, 1]
        borde = .22 * min(zx1 - zx0, zy1 - zy0)
        y, fila = zy0 + paso / 2, 0
        while y < zy1:
            x = zx0 + (paso / 2 if fila % 2 else 0)
            while x < zx1:
                px, py = x + r.uniform(-.4, .4) * paso, y + r.uniform(-.4, .4) * paso
                ix, iy = int(px * S), int(py * S)
                if 0 <= ix < W * S and 0 <= iy < H * S and m[iy, ix]:
                    ok = m[iy, max(0, int((px - tam * .45) * S))] and m[iy, min(W * S - 1, int((px + tam * .45) * S))]
                    # borde orgánico: ruido + difuminado hacia los lados de la zona
                    dens = e.get('densidad', 1)
                    pr = min(1, max(0, (rz[int(py), int(px)] - .3 * max(0, 1.1 - dens)) / .25))
                    if parcial:
                        dmin = min(px - zx0, zx1 - px, py - zy0, zy1 - py)
                        pr *= min(1, max(0, dmin / borde))
                    bosque = t in ('bosque', 'selva', 'pinar')
                    libre = not ocup[int(py), int(px)] and (bosque or not ocupL[int(py), int(px)])
                    if ok and libre and r.random() < pr:
                        s = tam * r.uniform(.8, 1.2)
                        if t in ('pradera', 'estepa'):
                            finos['g5'].append(hierba(px, py, s, r))
                        elif t == 'pantano':
                            finos['g5'].append(pantano(px, py, s, r))
                        else:
                            items.append((py, DIBUJO[t](px, py, s, r)))
                            if t in ('bosque', 'selva', 'pinar'):
                                arboles.append((px, py, s))
                            if t == 'desierto':
                                finos['arena'].append(puntos_arena(px, py, s * .6, r))
                        rr = max(0, int(s * (.15 if t in ('bosque', 'selva', 'pinar') else .3)))
                        ocup[max(0, int(py) - rr):int(py) + 1, max(0, int(px) - rr):int(px) + rr + 1] = True
                x += paso
            y += paso * (.6 if t == 'montana' else .87)
            fila += 1
    items.sort(key=lambda a: a[0])
    capa = ['<g id="capa-terreno">',
            f'<path d="{"".join(finos["g5"])}" class="g5"/>',
            f'<path d="{"".join(finos["arena"])}" stroke="{GRAF}" stroke-opacity=".55" stroke-width=".55" stroke-linecap="round"/>']
    capa.append(A.contorno_bosques(arboles, W, H, G))
    capa += [it[1] for it in items]
    capa.append('</g>')
    print('elementos', len(items), 'trazos finos', len(finos['g5']))
    return '\n'.join(capa), cfg, masc, cajas


def costa_lapiz(tierra):
    """Costa a mano (dos pasadas) y líneas de agua paralelas a la costa."""
    UP = 3
    im = Image.fromarray((tierra * 255).astype(np.uint8)).resize((W * UP, H * UP), Image.BILINEAR).filter(ImageFilter.GaussianBlur(1.2 * UP))
    fld = np.asarray(im).astype(float) / 255
    lazos = G.contornos(fld, .5, 4 * UP * UP, tol=.8)
    r = random.Random(5)
    p1, p2 = [], []
    for l in lazos:
        pts = [((x - 2) / UP, (y - 2) / UP) for x, y in l]
        p1.append(trazo(temblor(pts, .12, r), True))
        p2.append(trazo(temblor(pts, .35, r), True))
    # líneas de agua: distancia a la costa
    d, k = G.distancia(tierra)
    big = np.asarray(Image.fromarray(d.astype(np.float32)).resize((W, H), Image.BILINEAR))
    agua = []
    for i, cota in enumerate([2.2, 4.6, 7.4, 11, 16, 23]):
        for l in G.contornos(-big, -cota, 30, tol=.9):
            pts = [(x - 2, y - 2) for x, y in l]
            # trazo discontinuo: tramos sueltos, cada vez más cortos y separados
            seg, out = [], []
            for j, p in enumerate(pts):
                seg.append(p)
                if len(seg) > r.randint(4, 12) - i:
                    if r.random() > .15 + i * .1:
                        out.append(trazo(temblor(seg, .2, r)))
                    seg = [p]
            agua.append((i, ''.join(out)))
    return ''.join(p1), ''.join(p2), agua, big


def main():
    ventana = [float(v) for v in sys.argv[1:5]] if len(sys.argv) >= 5 else None
    mask, lagos, blanco, png = G.tierra()
    regs_l, labs = G.regiones()
    regs = {n: d for n, d, _ in regs_l}
    area = {n: a for n, d, a in regs_l}
    tam = {n: max(16, min(40, math.sqrt(a) * .2)) for n, a in area.items()}
    excl = []
    for n in regs:
        x, y = labs[n]
        ancho = len(n) * (11 if area[n] > 9000 else 7.5)
        excl.append((x - ancho / 2, y - 2, x + ancho / 2, y + 18))
        sz = tam[n] * .7
        excl.append((x - sz / 2 - 1, y - sz - 8, x + sz / 2 + 1, y - 3))
    ter, cfg, masc, cajas = terreno(regs, labs, mask, excl)
    c1, c2, agua, big = costa_lapiz(mask)
    lago_d = G.costa(lagos, 6 * G.UP * G.UP) if lagos.any() else ''
    blanco_d = G.costa(blanco)

    o = [f'''<defs>
<filter id="luzArteria" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.6"/></filter>
<filter id="luzSuave" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation=".7"/></filter>
<filter id="grano" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency="1.4" numOctaves="2" seed="3"/>
  <feColorMatrix type="matrix" values="0 0 0 0 .24  0 0 0 0 .22  0 0 0 0 .2  0 0 0 -1.2 .9"/>
</filter>
<filter id="manchas" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency=".008" numOctaves="3" seed="9"/>
  <feColorMatrix type="matrix" values="0 0 0 0 .55  0 0 0 0 .45  0 0 0 0 .3  0 0 0 .5 -.12"/>
</filter>
<pattern id="rayado-hondo" width="2.4" height="2.4" patternUnits="userSpaceOnUse" patternTransform="rotate(-38)">
  <line x1="0" y1="0" x2="0" y2="2.4" stroke="{GRAF}" stroke-opacity=".2" stroke-width=".35"/>
</pattern>
<pattern id="rayado-medio" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="rotate(-38)">
  <line x1="0" y1="0" x2="0" y2="4" stroke="{GRAF}" stroke-opacity=".14" stroke-width=".3"/>
</pattern>
<path id="lagos" d="{lago_d}"/>
<path id="lago-blanco" d="{blanco_d}"/>
<path id="costaL" d="{c1}"/>
{''.join(f'<path id="r-{G.slug(n)}" d="{d}"/>' for n, d in regs.items())}
<clipPath id="clipTierra"><use href="#costaL"/></clipPath>
</defs>''']
    o.append(f'<rect x="-300" y="-300" width="{W + 600}" height="{H + 600}" fill="{MAR}"/>')
    # profundidad: rayado más denso cuanto más lejos de la costa
    hondo = G.contornos(-big, -60, 20, tol=1.5)
    medio = G.contornos(-big, -30, 20, tol=1.5)
    def evenodd(lazos):
        return ''.join(trazo([(x - 2, y - 2) for x, y in l], True) for l in lazos)
    o.append('<g id="capa-profundidad">'
             f'<path d="M-300 -300H{W + 300}V{H + 300}H-300Z{evenodd(medio)}" fill="url(#rayado-medio)" fill-rule="evenodd"/>'
             f'<path d="M-300 -300H{W + 300}V{H + 300}H-300Z{evenodd(hondo)}" fill="url(#rayado-hondo)" fill-rule="evenodd"/>'
             + ''.join(f'<path d="{d}" fill="none" stroke="{GRAF}" stroke-opacity="{.55 - i * .07:.2f}" stroke-width="{.42 - i * .04:.2f}" stroke-linecap="round"/>' for i, d in agua)
             + '</g>')
    # aguada de color muy suave
    o.append(f'<use href="#costaL" fill="{PAPEL}"/>')
    o.append('<g id="capa-color" clip-path="url(#clipTierra)">')
    for n, d in regs.items():
        x, y = labs[n]
        rgb = png[int(y), int(x)]
        o.append(f'<use href="#r-{G.slug(n)}" fill="#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}" fill-opacity=".09"/>')
    o.append('</g>')
    o.append(f'<g id="capa-fronteras" clip-path="url(#clipTierra)" fill="none" stroke="{GRAF}" stroke-opacity=".38" stroke-width=".5" stroke-dasharray="3 1.4 .6 1.4">'
             + ''.join(f'<use href="#r-{G.slug(n)}"/>' for n in regs) + '</g>')
    o.append(f'<g id="capa-costa" fill="none" stroke="{GRAF}" stroke-linejoin="round">'
             f'<use href="#lagos" fill="#f3f4f1" stroke-width=".5"/><use href="#lago-blanco" fill="#fbf9f3" stroke-width=".55"/>'
             f'<path d="{c2}" stroke-opacity=".35" stroke-width=".45"/><use href="#costaL" stroke-opacity=".9" stroke-width=".75"/></g>')
    o.append(ter)
    rios_defs, rios_capa = A.rios(cfg, mask, blanco, W, H)
    o[0] = o[0].replace('</defs>', rios_defs + '\n</defs>')
    o.append(rios_capa)
    # zonas extasiadas
    ze = ['<g id="capa-extasiadas">']
    for e in cfg['extasiadas']:
        n = e['region']
        bx0, by0, bx1, by1 = cajas[n]
        x, y = bx0 + e['punto'][0] * (bx1 - bx0), by0 + e['punto'][1] * (by1 - by0)
        m = masc[n]
        if not m[int(y * T.S), int(x * T.S)]:
            yy, xx = np.nonzero(m)
            i = np.argmin((xx / T.S - x) ** 2 + (yy / T.S - y) ** 2)
            x, y = xx[i] / T.S, yy[i] / T.S
        rays = ''.join(f'M{f(x + math.cos(a) * 2.2)} {f(y + math.sin(a) * 2.2)}L{f(x + math.cos(a) * (4.6 if k % 2 == 0 else 3.4))} {f(y + math.sin(a) * (4.6 if k % 2 == 0 else 3.4))}'
                       for k, a in enumerate([j * math.pi / 6 for j in range(12)]))
        ze.append(f'<g class="ze"><circle cx="{f(x)}" cy="{f(y)}" r="1.6" fill="none" stroke="#5b2a78" stroke-width=".45"/>'
                  f'<path d="{rays}" stroke="#5b2a78" stroke-width=".35" stroke-linecap="round"/><text class="ze-lab" x="{f(x)}" y="{f(y + 8)}">{e["nombre"]}</text></g>')
    ze.append('</g>')
    o.append('\n'.join(ze))
    # Arterias: trazo fino discontinuo
    # Arterias de luz: rectas, con halo azul suave, trazo discontinuo y un nodo en cada extremo
    art = G.arterias()
    lineas = ''.join(f'M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}' for a, b in art)
    nodos = ''.join(f'<circle cx="{f(p[0])}" cy="{f(p[1])}" r="2.3"/>' for a, b in art for p in (a, b))
    o.append('<g id="capa-arterias" fill="none" stroke-linecap="round">'
             f'<path d="{lineas}" stroke="#5fb0d6" stroke-opacity=".28" stroke-width="3.6"/>'
             f'<path d="{lineas}" stroke="#1f5f80" stroke-opacity=".9" stroke-width="1" stroke-dasharray="5 2.5"/>'
             f'<g fill="#fdfcf9" stroke="#1f5f80" stroke-width=".8">{nodos}</g></g>')
    # símbolos y nombres
    sprite = open(os.path.join(G.RAIZ, 'ilustraciones/simbolos-regiones/simbolos.svg')).read()
    sprite = sprite.replace('<svg xmlns="http://www.w3.org/2000/svg" style="display:none">', '<defs>').replace('</svg>', '</defs>')
    emb = re.search(r'd="([^"]+)"', open(os.path.join(G.RAIZ, 'ilustraciones/simbolos-regiones/svg/aniradnam.svg')).read()).group(1)
    sprite = sprite.replace('</defs>', f'<symbol id="sim-aniradnam" viewBox="0 0 841.89 862.19"><path fill="currentColor" d="{emb}"/></symbol></defs>')
    o.insert(1, sprite)
    alias = {'imperio-nurn': 'nurn'}
    o.append(f'<g id="capa-simbolos" color="{GRAF}" opacity=".7">')
    for n in regs:
        x, y = labs[n]
        s = tam[n] * .7
        o.append(f'<use class="sim" href="#sim-{alias.get(G.slug(n), G.slug(n))}" x="{f(x - s / 2)}" y="{f(y - s - 6)}" width="{f(s)}" height="{f(s)}"/>')
    o.append('</g><g id="etiquetas">')
    for n in regs:
        x, y = labs[n]
        cls = 'lab big' if area[n] > 9000 else 'lab'
        o.append(f'<text class="{cls}" x="{f(x)}" y="{f(y + 6)}">{n.upper() if area[n] > 9000 else n}</text>')
    o.append('</g>')
    # adornos: rosa de los vientos, cartucho, tierras sin cartografiar, marco
    o.append('<g id="capa-adornos">' + A.rosa(92, 118, 44) + A.cartucho(36, 1068, 205, 140, 'ANIRA', 'el continente y sus reinos')
             + '<text x="515" y="1050" class="incognita">Tierras no cartografiadas</text>' + A.marco(W, H) + '</g>')
    # grano del papel por encima de todo


    estilo = f'''<style>
.g1{{fill:none;stroke:{GRAF};stroke-width:.55;stroke-linecap:round;stroke-linejoin:round;stroke-opacity:.92}}
.g2{{stroke:{GRAF};stroke-width:.32;stroke-linejoin:round;stroke-opacity:.85}}
.g3{{fill:none;stroke:{GRAF};stroke-width:.35;stroke-linecap:round;stroke-opacity:.75}}
.g4{{fill:none;stroke:{GRAF};stroke-width:.25;stroke-linecap:round;stroke-opacity:.6}}
.g5{{fill:none;stroke:{GRAF};stroke-width:.22;stroke-linecap:round;stroke-opacity:.5}}
.lab{{font-family:"IM Fell English SC","IM Fell English",Georgia,serif;font-size:7px;fill:#8c2f22;stroke:{PAPEL};stroke-width:2px;paint-order:stroke;text-anchor:middle;dominant-baseline:middle;letter-spacing:.06em}}
.lab.big{{font-size:12px;letter-spacing:.32em}}

.rio-lab{{font-family:"IM Fell English",Georgia,serif;font-style:italic;font-size:4.6px;fill:#2f4f63;stroke:{PAPEL};stroke-width:1.3px;paint-order:stroke;letter-spacing:.08em}}
.rosa-lab{{font-family:"IM Fell English SC",Georgia,serif;font-size:9px;fill:{GRAF};text-anchor:middle}}
.titulo{{font-family:"IM Fell English SC",Georgia,serif;font-size:34px;fill:#8c2f22;text-anchor:middle;letter-spacing:.32em}}
.subtitulo{{font-family:"IM Fell English",Georgia,serif;font-style:italic;font-size:9.5px;fill:{GRAF};text-anchor:middle;letter-spacing:.04em}}
.incognita{{font-family:"IM Fell English",Georgia,serif;font-style:italic;font-size:13px;fill:{GRAF};fill-opacity:.55;text-anchor:middle;letter-spacing:.22em}}
.ze-lab{{font-family:"IM Fell English",Georgia,serif;font-style:italic;font-size:4.2px;fill:#5b2a78;stroke:{PAPEL};stroke-width:1.4px;paint-order:stroke;text-anchor:middle}}
</style>'''
    cuerpo = '\n'.join(o)
    open(os.path.join(AQUI, 'lapiz-capas.svg'), 'w').write(estilo + '\n' + cuerpo)
    vb = f'{ventana[0]} {ventana[1]} {ventana[2] - ventana[0]} {ventana[3] - ventana[1]}' if ventana else f'0 0 {W} {H}'
    open(os.path.join(AQUI, 'lapiz.svg'), 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{W * 2}" height="{H * 2}">\n{estilo}\n{cuerpo}\n</svg>\n')
    print('KB', os.path.getsize(os.path.join(AQUI, 'lapiz.svg')) // 1024)


if __name__ == '__main__':
    main()
