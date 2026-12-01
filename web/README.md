# Aniradnam: web privada del mundo de Eris

Web en Astro que lee el canon directamente de `../canon/`, sin copiarlo. Está marcada como `noindex`.

```bash
cd web && npm install && npm run dev   # http://localhost:4321
```

- **Secciones**: mapa a lápiz (`/mapa`), Silmaritas, regiones, razas, personajes, sistemas y lugares.
- **Datos**:
  - Fichas de región: `draft/artifact-mapa-deengar/_fichas.json` (sale de `_generar.py`).
  - Capas del mapa: `ilustraciones/mapa-atlas/lapiz-capas.svg` y `regiones.json` (salen de `lapiz.py`).
  - Silmaritas: `src/lib/silmaritas.ts`.
- **Imágenes**: `scripts/sync.mjs` copia a `public/` los símbolos, las imágenes de vaugar y las de la wiki antes de `dev` y `build`. Esas carpetas no van a git.
- **Enlaces**: los `[[...]]` de Obsidian del canon se convierten en enlaces de la web (`src/lib/wikilinks.mjs`).

## Publicación

Está en **https://aniradnam.vercel.app**, en la cuenta personal de Vercel (`mlainas-projects`, nunca en la de edit). Es estática y lleva `noindex`. Para actualizarla:

```bash
npm run build && cp -R dist /tmp/aniradnam && cd /tmp/aniradnam && npx vercel deploy --prod --yes --scope mlainas-projects
```

(El proyecto de Vercel se llama `aniradnam`. Si se despliega desde una copia de `dist/` con otro nombre de carpeta, se crearía un proyecto nuevo.)
