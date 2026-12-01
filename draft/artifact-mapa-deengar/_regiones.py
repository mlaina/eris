# Datos de cada región para el mapa interactivo. Fuente: canon/lugares/*.md,
# canon/glosario.md y la tabla de canon/lugares/mapa-anira.md (2026-11-26).
R = {}

def r(nombre, pos, color, vecinos, lead, puntos=(), archivo=None, aviso=None):
    R[nombre] = dict(nombre=nombre, pos=pos, color=color, vecinos=list(vecinos),
                     lead=lead, puntos=list(puntos), archivo=archivo, aviso=aviso)

r("Deengar", "Centro-sur interior", "Verde bosque",
  ["Liga Kovax", "Fireon", "Klivian", "Dúrdurein", "Olok-Tei", "Sacrio", "Caedras"],
  "El bosque de Irithin. Hogar de los Yll del sur y de los Deorn, y la única tierra de Anira con un peso mítico comparable al tritón de Elis.",
  ["Irithin, Silmarita del Bosque: un Deorn más grande de lo normal, con vetas azules en la piel. Vive en una esfera de ramas y raíces sobre un lago y siente todo lo que pasa en el bosque.",
   "Monarquía Yll. Rey Prian; heredera Nat'nei. El trono está en el Kereth, el árbol central, con una lámina del Kereth anterior detrás.",
   "Los Deorn son delgados, de piel oscura y rodillas invertidas. Hablan por gestos y casi no hacen ruido.",
   "Dos dragones que segregan veneno y se mimetizan con el follaje.",
   "Irithin ha creado una aleación que, mezclada con la biología de un Deorn, produce una explosión de energía.",
   "Elkorn, Silmarita de la Caza, recluta Úrenor en Túnderor para atacar el bosque."],
  "canon/lugares/deengar.md",
  "La wiki agrupa Deengar en el este; en el mapa está en el centro-sur.")

r("Imperio Nurn", "Centro-este, la mayor región", "Rojo",
  ["Coria", "Liga Kovax", "Fireon", "Siphias"],
  "Imperio humano en decadencia, lo opuesto a Elis: mezcla, ruido, olor y comercio.",
  ["La capital es Nerath, ciudad amurallada con coliseo, consulado Naggar y barrios de mercados y tintoreros.",
   "El Orio está fuera de las murallas, en la llanura ante las puertas.",
   "Tyrus, Silmarita de la Sangre, lleva en coma en el salón del trono."],
  "canon/lugares/nurn.md")

r("Coria", "Noreste", "Verde grisáceo",
  ["Geoda", "Liga Kovax", "Imperio Nurn", "Theris", "Túnderor"],
  "El reino de los Naggar, refinado por fuera y monstruoso por dentro. No se ve a sí mismo como malvado, sino como necesario.",
  ["Rey Faree Numari. Solo los Naggar tienen pleno derecho a vivir en Coria.",
   "Capital: Elis, de mármol blanco, sobre una meseta alta a ambos lados del río Koak, entre cascadas y gargantas.",
   "Los Eldara son la élite militar venerada por el pueblo."],
  "canon/lugares/coria-elis.md")

r("Liga Kovax", "Centro, con un mar interior al este", "Cian",
  ["Coria", "Geoda", "Imperio Nurn", "Fireon", "Deengar", "Dúrdurein", "Sacrio", "Caedras"],
  "Federación de territorios autogobernados, la más mestiza del continente. Su poder es diplomático más que militar.",
  ["Loroa, nodo de Arteria, con su lago blanco de agua lechosa.",
   "Anfiros, bajo presión Ssilvaris, defendida por Yll y Fireon.",
   "Sede de Amaroth y de los guerreros Kretus."],
  "canon/lugares/liga-kovax.md",
  "La wiki la sitúa en el sur o suroeste; en el mapa ocupa el centro.")

r("Geoda", "Franja ancha del centro-norte, de la costa oeste a Coria, más una pieza separada al suroeste", "Verde claro",
  ["Theris", "Trei", "Coria", "Liga Kovax", "Dúrdurein", "Thuay", "Kelios", "Neidimia", "Kaurün", "Sountor"],
  "La dinastía más antigua del continente: un reino enano gobernado siempre por el Silmarita de la Piedra. Aliado de Coria por conveniencia.",
  ["Silmarita actual: Koan; su hijo, Krod.",
   "La Línea Esmeralda, una muralla de piedra esmeralda con doce torres, rodea el 80 % del reino.",
   "La pieza del suroeste podría ser la «Baja Geoda» de la wiki. Pendiente de confirmar."],
  "canon/lugares/geoda.md")

r("Theris", "Noroeste, bajo Aret", "Marrón claro",
  ["Aret", "Túnderor", "Coria", "Geoda", "Trei"],
  "Monarquía humana del jinete alado, famosa por sus Quintar y por la decadencia de esa institución.",
  ["Capital: El Nido, ciudad blanca con una torre central para los Mears.",
   "Los Quintar, héroes de la Invasión Oscura, son hoy estrellas de un espectáculo deportivo.",
   "La península de Tarsos está amenazada por un puente de hielo que Theris desconoce."],
  "canon/lugares/theris.md")

r("Itsu", "Sur, gran región que linda con la tierra blanca austral", "Naranja",
  ["Sountor", "Daarigath", "Siphias"],
  "Tierra natal de Eris. Desértica y fronteriza, marcada por el conflicto.",
  ["Ciudad de 18 barrios con muralla rojiza y una red de túneles y mercados subterráneos.",
   "GoEtsu, el Señor del Desierto, fue asesinado por su propio hijo.",
   "Una manada de ripsos entra de noche por el muro sur hasta la plaza de los carniceros desde hace cinco generaciones."],
  "canon/lugares/itsu.md",
  "La wiki habla de un desierto interior; en el mapa es la gran región del sur.")

r("Siphias", "Sureste", "Verde agua",
  ["Itsu", "Imperio Nurn", "Fireon"],
  "Potencia Ssilvaris agresiva. Moviliza una invasión hacia el sur de Fireon y Anfiros.",
  ["Gobierna Sesset, Silmarita Ssilvaris, hembra alfa. Su estirpe tiende a ser más fuerte que el resto."],
  None)

r("Aret", "Punta norte", "Verde azulado oscuro",
  ["Theris", "Túnderor"],
  "El norte sin ley: estepa fría y fragmentada en tribus, sin Arterias.",
  ["Garu, ciudad neutral construida en un gigantesco árbol gris, con uno de los grandes coliseos del norte.",
   "El Silmarita del Hielo mueve sus huestes hacia el sur.",
   "No se visita en la novela."],
  "canon/lugares/aret.md")

r("Fireon", "Centro-sur, entre Kovax, Nurn y Siphias", "Morado",
  ["Deengar", "Liga Kovax", "Imperio Nurn", "Siphias", "Olok-Tei"],
  "Antigua provincia del Imperio Nurn, hoy independiente. Estado herrero y orgulloso.",
  ["Capital: la Ciudad de las Espadas.",
   "Protegida por el Guardián del Filo; el actual, Preonis, no tiene el respeto de todos.",
   "Girastar, el Inhumano sin lengua, guarda al rey."],
  "canon/lugares/fireon.md")

r("Dúrdurein", "Centro-oeste, franja norte-sur entre Geoda y Deengar", "Burdeos",
  ["Thuay", "Geoda", "Liga Kovax", "Deengar", "Sacrio", "Ygoran", "Caedras"],
  "Territorio principal de los Düregar activos y tierra de los Úrenor, nómadas de los zoocantes.",
  ["Los Úrenor tienen tres castas (Zolmec, Valder, Drakkar) y una magia de muerte compartida."],
  None,
  "La wiki lo agrupa en el este; en el mapa está en el centro-oeste.")

r("Sountor", "Suroeste", "Rojo teja",
  ["Neidimia", "Geoda", "Kaurün", "Itsu", "Daarigath", "Caedras"],
  "Aparece en el mapa, pero el canon todavía no dice nada de Sountor.",
  [], None)

r("Caedras", "Suroeste interior", "Gris oliva",
  ["Dúrdurein", "Deengar", "Liga Kovax", "Olok-Tei", "Asnare", "Ygoran", "Sacrio", "Neidimia", "Kaurün", "Sountor"],
  "Enormes llanuras de jinetes con monturas de seis patas. No hay gobierno central: cada ciudad va por su cuenta.",
  ["Los zoocantes Úrenor pasan a menudo por la zona y conviven en paz.",
   "Canon previo: la raza de los Maos, con monturas Dereks y Vulks."],
  None,
  "La wiki pone Caedras al norte de Dúrdurein; en el mapa está al sur.")

r("Neidimia", "Costa suroeste, con islas", "Azul medio",
  ["Kelios", "Geoda", "Kaurün", "Sountor", "Asnare", "Caedras"],
  "Reino vecino de Coria, independiente pero unido por sangre a los Numari.",
  ["Lo gobierna Turtei Numari, hermano mediano del rey Faree.",
   "Su ciudad, Gistar, tiene dos caras: una en sombra, hervidero de mafias, y otra iluminada."],
  None)

r("Kelios", "Costa oeste, archipiélago", "Azul intenso",
  ["Thuay", "Saébal", "Neidimia", "Geoda"],
  "Tierra Valagost. Su capital es Indra, la perla negra.",
  ["Escenario de la Misión 133 en el capítulo 1.",
   "Allí vive Hel, Silmarita del Agua, que respira bajo el agua y no se mete en el gobierno."],
  "canon/lugares/indra.md")

r("Kaurün", "Suroeste", "Verde pizarra",
  ["Neidimia", "Geoda", "Sountor", "Caedras"],
  "Ciudad de renegados construida dentro del esqueleto de un zoocante muerto en una cordillera.",
  ["Se entra por la cabeza del zoocante, vigilada por los Elerias desde las cuencas de los ojos.",
   "Quien paga el tributo recibe un cuchillo, para que recuerde dónde está.",
   "No se visita en la novela."],
  "canon/lugares/kaurun.md",
  "La wiki lo agrupa en el este; en el mapa está en el suroeste.")

r("Thuay", "Costa oeste, junto a Kelios", "Malva",
  ["Kelios", "Geoda", "Dúrdurein", "Sacrio"],
  "Costa Yll del norte, con capital en Dar-O. Su bosque es luminoso y menos denso que el de Deengar.",
  ["Hogar de los gemelos Yll sin marcas: Ilnadir y Velerian, el líder de La Jauría.",
   "Desde aquí sale la Arteria Thuay–Kovax que Eris usa en el prólogo."],
  None)

r("Túnderor", "Norte, entre Aret, Theris y Coria", "Granate oscuro",
  ["Coria", "Theris", "Aret"],
  "Territorio Düregar del norte, dominio de Elkorn, el Silmarita de la Caza.",
  ["Elkorn, Düregar blanco, recluta Úrenor para atacar Deengar."],
  None,
  "La wiki la agrupa en el este; en el mapa está en el norte.")

r("Olok-Tei", "Sur interior, entre Deengar, Caedras y Fireon", "Gris oscuro",
  ["Deengar", "Fireon", "Caedras"],
  "Tierra de los enanos renegados que construyeron el portal de la Invasión Oscura.",
  ["Desviaron la energía de una Arteria, la única hazaña conocida de ese tipo.",
   "Arrastran el estigma hasta hoy, aunque muchos se oponían a la operación."],
  None)

r("Asnare", "Costa suroeste", "Violeta",
  ["Neidimia", "Ygoran", "Caedras"],
  "Sede de la Gran Academia, donde se enseñan todas las ciencias conocidas.",
  ["La gobierna el Triángulo.",
   "Los Vyries suelen ser los más brillantes, pero viven unos 40 años y casi nunca llegan a los puestos altos."],
  "canon/lugares/asnare.md")

r("Sacrio", "Costa oeste, bajo Thuay", "Melocotón",
  ["Thuay", "Dúrdurein", "Liga Kovax", "Ygoran", "Deengar", "Caedras"],
  "Las Serasin, Ssilvaris civilizadas. La región más pobre de su costa, pero crece deprisa.",
  ["Escamas más rojizas que en Siphias; usan armaduras y ropa.",
   "Piratería y redes criminales compartidas con Ygoran. Se llevan mal con Thuay."],
  "canon/lugares/sacrio.md")

r("Daarigath", "Sur-suroeste, pequeña", "Rosa viejo",
  ["Sountor", "Itsu"],
  "Región Düregar para los que se retiran de la vida guerrera.",
  [], None)

r("Trei", "Norte, enclave entre Theris y Geoda", "Morado oscuro",
  ["Geoda", "Theris"],
  "La comunidad Anvur principal, en las montañas al sur de Theris.",
  ["La gobierna el Trior, un consejo de tres elegidos por el pueblo.",
   "Los Anvur nunca mienten, no comen carne y duermen a la intemperie.",
   "Quedan muy pocos: la Invasión Oscura les costó la mayoría."],
  "canon/lugares/trei.md")

r("Ygoran", "Costa centro-oeste, franja estrecha", "Morado muy oscuro",
  ["Dúrdurein", "Asnare", "Sacrio", "Caedras"],
  "Ciudad portuaria caótica y mestiza, fuera del control Naggar. Base rebelde y escenario del clímax.",
  ["Aquí está la resistencia de Nyree.",
   "Entrada del contrabando, Haiz incluido.",
   "Acto IV y V: Eris y Haris llegan huyendo de Coria."],
  "canon/lugares/ygoran.md")

r("Saébal", "Costa oeste, frente a Kelios", "Gris verdoso",
  ["Kelios"],
  "Pequeña región costera humana, rica y tranquila. Hasta la clase baja vive bien.",
  ["La nobleza juega a la Liga Lau, un juego de estrategia con ranking.",
   "En cavernas que dan al mar se reúne la secta Seiun.",
   "De aquí es Mae, ex número 1 de la Liga Lau, hoy Kretus."],
  "canon/lugares/saebal.md",
  "La wiki la pone en el sur; en el mapa está en la costa oeste.")

r("Klivian", "Dentro de Deengar, como un lago", "Azul oscuro",
  ["Deengar"],
  "Región de los Moruntyr, raza pacífica de piel gris y gruesa.",
  ["Cultura del azul y sanaciones extraordinarias.",
   "Allí crece el Tyr, una enredadera azul alucinógena."],
  None)
