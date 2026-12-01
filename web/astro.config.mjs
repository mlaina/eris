import { defineConfig } from 'astro/config';
import { remarkWikilinks } from './src/lib/wikilinks.mjs';
import { remarkSinSpoilers } from './src/lib/spoilers.mjs';

export default defineConfig({
  markdown: { remarkPlugins: [remarkSinSpoilers, remarkWikilinks] },
  redirects: { '/mapa': '/' },
  vite: { server: { fs: { allow: ['..'] } } },
});
