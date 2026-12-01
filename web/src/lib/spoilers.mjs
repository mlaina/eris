// Filtro anti-spoilers de la web: la web es para lectores que aún no han leído Eris.
// El canon son notas de escritura: se publica solo el mundo, nunca la trama.
import { toString } from 'mdast-util-to-string';

// Apartados que se quitan enteros (con todo lo que cuelga de ellos)
export const APARTADO_TRAMA = new RegExp([
  'funci[oó]n', 'nota', 'conexi', 'arco', 'uso narrativo', 'setup', 'libro', 'novela', 'recorrido', 'revisi[oó]n',
  'restricci', 'relaci[oó]n', 'relaciones', 'tem[aá]tic', 'simbolismo', 'sensorialidad', 'sombra', 'ep[ií]logo',
  'eris', 'escritura', 'pendiente', 'destino', 'final', 'muerte', 'cap[ií]tulo', '\\bcap\\b', 'acto', 'historia previa',
  'pasado', 'tr[ií]t[oó]n', 'qu[eé] sabemos', 'promesa', 'escena', 'pov', 'decisi', 'fuentes?', 'vigente', 'borrador',
  'referencia', 'lectura', 'diario', 'motivaci', 'evoluci', 'secreto', 'verdad', 'giro', 'revelaci', 'cr[oó]nica de',
  'intenci', 'distinci', 'cr[ií]tico', 'material', 'haiz', 'vs\\b', 'contradicci', 'dudas',
].join('|'), 'i');

// Frases o puntos que delatan trama (se quitan aunque estén en un apartado de mundo)
export const FRASE_TRAMA = new RegExp([
  '\\bactos?\\b', 'cap[ií]tulo', '\\bcaps?\\.?\\s*\\d', 'ep[ií]logo', 'pr[oó]logo', 'cl[ií]max', 'novela', '\\blibro',
  'lector', 'escena', '\\bpov\\b', '\\barco\\b', '\\bmuere', 'muerte de', 'su muerte', 'golpes? decisiv', 'pierde a', 'p[eé]rdida de', '\\bmorir', '\\bmata(r|rá|n)?\\b', 'asesin',
  'traici', '\\bal final', 'final del', 'ca[ií]da', 'sobreviv', 'revela', 'secreto', 'pacto', 'tr[ií]t[oó]n', 'giro',
  'destino', 'sesi[oó]n', 'marcos', 'validad', 'pendiente', 'borrador', 'propuesta', 'decisi[oó]n', 'fijad', '\\.md\\b',
  'outline', 'promesa', 'funci[oó]n narrativa', 'aparece en', 'aparici[oó]n', 'no se visita', 'en escena', 'acto i',
  'misi[oó]n 133', 'huyendo', 'fuga', 'rebeli[oó]n de eris', 'deserci', 'condena', 'ejecut', 'protagonista',
  'asalto', 'quemad', 'anomal', 'investiga', 'descubr', '\\bfinal\\b', 'conciencia', 'grieta moral', 'por primera vez', 'ejemplo:', 'viajar[aá]n', 'eris (ve|siente|descubre|entiende|llega|huye|decide|rompe|duda)', 'por (definir|decidir|confirmar)', 'relaci[oó]n con eris', 'consum', '⚠', 'motín', 'mot[ií]n',
].join('|'), 'i');

export const PAGINAS_TRAMA = new Set(['triton', 'nino-prodigio', 'alumnas-ygoran', 'escuadron-eris', 'mapa-anira']);

export function sinTrama(texto) {
  if (!texto) return '';
  return texto.split(/(?<=[.!?])\s+/).filter((f) => !FRASE_TRAMA.test(f)).join(' ').trim();
}

function filtrarBloques(nodos) {
  const fuera = [];
  for (const n of nodos) {
    if (n.type === 'blockquote' || n.type === 'html' || n.type === 'thematicBreak') continue;
    if (n.type === 'list') {
      n.children = n.children.filter((li) => !FRASE_TRAMA.test(toString(li)));
      if (!n.children.length) continue;
      fuera.push(n);
      continue;
    }
    if (n.type === 'table') {
      const [cab, ...filas] = n.children;
      n.children = [cab, ...filas.filter((f) => !FRASE_TRAMA.test(toString(f)))];
      if (n.children.length < 2) continue;
      fuera.push(n);
      continue;
    }
    if (n.type !== 'heading' && FRASE_TRAMA.test(toString(n))) continue;
    fuera.push(n);
  }
  // encabezados que se han quedado sin contenido
  return fuera.filter((n, i) => n.type !== 'heading' || (fuera[i + 1] && !(fuera[i + 1].type === 'heading' && fuera[i + 1].depth <= n.depth)));
}

export function remarkSinSpoilers() {
  return (tree) => {
    const quedan = [];
    let cortando = 0; // profundidad del apartado que se está quitando (0 = ninguno)
    for (const n of tree.children) {
      if (n.type === 'heading') {
        if (cortando && n.depth <= cortando) cortando = 0;
        if (!cortando && n.depth >= 2 && APARTADO_TRAMA.test(toString(n))) { cortando = n.depth; continue; }
      }
      if (!cortando) quedan.push(n);
    }
    tree.children = filtrarBloques(quedan);
  };
}
