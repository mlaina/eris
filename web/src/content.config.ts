import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { PAGINAS_TRAMA } from './lib/spoilers.mjs';

// El canon es la única fuente: la web lee los .md de ../canon sin copiarlos.
const canon = (carpeta: string) =>
  defineCollection({ loader: glob({ pattern: ['*.md', '!_*.md', ...[...PAGINAS_TRAMA].map((p) => `!${p}.md`)], base: `../canon/${carpeta}` }) });

export const collections = {
  lugares: canon('lugares'),
  personajes: canon('personajes'),
  razas: canon('razas'),
  sistemas: canon('sistemas'),
};
