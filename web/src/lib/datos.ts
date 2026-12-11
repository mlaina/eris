import fichasJson from '../../../draft/artifact-mapa-deengar/_fichas.json';
import aniradleJson from '../../../draft/referencias-marcos/aniradle/personajes.json';
import { existsSync } from 'node:fs';
import { resolve } from 'node:path';
import { silmaritas, retratoSilmarita } from './silmaritas';

export type Ficha = {
  nombre: string; pos: string; color: string; vecinos: string[]; lead: string; puntos: string[];
  archivo: string | null; aviso: string | null; simbolo: string | null; imagenes: [string, number, number][];
  terreno: { tipo: string; zona: unknown; densidad: number; fuente: string }[];
  extasiadas: { nombre: string; fuente: string }[];
};

export const slug = (s: string) =>
  s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

export const fichas = Object.values(fichasJson as Record<string, Ficha>)
  .map((f) => ({ ...f, lead: sinTrama(f.lead), puntos: f.puntos.map(sinTrama).filter(Boolean), aviso: f.aviso,
                 terreno: f.terreno.map((t) => ({ ...t, fuente: sinTrama(t.fuente) })), extasiadas: f.extasiadas.map((z) => ({ ...z, fuente: sinTrama(z.fuente) })) }))
  .sort((a, b) => a.nombre.localeCompare(b.nombre, 'es'));
export const fichaPorSlug = Object.fromEntries(fichas.map((f) => [slug(f.nombre), f]));

// rutas de imágenes ya copiadas a public/ por scripts/sync.mjs
export const simboloDe = (f: Ficha) => `/simbolos/${slug(f.nombre) === 'imperio-nurn' ? 'nurn' : slug(f.nombre)}.svg`;
export const imagenWiki = (ruta: string) => '/wiki/' + ruta.replace(/^img\//, '');

// imagen de vaugar (2022) de cada región, si la hay
const VAUGAR: Record<string, string> = {
  'liga-kovax': 'kovax', 'olok-tei': 'oloktei', 'imperio-nurn': 'nurn',
};
export const vaugarDe = (f: Ficha) => `/vaugar/regiones/${VAUGAR[slug(f.nombre)] ?? slug(f.nombre)}.jpg`;

export const TERRENO: Record<string, string> = {
  montana: 'montañas', volcan: 'volcanes', bosque: 'bosque', pinar: 'pinar', selva: 'selva', colinas: 'colinas',
  rocoso: 'rocoso', desierto: 'desierto', pradera: 'pradera', estepa: 'estepa', pantano: 'pantano', hielo: 'hielo',
  pozos: 'pozos', ruinas: 'ruinas',
};

// Título y entradilla de un .md del canon: el primer "# " y el primer párrafo en negrita.
import { sinTrama } from './spoilers.mjs';
export function cabecera(body: string | undefined) {
  const lineas = (body ?? '').split('\n');
  const titulo = lineas.find((l) => l.startsWith('# '))?.slice(2).trim() ?? '';
  const lead = sinTrama(lineas.find((l) => /^\*\*[^*]+\*\*/.test(l.trim()))?.replace(/\*\*/g, '').trim() ?? '');
  return { titulo, lead };
}

// Personajes del juego Aniradle (de Javo, 2026): retratos pequeños (160 px) y datos de juego. No es canon.
export type Figura = { n: string; p: string; r: string; s: string; k: string; a: string[]; slug: string };
const REGION_ANIRADLE: Record<string, string> = {
  Kovax: 'Liga Kovax', Nurn: 'Imperio Nurn', 'Olok Tei': 'Olok-Tei', Tundenor: 'Túnderor', Durdurein: 'Dúrdurein',
  Kaurun: 'Kaurün', Saebal: 'Saébal',
};
export const figuras = (aniradleJson as Figura[]).map((x) => ({ ...x, region: REGION_ANIRADLE[x.p] ?? x.p }));
// la Eris de Aniradle es la versión antigua (otra persona): no se muestra como figura
export const figurasDe = (f: Ficha) => figuras.filter((x) => x.region === f.nombre && x.slug !== 'eris');
export const retratoFigura = (x: { slug: string }) => `/figuras/${x.slug}.jpg`;
// retrato grande propio (web/public/retratos/<slug>.jpg) cuando lo hay; si no, null
// Erion (el niño prodigio): su ficha de canon es trama; en la web, solo una página propia sin spoilers
export const ERION = { id: 'erion', titulo: 'Erion', lead: 'El niño prodigio de la Sandrie.', retrato: '/retratos/erion.jpg' };

// galerías de retratos para fichas de grupo: [nombre, id del retrato, ficha propia si la tiene]
const MANOS: [string, string, string | null][] = [
  ['Eris', 'eris', 'eris'], ['Lyris', 'lyris', 'lyris'], ['Muoro', 'muoro', 'muoro'], ['Lirae', 'lirae', 'lirae'],
  ['Virim', 'virim', null], ['Iralen', 'iralen', null], ['Telaia', 'telaia', null], ['Aluren', 'aluren', null], ['Daerin Numari', 'daerin', null],
];
// hermanos de Faree, en su ficha
const HERMANOS: [string, string, string | null][] = [['Iren Numari, rey de Zenit', 'iren', null], ['Turtei Numari, rey de Neidimia', 'turtei', null]];
const GALERIAS: Record<string, [string, string, string | null][]> = { 'manos-de-coria': MANOS, faree: HERMANOS };
export const galeria = (id: string) => (GALERIAS[id] ?? [])
  .map(([n, r, ficha]) => ({ n, src: retratoGrande(r), href: ficha ? `/personajes/${ficha}` : null }))
  .filter((x) => x.src);
export const retratoGrande = (slug: string) => existsSync(resolve('public/retratos', `${slug}.jpg`)) ? `/retratos/${slug}.jpg` : null;
// figura de Aniradle: retrato grande propio, o el de su Silmarita (Elkorn, Sesset, Tyrus, Koan, Hel...); si no, null
const nombreSimple = (x: string) => x.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
export const retratoGrandeFigura = (x: { slug: string; n: string }) => {
  const propio = retratoGrande(x.slug);
  if (propio) return propio;
  const s = silmaritas.find((s) => s.figura === x.slug || nombreSimple(s.nombre) === nombreSimple(x.n));
  const r = s ? retratoSilmarita(s) : null;
  return r && !r.startsWith('/figuras/') ? r : null;
};
// fichas de canon/personajes con retrato en Aniradle (Velerian aparece allí como «Veelirean»)
export const FIGURA_DE_PERSONAJE: Record<string, string> = { theim: 'theim', maelor: 'maelor', girastar: 'girastar', velerian: 'veelirean' };
