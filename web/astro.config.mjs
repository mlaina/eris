import { defineConfig } from 'astro/config';
import { remarkWikilinks } from './src/lib/wikilinks.mjs';

export default defineConfig({
  markdown: { remarkPlugins: [remarkWikilinks] },
  redirects: { '/mapa': '/' },
  vite: { server: { fs: { allow: ['..'] } } },
});
