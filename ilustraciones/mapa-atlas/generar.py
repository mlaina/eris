"""Atlas de Anira por capas, en SVG.

Fuentes:
  draft/artifact-mapa-deengar/mapa-base.png  recorte 1:1 de canon/lugares/mapa.png (860x1250): costa y lagos
  draft/artifact-mapa-deengar/_parts.json    regiones (de los ids de mapa.svg) y puntos de etiqueta
  mapa.svg, capa «arterias»                  las 10 Arterias de luz dibujadas en el mapa
  ilustraciones/simbolos-regiones/           símbolos vectorizados

La profundidad del mar NO es canon: se calcula por distancia a la costa (plataforma
cerca de tierra, fondo lejos). Sirve de base visual hasta que haya batimetría propia.

Salida:
  atlas.svg         mapa completo, autónomo
  capas.svg         solo el contenido por capas (sin <svg> exterior), para incrustarlo en el artifact
"""
import json, math, os, re, sys
import numpy as np
from PIL import Image, ImageFilter

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(RAIZ, 'ilustraciones', 'simbolos-regiones'))
import vectorizar as V  # marching squares y simplificación
sys.path.insert(0, AQUI)
import terreno as T

W, H = 860, 1250
UP = 2                     # sobremuestreo para la costa
MAR = np.array([48, 48, 48])
COTAS = [6, 16, 32, 55, 85, 125]   # distancias a la costa (px) de cada línea batimétrica

# Paleta del atlas
TINTA = '#3b2f24'
PAPEL = '#efe3c6'
MAR_COLORES = ['#cfdcd6', '#b6cbc8', '#9cb7b7', '#83a2a6', '#6b8c94', '#577783']  # de costa a fondo
FONDO = '#466472'


def slug(s):
    import unicodedata
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def suave(lazos, esc, off, esquina=60):
    V.ESQUINA = esquina
    return ''.join(V.a_bezier(l, esc, off) for l in lazos)


LAGO_KOVAX = (470, 505)   # punto dentro del mar interior de la Liga Kovax: el lago blanco (canon: Loroa)


def tierra():
    """Devuelve (tierra, lagos, lago_blanco, png). Los lagos son mar que no conecta con el océano."""
    from PIL import ImageDraw
    a = np.asarray(Image.open(os.path.join(RAIZ, 'draft/artifact-mapa-deengar/mapa-base.png')).convert('RGB')).astype(int)
    mar = np.sqrt(((a - MAR) ** 2).sum(-1)) < 14
    im = Image.fromarray(np.where(mar, 255, 0).astype(np.uint8)).copy()
    for x, y in [(x, 0) for x in range(0, W, 10)] + [(x, H - 1) for x in range(0, W, 10)] + \
                [(0, y) for y in range(0, H, 10)] + [(W - 1, y) for y in range(0, H, 10)]:
        if im.getpixel((x, y)) == 255:
            ImageDraw.floodfill(im, (x, y), 128)
    v = np.asarray(im)
    ys, xs = np.nonzero(v == 255)
    k = np.argmin((xs - LAGO_KOVAX[0]) ** 2 + (ys - LAGO_KOVAX[1]) ** 2)
    ImageDraw.floodfill(im, (int(xs[k]), int(ys[k])), 200)
    v = np.asarray(im)
    oceano = v == 128
    blanco = v == 200
    lagos = v == 255
    return ~oceano, lagos, blanco, a


def contornos(campo, nivel, area_min, tol=0.6):
    f = np.pad(campo - nivel, 2, constant_values=-1)
    lazos = [l for l in V.marching(f) if abs(V.area(l)) > area_min]
    return [V.simplificar(l, tol) for l in lazos]


def costa(mask, area_min=3 * UP * UP):
    im = Image.fromarray((mask * 255).astype(np.uint8)).resize((W * UP, H * UP), Image.BILINEAR)
    im = im.filter(ImageFilter.GaussianBlur(1.1 * UP))
    f = np.asarray(im).astype(float) / 255
    lazos = contornos(f, 0.5, area_min, tol=1.0)
    return suave(lazos, 1 / UP, 2)


def distancia(mask):
    """Distancia euclídea (px) de cada punto de mar a la tierra, a 1/4 de resolución."""
    k = 4
    m = np.asarray(Image.fromarray((mask * 255).astype(np.uint8)).resize((W // k + 1, H // k + 1), Image.BOX)) > 60
    h, w = m.shape
    # borde de tierra
    b = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1))
    pts = np.argwhere(b).astype(float)
    yy, xx = np.mgrid[0:h, 0:w]
    q = np.stack([yy.ravel(), xx.ravel()], 1).astype(float)
    d = np.full(len(q), np.inf)
    for i in range(0, len(pts), 40):
        p = pts[i:i + 40]
        dd = ((q[:, None, :] - p[None, :, :]) ** 2).sum(-1).min(1)
        d = np.minimum(d, dd)
    d = np.sqrt(d).reshape(h, w) * k
    d[m] = 0
    return d, k


def batimetria(mask):
    d, k = distancia(mask)
    # subir a resolución de trabajo
    big = np.asarray(Image.fromarray(d.astype(np.float32), ).resize((W, H), Image.BILINEAR))
    capas = []
    for cota, color in zip(reversed(COTAS), reversed(MAR_COLORES)):
        # zona a menos de `cota` de tierra -> se rellena con un color más claro
        lazos = contornos(-big, -cota, 20, tol=1.6)
        capas.append((cota, color, suave(lazos, 1, 2)))
    return capas


def regiones():
    p = json.load(open(os.path.join(RAIZ, 'draft/artifact-mapa-deengar/_parts.json')))
    out = []
    for m in re.finditer(r'<path class="reg[^"]*" d="([^"]*)"><title>([^<]*)</title>', p['paths']):
        d, n = m.group(1), m.group(2)
        sub = [np.array([[float(v) for v in xy.split(',')] for xy in s.strip().split()]) for s in d.replace('Z', '').split('M') if s.strip()]
        area = sum(abs(V.area(s)) for s in sub)
        simp = [V.simplificar(s, 0.45) for s in sub if len(s) > 3]
        d = ''.join('M' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in s) + 'Z' for s in simp if len(s) >= 3)
        out.append((n, d, area))
    labs = {t: (float(x), float(y)) for x, y, t in re.findall(r'x="([\d.]+)" y="([\d.]+)">([^<]+)<', p['labels'])}
    return out, labs


def arterias():
    s = open(os.path.join(RAIZ, 'mapa.svg')).read()
    seg = s[s.find('inkscape:label="arterias"'):s.find('inkscape:label="fronteras"')]
    lineas = []
    for d in re.findall(r'<path[^>]*?\sd="([^"]*)"', seg, re.S):
        nums = [float(x) for x in re.findall(r'-?[\d.]+', d)]
        x0, y0 = nums[0], nums[1]
        ex, ey = nums[-2], nums[-1]
        if d.strip()[0] == 'm':
            ex, ey = x0 + ex, y0 + ey
        f = lambda x, y: ((x + 2000) * 0.25 - 640, y * 0.25 - 120)
        lineas.append((f(x0, y0), f(ex, ey)))
    return lineas


def costa_vector():
    """La costa vectorial de mapa.svg (capa «dibujo»), en coordenadas del recorte 860x1250."""
    s = open(os.path.join(RAIZ, 'mapa.svg')).read()
    seg = s[s.find('inkscape:label="dibujo"'):s.find('inkscape:label="politico"')]
    d = max(re.findall(r'\sd="([^"]*)"', seg), key=len)
    d = re.sub(r'\s+', ' ', d)
    return re.sub(r'-?\d+\.\d+', lambda m: f'{float(m.group(0)):.1f}'.rstrip('0').rstrip('.'), d)


def color_region(a, x, y):
    r = a[max(0, min(H - 1, int(y))), max(0, min(W - 1, int(x)))]
    papel = np.array([0xef, 0xe3, 0xc6])
    c = (0.26 * r + 0.74 * papel).astype(int)
    return '#%02x%02x%02x' % tuple(c)


def main():
    mask, lagos, blanco, png = tierra()
    d_costa = costa(mask)          # tierra con lagos incluidos: los lagos se pintan encima
    d_lagos = costa(lagos, 6 * UP * UP) if lagos.any() else ''
    d_blanco = costa(blanco)
    bati = batimetria(mask)
    regs, labs = regiones()
    tam = {n: max(13, min(44, math.sqrt(area) * 0.24)) for n, d, area in regs}
    excl = []
    for n, d, area in regs:
        x, y = labs[n]
        ancho = len(n) * (7.6 if area > 9000 else 6.2)
        excl.append((x - ancho / 2, y + 2, x + ancho / 2, y + 15))
        excl.append((x - tam[n] / 2, y - tam[n] - 3, x + tam[n] / 2, y - 3))
    t_defs, t_capa, t_costas, t_ze = T.generar({n: d for n, d, _ in regs}, labs, mask, excl)
    d_vec = costa_vector()
    sprite = open(os.path.join(RAIZ, 'ilustraciones/simbolos-regiones/simbolos.svg')).read()
    sprite = sprite.replace('<svg xmlns="http://www.w3.org/2000/svg" style="display:none">', '').replace('</svg>', '')
    sim_ids = set(re.findall(r'id="sim-([^"]+)"', sprite))
    alias = {'imperio-nurn': 'nurn'}

    o = []
    o.append(f'''<defs>
  <filter id="papel" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="7" result="n"/>
    <feColorMatrix in="n" type="matrix" values="0 0 0 0 .23  0 0 0 0 .18  0 0 0 0 .12  0 0 0 .09 0" result="g"/>
    <feComposite in="g" in2="SourceGraphic" operator="in" result="gg"/>
    <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="gg"/></feMerge>
  </filter>
  <path id="costa" d="{d_vec}" transform="matrix(.25 0 0 .25 -140 -120)" fill-rule="nonzero" clip-rule="nonzero"/>
  {t_defs}
  <path id="lagos" d="{d_lagos}"/>
  <path id="lago-blanco" d="{d_blanco}"/>
  <radialGradient id="leche" cx=".45" cy=".4" r=".7"><stop offset="0" stop-color="#fbfaf5"/><stop offset=".7" stop-color="#eeece3"/><stop offset="1" stop-color="#ddd9cc"/></radialGradient>
  {''.join(f'<path id="bati-{c}" d="{d}"/>' for c, _, d in bati)}
  {''.join(f'<path id="r-{slug(n)}" d="{d}"/>' for n, d, _ in regs)}
  <clipPath id="clipTierra"><use href="#costa"/></clipPath>
  <pattern id="rayado" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
    <line x1="0" y1="0" x2="0" y2="6" stroke="{TINTA}" stroke-opacity=".16" stroke-width="1"/>
  </pattern>
  {sprite}
</defs>''')
    # 1. Mar y profundidad
    o.append(f'<g id="capa-mar"><rect x="-200" y="-200" width="{W + 400}" height="{H + 400}" fill="{MAR_COLORES[0]}"/></g>')
    o.append('<g id="capa-profundidad">')
    o.append(f'<rect x="-200" y="-200" width="{W + 400}" height="{H + 400}" fill="{FONDO}"/>')
    for cota, color, d in bati:
        o.append(f'<use href="#bati-{cota}" fill="{color}" fill-rule="evenodd"/>')
    o.append('<g fill="none" stroke="#f4f1e6" stroke-opacity=".35" stroke-width=".6">')
    for cota, color, d in bati:
        o.append(f'<use href="#bati-{cota}"/>')
    o.append('</g></g>')
    # 2. Tierra
    o.append(f'<g id="capa-tierra" filter="url(#papel)"><use href="#costa" fill="{PAPEL}"/>'
             f'<use href="#costa" fill="url(#rayado)"/></g>')
    # 3. Color de cada región (recortado a la costa)
    o.append('<g id="capa-color" clip-path="url(#clipTierra)" filter="url(#papel)">')
    for n, d, _ in regs:
        x, y = labs[n]
        o.append(f'<use href="#r-{slug(n)}" fill="{color_region(png, x, y)}"/>')
    o.append('</g>')
    # 4. Fronteras y costa
    o.append(f'<g id="capa-fronteras" clip-path="url(#clipTierra)" fill="none" stroke="{TINTA}" stroke-opacity=".32" stroke-width=".6" stroke-dasharray="2.5 2">')
    for n, d, _ in regs:
        o.append(f'<use href="#r-{slug(n)}"/>')
    o.append('</g>')
    o.append(f'<g id="capa-costa" stroke="{TINTA}" stroke-linejoin="round" fill-rule="evenodd">'
             f'<use href="#lagos" fill="{MAR_COLORES[1]}" stroke-width=".9"/>'
             f'<use href="#lago-blanco" fill="url(#leche)" stroke-width=".9"/>'
             f'<use href="#costa" fill="none" stroke-width="5"/></g>')
    o.append(t_costas)
    o.append(t_capa)
    o.append(t_ze)
    # 5. Arterias
    o.append('<g id="capa-arterias" fill="none" stroke-linecap="round">')
    for (x0, y0), (x1, y1) in arterias():
        o.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#4fb3d9" stroke-opacity=".25" stroke-width="4"/>'
                 f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#1f6f99" stroke-width="1.2" stroke-dasharray="6 3"/>'
                 f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="2.4" fill="#1f6f99"/><circle cx="{x1:.1f}" cy="{y1:.1f}" r="2.4" fill="#1f6f99"/>')
    o.append('</g>')
    # 6. Símbolos
    o.append(f'<g id="capa-simbolos" color="{TINTA}">')
    for n, d, area in regs:
        s = tam[n]
        sid = alias.get(slug(n), slug(n))
        if sid not in sim_ids:
            continue
        x, y = labs[n]
        o.append(f'<use class="sim" data-region="{n}" href="#sim-{sid}" x="{x - s / 2:.1f}" y="{y - s - 3:.1f}" width="{s:.1f}" height="{s:.1f}" opacity=".82"/>')
    o.append('</g>')
    # 7. Nombres
    o.append('<g id="etiquetas">')
    for n, d, area in regs:
        x, y = labs[n]
        cls = 'lab big' if area > 9000 else 'lab'
        o.append(f'<text class="{cls}" x="{x:.0f}" y="{y + 8:.0f}">{n}</text>')
    o.append('</g>')

    json.dump({n: d for n, d, _ in regs}, open(os.path.join(AQUI, 'regiones.json'), 'w'), ensure_ascii=False)
    capas = '\n'.join(o)
    open(os.path.join(AQUI, 'capas.svg'), 'w').write(capas)
    estilo = f'''<style>
  .lab{{font-family:"Spectral SC",Georgia,serif;font-weight:600;font-size:11px;fill:{TINTA};stroke:{PAPEL};stroke-width:3px;paint-order:stroke;text-anchor:middle;dominant-baseline:middle;letter-spacing:.04em}}
  .lab.big{{font-size:14px}}
  .ze-lab{{font-family:"Spectral",Georgia,serif;font-style:italic;font-size:6px;fill:#5b2a78;stroke:{PAPEL};stroke-width:2px;paint-order:stroke;text-anchor:middle}}
</style>'''
    marco = f'<rect x="4" y="4" width="{W - 8}" height="{H - 8}" fill="none" stroke="{TINTA}" stroke-width="1.5"/><rect x="9" y="9" width="{W - 18}" height="{H - 18}" fill="none" stroke="{TINTA}" stroke-width=".6"/>'
    open(os.path.join(AQUI, 'atlas.svg'), 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n{estilo}\n{capas}\n{marco}\n</svg>\n')
    print('regiones', len(regs), 'arterias', len(arterias()), 'KB', os.path.getsize(os.path.join(AQUI, 'atlas.svg')) // 1024)


if __name__ == '__main__':
    main()
