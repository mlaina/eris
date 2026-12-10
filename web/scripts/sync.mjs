// Copia a public/ las imágenes que viven en el resto del repo, para no duplicarlas en git.
import { cpSync, mkdirSync, rmSync, readFileSync, writeFileSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

// import.meta.dirname solo existe desde Node 20.11
const aqui = import.meta.dirname ?? dirname(fileURLToPath(import.meta.url));

const raiz = resolve(aqui, '..', '..');
const pub = resolve(aqui, '..', 'public');
const copias = [
  ['ilustraciones/simbolos-regiones/svg', 'simbolos'],
  ['draft/referencias-marcos/vaugar', 'vaugar'],
  ['draft/artifact-mapa-deengar/img', 'wiki'],
  ['draft/referencias-marcos/aniradle/retratos', 'figuras'],
  ['ilustraciones/silmaritas', 'retratos-silmaritas'],
];
for (const [desde, hasta] of copias) {
  rmSync(resolve(pub, hasta), { recursive: true, force: true });
  mkdirSync(resolve(pub, hasta), { recursive: true });
  cpSync(resolve(raiz, desde), resolve(pub, hasta), { recursive: true });
}
// el juego Aniradle (de Javo): su HTML con la capa de estilo de la web añadida, para incrustarlo en /aniradle
rmSync(resolve(pub, 'aniradle'), { recursive: true, force: true });
mkdirSync(resolve(pub, 'aniradle'), { recursive: true });
const juego = readFileSync(resolve(raiz, 'draft/referencias-marcos/aniradle/aniradle.html'), 'utf8');
const tema = readFileSync(resolve(aqui, 'aniradle-tema.css'), 'utf8');
const fuentes = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;1,400&family=IM+Fell+English+SC&display=swap">';
// nombres corregidos por Marcos respecto al juego original
const juegoCorregido = juego.replace('"n": "Ursa"', '"n": "Tyrus"');
writeFileSync(resolve(pub, 'aniradle/juego.html'), juegoCorregido.replace('</head>', `${fuentes}<style>${tema}</style></head>`));
console.log('imágenes sincronizadas en public/');
