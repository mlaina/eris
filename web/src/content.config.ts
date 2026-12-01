import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';

// El canon es la única fuente: la web lee los .md de ../canon sin copiarlos.
const canon = (carpeta: string) =>
  defineCollection({ loader: glob({ pattern: ['*.md', '!_*.md'], base: `../canon/${carpeta}` }) });

export const collections = {
  lugares: canon('lugares'),
  personajes: canon('personajes'),
  razas: canon('razas'),
  sistemas: canon('sistemas'),
};
