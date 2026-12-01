import json, sys
sys.path.insert(0, '.')
from _regiones import R
p = json.load(open('_parts.json'))
gal = json.load(open('_galeria.json'))
for n, d in R.items():
    d['simbolo'] = gal.get(n, {}).get('simbolo')
    d['imagenes'] = gal.get(n, {}).get('imagenes', [])
print('sin galería:', [n for n in R if n not in gal])
t = open('_plantilla.html').read()
import re as _re
A = '../../ilustraciones/mapa-atlas/'
capas = open(A + 'capas.svg').read()
regs = json.load(open(A + 'regiones.json'))
encima = ''
for gid in ('capa-simbolos', 'etiquetas'):
    m = _re.search(r'<g id="' + gid + r'".*?</g>', capas, _re.S)
    encima += m.group(0) + '\n'; capas = capas.replace(m.group(0), '')
paths = ''.join(f'<path class="reg" d="{d}"><title>{n}</title></path>' for n, d in regs.items())
t = (t.replace('@@ATLAS@@', capas).replace('@@ENCIMA@@', encima).replace('@@PATHS@@', paths)
      .replace('@@DEENGAR@@', regs['Deengar'])
      .replace('@@DATA@@', json.dumps(R, ensure_ascii=False)))
open('index.html', 'w').write(t)
import re
names = re.findall(r'<title>([^<]*)</title>', p['paths'])
print('faltan datos:', [n for n in names if n not in R], 'sobran:', [n for n in R if n not in names])
bad = [(n, v) for n, d in R.items() for v in d['vecinos'] if v not in R]
print('vecinos sin región:', bad)
