// Personajes con nombre propio del juego Aniradle (de Javo), cruzados con el canon.
// Fuera: los genéricos (sin nombre propio), los títulos y la Eris antigua del juego.
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { figuras } from './datos';
import { sinTrama } from './spoilers.mjs';

const SIN_NOMBRE = new Set([
  'vyrie', 'jefa-caedras', 'rey-duregar', 'campeon-valagost', 'chaman', 'jefe-moruntyr', 'mafioso-oscuro',
  'rey-enano', 'jefe-ssilvaris', 'jinete-tulgur', 'kraken',
  'mallor', // es un título (el representante de los Düregar de Túnderor), no un nombre
  'eris',   // la Eris del juego es la versión antigua; la de la novela tiene su ficha de canon
]);
// personajes que ya tienen ficha en canon/personajes
export const FICHA_CANON: Record<string, string> = { theim: 'theim', maelor: 'maelor', girastar: 'girastar', veelirean: 'velerian' };
// cómo se llaman en el glosario cuando el juego los escribe distinto
const EN_GLOSARIO: Record<string, string> = { sseset: 'Sesset', kyle: 'Kyle y Kurt', kurt: 'Kyle y Kurt', 'go-etsu': 'GoEtsu', derula: 'Dérula' };
// lo que dicen de ellos otras fuentes antiguas (no canon)
const OTRAS: Record<string, string> = {
  galir: 'En la prosa antigua «Jauría», Gälir es uno de los cazadores de La Jauría de Velerian.',
  nibhala: 'En «Jauría», Nihbala es un Düregar negro de La Jauría: remata al Kretus capturado con una lanza untada de paralizante.',
  sakkar: 'En «Jauría», Sakkar es una Ssilvaris de Sacrio de La Jauría; vigila la jaula del Kretus subida encima.',
  killum: 'En «Jauría», Killum es una joven Valder, una de los dos únicos supervivientes del ataque de los Kretus al zoocante Ure. La Jauría se la lleva a Zenit.',
  toruk: 'Úrenor (Zinoura). Es una de las voces de la «Tercera parte · Jauría» y de la batalla de Kalí.',
  kareth: 'La wiki la nombra como líder de la ciudad de Kaurün, marcada por un grupo de Úrenor de Dúrdurein.',
  rolnyr: 'En la «Wiki Personajes Anira», uno de los cuatro maestros de Amaroth.',
  ceuril: 'En la «Wiki Personajes Anira», uno de los cuatro maestros de Amaroth. La wiki de estados dice que Neidimia es su ciudad natal y que tiene muchos contactos entre las bandas.',
  zero: 'La wiki lo pone como ejemplo en el apartado del Asnar, la universidad de Asnare.',
};

const norm = (x: string) => x.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]/g, '');
const glosario: Record<string, string> = {};
for (const linea of readFileSync(resolve('..', 'canon', 'glosario.md'), 'utf8').split('\n')) {
  const m = linea.match(/^- \*\*([^*]+)\*\*\s*—\s*(.*)$/);
  if (!m) continue;
  const texto = m[2].replace(/\*\*/g, '').replace(/`([^`]+)`/g, '$1').replace(/\[\[[^\]|]+\|?([^\]]*)\]\]/g, '$1');
  for (const nombre of m[1].split('/')) glosario[norm(nombre)] = texto;
}

export const conNombre = figuras
  .filter((x) => !SIN_NOMBRE.has(x.slug))
  .map((x) => ({
    ...x,
    canon: sinTrama(glosario[norm(EN_GLOSARIO[x.slug] ?? x.n)] ?? '') || null,
    otras: sinTrama(OTRAS[x.slug] ?? '') || null,
    ficha: FICHA_CANON[x.slug] ?? null,
  }))
  .sort((a, b) => a.n.localeCompare(b.n, 'es'));
export type FiguraConNombre = (typeof conNombre)[number];
export const enlaceFigura = (x: { slug: string }) => (FICHA_CANON[x.slug] ? `/personajes/${FICHA_CANON[x.slug]}` : `/figuras/${x.slug}`);
