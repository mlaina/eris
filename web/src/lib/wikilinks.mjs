// Convierte los enlaces de Obsidian del canon ([[../personajes/eris|Eris]], [[sandrie|Sandrie]])
// en enlaces de la web. Las rutas de canon/ se traducen a /personajes/, /regiones/, /razas/, /sistemas/.
import { visit } from 'unist-util-visit';
import { basename, dirname } from 'node:path';

const SECCION = { personajes: 'personajes', lugares: 'lugares', razas: 'razas', sistemas: 'sistemas' };

export function remarkWikilinks() {
  return (tree, file) => {
    const actual = basename(dirname(file.history?.[0] || file.path || ''));
    visit(tree, 'text', (node, index, parent) => {
      if (!parent || !node.value.includes('[[')) return;
      const partes = [];
      let ultimo = 0;
      for (const m of node.value.matchAll(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g)) {
        if (m.index > ultimo) partes.push({ type: 'text', value: node.value.slice(ultimo, m.index) });
        const ruta = m[1].replace(/\.md$/, '').replace(/^\.\.\//, '');
        const [carpeta, id] = ruta.includes('/') ? ruta.split('/') : [actual, ruta];
        const seccion = SECCION[carpeta] || carpeta;
        const texto = m[2] || id.replace(/-/g, ' ');
        partes.push({ type: 'link', url: `/${seccion}/${id}`, children: [{ type: 'text', value: texto }] });
        ultimo = m.index + m[0].length;
      }
      if (!partes.length) return;
      if (ultimo < node.value.length) partes.push({ type: 'text', value: node.value.slice(ultimo) });
      parent.children.splice(index, 1, ...partes);
      return index + partes.length;
    });
  };
}
