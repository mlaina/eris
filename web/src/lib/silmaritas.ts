// Silmaritas con nombre en canon/sistemas/silmaritas.md (tabla «Silmaritas relevantes para Eris»).
// Los retratos son las imágenes de vaugar (2022): referencia de ambiente, no canon.
export type Silmarita = {
  nombre: string; titulo: string; ambito: string; region?: string; retrato?: string; texto: string; ligados?: string;
};

export const silmaritas: Silmarita[] = [
  { nombre: 'Tyrus', titulo: 'Silmarita de la Sangre', ambito: 'Sangre, violencia ritual', region: 'imperio-nurn', retrato: 'tyrus',
    texto: 'Era un general humano de Nurn. Absorbió parte del poder del Agua y de la Oscuridad cuando sus Silmaritas se mataron en duelo. Fundó los Inhumanos. Desde la Invasión Oscura yace en coma en el salón del trono de Nerath. Su culto se marca con una espiral doble roja en el cuello.',
    ligados: 'Theim, su juramentado' },
  { nombre: 'Koan', titulo: 'Silmarita de la Piedra', ambito: 'Tierra, piedra', region: 'geoda', retrato: 'koan',
    texto: 'Rey de Geoda, porque allí la corona y el poder van siempre juntos. Desde el Quir original ha habido catorce Silmaritas de la Piedra. Es aliado militar de Coria.',
    ligados: 'Krod, su hijo' },
  { nombre: 'Irithin', titulo: 'Silmarita del Bosque', ambito: 'Bosque, los Yll', region: 'deengar', retrato: 'irithin',
    texto: 'Un Deorn más grande de lo normal, con vetas azules en la piel. Vive en una esfera de ramas y raíces sobre un lago, en el corazón de Deengar, y siente todo lo que ocurre en el bosque.' },
  { nombre: 'Lurk', titulo: 'Silmarita del Hielo', ambito: 'Hielo', region: 'aret', retrato: 'lurk',
    texto: 'Mueve sus huestes hacia el sur. Una avanzada cruza a Theris por un puente de hielo que Theris no conoce.',
    ligados: 'Dérula, líder de los Ochoas, su aliada' },
  { nombre: 'Hel', titulo: 'Silmarita del Agua', ambito: 'Agua', region: 'kelios', retrato: 'hel',
    texto: 'Humana. Vive en Kelios y respira bajo el agua. Es muy respetada y no se mete en el gobierno.' },
  { nombre: 'Elkorn', titulo: 'Silmarita de la Caza', ambito: 'Caza, cazadores', region: 'tunderor',
    texto: 'Düregar blanco de Túnderor. Recluta Úrenor para atacar el bosque de Irithin.' },
  { nombre: 'Sesset', titulo: 'Silmarita de las Ssilvaris', ambito: 'Ssilvaris', region: 'siphias',
    texto: 'Hembra alfa de Siphias. Unifica las tribus para una invasión masiva hacia Fireon y Anfiros. Su estirpe tiende a ser más fuerte que el resto.' },
  { nombre: 'Valarox', titulo: 'Silmarita del Viento', ambito: 'Viento', retrato: 'valarox',
    texto: 'Casi no se manifiesta en política. Turia, la Quintar de Theris, se formó como élite en un templo perdido suyo.',
    ligados: 'Turia, élite de su poder' },
  { nombre: 'Zear', titulo: 'Silmarita de la Muerte', ambito: 'Muerte, lugares extasiados', retrato: 'zear',
    texto: 'Posible conexión con el tritón. Sin desarrollar. Su retrato es de la época en que la Silmarita de la Muerte se llamaba Eris.' },
];

// Todos los retratos de vaugar ya tienen dueño (el antiguo «eris» es Zear).
export const sinIdentificar: { clave: string; nota: string }[] = [];
