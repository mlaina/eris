import fichasJson from '../../../draft/artifact-mapa-deengar/_fichas.json';

export type Ficha = {
  nombre: string; pos: string; color: string; vecinos: string[]; lead: string; puntos: string[];
  archivo: string | null; aviso: string | null; simbolo: string | null; imagenes: [string, number, number][];
  terreno: { tipo: string; zona: unknown; densidad: number; fuente: string }[];
  extasiadas: { nombre: string; fuente: string }[];
};

export const slug = (s: string) =>
  s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

export const fichas = Object.values(fichasJson as Record<string, Ficha>).sort((a, b) => a.nombre.localeCompare(b.nombre, 'es'));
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
export function cabecera(body: string | undefined) {
  const lineas = (body ?? '').split('\n');
  const titulo = lineas.find((l) => l.startsWith('# '))?.slice(2).trim() ?? '';
  const lead = lineas.find((l) => /^\*\*[^*]+\*\*/.test(l.trim()))?.replace(/\*\*/g, '').trim() ?? '';
  return { titulo, lead };
}
