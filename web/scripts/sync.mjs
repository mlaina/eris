// Copia a public/ las imágenes que viven en el resto del repo, para no duplicarlas en git.
import { cpSync, mkdirSync, rmSync } from 'node:fs';
import { resolve } from 'node:path';

const raiz = resolve(import.meta.dirname, '..', '..');
const pub = resolve(import.meta.dirname, '..', 'public');
const copias = [
  ['ilustraciones/simbolos-regiones/svg', 'simbolos'],
  ['draft/referencias-marcos/vaugar', 'vaugar'],
  ['draft/artifact-mapa-deengar/img', 'wiki'],
];
for (const [desde, hasta] of copias) {
  rmSync(resolve(pub, hasta), { recursive: true, force: true });
  mkdirSync(resolve(pub, hasta), { recursive: true });
  cpSync(resolve(raiz, desde), resolve(pub, hasta), { recursive: true });
}
console.log('imágenes sincronizadas en public/');
