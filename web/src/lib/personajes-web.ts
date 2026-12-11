// Personajes con página en la web pero sin ficha propia publicable en canon/personajes:
// las Manos que viven en manos-de-coria.md, los hermanos de Faree (faree.md, glosario.md)
// y Erion (su ficha, nino-prodigio.md, es toda trama). El texto resume el canon sin spoilers.
export type PersonajeWeb = { id: string; titulo: string; lead: string; parrafos: string[]; fuente: string };

const AMAROTH = 'Amaroth es la federación de observadores y mediadores de conflictos con sede en la <a href="/lugares/liga-kovax">Liga Kovax</a>. Sus <a href="/amaroth">cuatro maestros</a> son <a href="/personajes/rolnyr">Rolnyr</a>, <a href="/personajes/ceuril">Ceuril</a>, <a href="/personajes/maelor">Maelor</a> e <a href="/personajes/ilnadir">Ilnadir</a>.';
const MANO = 'Es una de las <a href="/personajes/manos-de-coria">Manos de Coria</a>.';

export const PERSONAJES_WEB: PersonajeWeb[] = [
  {
    id: 'erion', titulo: 'Erion', lead: 'El niño prodigio de la Sandrie.', fuente: 'canon/personajes/nino-prodigio.md',
    parrafos: [
      'Humano, de unos diez años. Rubio claro, con la túnica gris de la academia siempre un poco desarreglada. Vive en la <a href="/lugares/sandrie">Sandrie</a>, bajo la tutela de <a href="/personajes/lirae">Lirae</a>.',
      'Es Mirisar, y nadie ha tenido que enseñarle. Maneja las seis formas de energía a la vez y sin esfuerzo, y los maestros de la Sandrie dicen que ya supera a los aprendices avanzados. A otro Mirisar le costaría décadas levitar mientras sostiene esferas de luz; para él es un juego.',
      'Los que lo conocen lo recuerdan por los ojos.',
    ],
  },
  {
    id: 'ilnadir', titulo: 'Ilnadir', lead: 'Gemelo de Velerian y uno de los cuatro maestros de Amaroth.', fuente: 'canon/organizaciones.md',
    parrafos: [
      'Yll de Thuay, sin las marcas de su pueblo, como su hermano <a href="/personajes/velerian">Velerian</a>, y en todo lo demás su contrario: albino, de pelo largo y blanco, siempre sonriente. Aparenta juventud.',
      'No lleva armadura: tiene algo de monje marcial y lucha con una lanza de madera blanca.',
      AMAROTH,
    ],
  },
  {
    id: 'rolnyr', titulo: 'Rolnyr', lead: 'Mago de Amaroth y uno de sus cuatro maestros.', fuente: 'canon/organizaciones.md',
    parrafos: [
      'Mestizo, medio Naggar y medio humano. Pelo negro, algo de barba e iris de un azul brillante. Nunca lleva la armadura de Amaroth: viste ropajes distinguidos.',
      'Es un mago muy poderoso y nunca parece sorprenderse. Se comunica por el plano onírico y su montura se llama Kazzi.',
      AMAROTH,
    ],
  },
  {
    id: 'ceuril', titulo: 'Ceuril', lead: 'Arquero de Amaroth y uno de sus cuatro maestros.', fuente: 'canon/organizaciones.md',
    parrafos: [
      'Naggar, natural de Neidimia, el reino de <a href="/personajes/turtei">Turtei Numari</a>. Conserva muchos contactos entre las bandas de su tierra.',
      AMAROTH,
    ],
  },
  {
    id: 'iralen', titulo: 'Iralen', lead: 'Magnate comercial de Coria.', fuente: 'canon/personajes/manos-de-coria.md',
    parrafos: [
      'Naggar, de más de seiscientos años. Nunca fue militar: su autoridad viene del dinero y de los siglos. Dirige una red de casas de banca, rutas de caravana del interior, participaciones en los astilleros de <a href="/lugares/valdara">Valdara</a> y tratos con <a href="/lugares/trei">Trei</a> y con las casas vyries de <a href="/lugares/itsu">Itsu</a>.',
      'Pelo gris atado muy tirante, túnica gris plateada de viaje, manos sin tatuajes. Pragmática y cortés, con un humor seco cuando la situación lo permite. Sabe antes que nadie cuándo una casa empieza a caer.',
      MANO,
    ],
  },
  {
    id: 'telaia', titulo: 'Telaia', lead: 'Lleva de hecho las finanzas del reino.', fuente: 'canon/personajes/manos-de-coria.md',
    parrafos: [
      'Naggar, de más de quinientos cincuenta años. No tiene título oficial: el Tesoro tiene su ministro, pero las decisiones grandes (oro, tributos, deudas, contratos con la <a href="/lugares/liga-kovax">Liga Kovax</a>) pasan por ella.',
      'Voz aguda, frases cortas y una mirada que cuenta. Pelo oscuro con canas en un moño severo, ropa oscura y sobria, dedos manchados de tinta.',
      MANO,
    ],
  },
  {
    id: 'aluren', titulo: 'Aluren', lead: 'General del ejército regular de Coria.', fuente: 'canon/personajes/manos-de-coria.md',
    parrafos: [
      'Naggar, de más de cuatrocientos cincuenta años. Manda unos diez mil soldados, Naggar y humanos, que guarnecen las fronteras y las regiones del reino: el norte con <a href="/lugares/nurn">Nurn</a>, el sur con la Liga Kovax, las costas y las plazas del interior. No es Eldara: el Cuerpo Eldara responde solo ante el rey.',
      'Uniforme siempre impecable y mentón fuerte. Pocas palabras en público y bastantes en privado.',
      MANO,
    ],
  },
  {
    id: 'daerin', titulo: 'Daerin Numari', lead: 'Primo del rey Faree y guardián de la memoria de su casa.', fuente: 'canon/personajes/manos-de-coria.md',
    parrafos: [
      'Naggar, de unos ochocientos años. Encabeza la rama colateral del linaje Numari y administra sus tierras y vasallos. No tiene cargo de Estado: su peso viene de la sangre y del archivo dinástico, del que es el guardián de hecho.',
      'Pelo plateado, porte de erudito, voz baja. Es la voz que se consulta cuando una decisión tiene precedente, y en Coria casi ninguna decisión grande carece de él.',
      MANO,
    ],
  },
  {
    id: 'iren', titulo: 'Iren Numari', lead: 'Hermano pequeño del rey Faree y rey de Zenit.', fuente: 'canon/personajes/faree.md',
    parrafos: [
      'Naggar, de unos novecientos años. Gobierna Zenit, la isla flotante que se alza a cientos de metros sobre el mar, en el cruce de tres Arterias. Zenit proclamó su independencia de Coria al empezar la Invasión Oscura; Iren ya gobernaba allí en nombre del linaje y se convirtió en rey en plena guerra.',
      'Más pragmático y militar que su hermano <a href="/personajes/faree">Faree</a>, y menos amigo de la retórica. Cuando los asuntos tocan a Zenit se sienta con él como un rey frente a otro.',
    ],
  },
  {
    id: 'turtei', titulo: 'Turtei Numari', lead: 'Hermano mediano del rey Faree y rey de Neidimia.', fuente: 'canon/personajes/faree.md',
    parrafos: [
      'Gobierna Neidimia, reino vecino de Coria, independiente pero unido a ella por la sangre. Es hermano de <a href="/personajes/faree">Faree</a>.',
      'Vive en Gistar, la ciudad de las dos caras: una iluminada y otra en sombra. La parte oscura es un hervidero de mafias, y él intenta combatirlas.',
    ],
  },
];
