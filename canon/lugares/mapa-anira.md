# Mapa de Anira — referencia visual

**Archivo fuente**: `mapa.svg` en la raíz del proyecto (Inkscape, viewBox 10000x6000).
**Render**: `canon/lugares/mapa.png` (2500 px ancho, fondo oscuro).
**Render con nombres**: `canon/lugares/mapa-nombres.png` (recorte del continente, nombres dibujados desde el SVG).

El PNG no lleva texto, pero **el SVG sí nombra las regiones**: cada una es un trazado con id `<nombre>Resaltado` (p. ej. `coriaResaltado`, `deengarResaltado`) en la capa `resaltado`, y hay una capa `politico` con algunas más (`coriaPolitico`, `fireonPolitico`…). Las posiciones de esta ficha salen de esos ids (comprobado el 2026-11-26); ya no son hipótesis por color.

## Descripción general del continente

- **Continente central / oeste de Aniradnam** — escenario de la novela.
- Forma vertical, eje norte-sur. Norte arriba, sur abajo.
- Costa oeste (izquierda del mapa) con un **archipiélago/islas** en azul intenso: **Kelios** (confirmado por el SVG).
- Costa este (derecha del mapa) con regiones grandes.
- **Subcontinente blanco al sur**, separado por mar (negro) — probablemente zona helada / antártica / frontera austral del mundo conocido.
- El **mar abierto** se representa en negro; el interior del continente con colores de paleta amplia (30+ tonos).

## Lo que dice la wiki (texto, no mapa)

Ubicaciones tal como las describe la wiki. Donde chocan con el SVG, ver *Contradicciones wiki ↔ mapa*.

### Norte y noreste

- **Coria**: **Noreste** del continente, fundada por los Naggar hace milenios. Controla arterias principales. Capital: **Elis** (en meseta alta con río y cascadas).
- **Zenit**: **reino Numari independiente**, isla flotante (Zona Extasiada) con cruce de tres Arterias. Gobernado por **Iren Numari** (hermano menor de Faree). Independizado de Coria al inicio de la Invasión Oscura. Sede de La Jauría. Circos de gladiadores y bestias.
- **Aret**: norte. Zona de hielo, Silmarita del Hielo (Lurk). Amenazada por los **Ochoas** (tribus del norte aún más norteñas).
- **Theris**: humanos, presionada por Ochoas, huida hacia montañas del sur (Geoda y Anvur).

### Oeste y costa occidental

- **Kelios**: costa oeste. Archipiélago con árboles **Igies** negros sobre lagos azules. Capital: **Indra**, puerto de madera negra sobre dos Igies gemelos en lago turquesa. Sociedad Valagost, fuertemente patriótica y violenta.
- **Thuay**: **bosque entre las montañas y el mar**, al sur/cerca de Kelios. Bosque de **Yll**, con gigantescos **Igies secos** mezclados con árboles **Liu**. Costa de arena blanca con cuatro Igies gigantes. Capital: **Dar-O**, en la costa. Los Yll viven dentro de los troncos y en **Harels**. **Vail** y los gemelos **Ilnadir** / **Velerian** nacieron aquí.
- **Ygoran**: costa oeste/suroeste. Valagost (con tatuajes rojos, diferenciados de Kelios y Taorun). Ciudad portuaria multirracial (humanos, valagost, naggar). Gobierno valagost. Exportador mayor de pesca. Piratería y criminalidad alta. Incluye la ciudad de **Apnio**. Arteria cercana conecta con **Liga Kovax** e **Imperio Nurn**.

### Centro

- **Itsu**: **desierto** arenoso y letal en el interior. Zonas rocosas desgastadas. **Ciudad central cerca de una zona montañosa** (probablemente capital). Origen de Eris. Bandas rebeldes activas.
- **Geoda**: tierra de piedra, montañas. Aliada de Coria. Silmarita **Koan** (Silmarita de la Tierra). **Baja Geoda** como subregión. Apoyo a Amaroth (Liga Kovax) en conflicto con el Imperio Nurn.
- **Neidimia**: **Suroeste**. Colonia Naggar. Gobernador: el hermano mediano de Faree Numari.
- **Nurn (Imperio)**: grande, humanos en decadencia. Centro/centro-este probablemente.

### Sur y suroeste

- **Liga Kovax**: federación multirracial. Incluye **Amaroth** (nodo de Arteria importante). En tensión con el Imperio Nurn.
- **Fireon**: resiste amenazas varias. Humanos.
- **Saébal**: pequeña región costera rica, al sur. Liga Lau, sociedad dual.
- **Siphias**: Ssilvaris agresivas y hembristas.
- **Sacrio**: Ssilvaris tolerantes, tono rojizo. Alianza con Ygoran. Piratería.
- **Turtei**: controla gran parte de la bahía de Ygoran (la "punta de los gemelos"). Alianzas con Asnare, Kaurün, Taorun, Ygoran. Arteria directa a Coria.
- **Taorun**: archipiélago Valagost **cerca de La Grieta**. Hogar del príncipe Ildrian (Amaroth).

### Este y sureste

- **Deengar**: bosque de Irithin, hogar ancestral de Yll y Deorn.
- **Túnderor**: Düregar. Silmarita de la Caza (Elkorn).
- **Dúrdurein**: nómadas Úrenor con Zoocantes.
- **Caedras**: Maos, jinetes.
- **Klivian**: Moruntyr, piel gris, Tyr azul, dragón Dulon.
- **Kaurün**: ciudad al pie de montañas, abastecida por Moruntyr con sabia azul (Tyr).

## Regiones del mapa (fuente: ids de `mapa.svg`)

Ordenadas de mayor a menor superficie. "Color" es el que se ve en `mapa.png`. "Vecinos" son las regiones del SVG con las que comparte frontera (cálculo automático; con regiones de varias piezas puede incluir algún contacto por islas).

| Región | Posición | Color en mapa.png | Vecinos |
|---|---|---|---|
| **Imperio Nurn** | Centro-este, la mayor región | Rojo | Coria, Liga Kovax, Fireon, Siphias |
| **Coria** | Noreste | Verde grisáceo | Geoda, Liga Kovax, Nurn, Theris, Túnderor |
| **Liga Kovax** | Centro, con un lago interior al este: es el **lago blanco** (Marcos, 2026-12-01) | Cian | Coria, Geoda, Nurn, Fireon, Deengar, Dúrdurein, Sacrio, Caedras |
| **Geoda** | Franja ancha del centro-norte, de costa oeste a Coria; **más una pieza separada al suroeste** (posible Baja Geoda) | Verde claro | Theris, Trei, Coria, Kovax, Dúrdurein, Thuay, Kelios; la pieza suroeste toca Neidimia, Kaurün y Sountor |
| **Theris** | Norte-oeste, bajo Aret | Marrón claro | Aret, Túnderor, Coria, Geoda, Trei |
| **Itsu** | Sur, gran región que linda con la tierra blanca austral | Naranja | Sountor, Daarigath, Siphias |
| **Siphias** | Sureste | Verde agua | Itsu, Nurn, Fireon |
| **Aret** | Punta norte | Verde azulado oscuro | Theris, Túnderor |
| **Fireon** | Centro-sur, entre Kovax, Nurn y Siphias | Morado | Deengar, Kovax, Nurn, Siphias, Olok-Tei |
| **Dúrdurein** | Centro-oeste, franja norte-sur entre Geoda y Deengar | Burdeos | Thuay, Geoda, Kovax, Deengar, Sacrio, Ygoran, Caedras |
| **Sountor** | Suroeste | Rojo teja | Neidimia, Geoda (pieza suroeste), Kaurün, Itsu, Daarigath, Caedras |
| **Caedras** | Suroeste interior, **al sur de Dúrdurein** (confirmado) | Gris oliva | Dúrdurein, Deengar, Kovax, Olok-Tei, Asnare, Ygoran, Sacrio, Neidimia, Kaurün, Sountor |
| **Neidimia** | Costa suroeste, con islas | Azul medio | Kelios, Geoda, Kaurün, Sountor, Asnare, Caedras |
| **Kelios** | Costa oeste, archipiélago | Azul intenso | Thuay, Saébal, Neidimia, Geoda |
| **Deengar** | Centro-sur interior | Verde bosque | Kovax, Fireon, Klivian, Dúrdurein, Olok-Tei, Sacrio, Caedras |
| **Kaurün** | Suroeste | Verde pizarra | Neidimia, Geoda (pieza suroeste), Sountor, Caedras |
| **Thuay** | Costa oeste, junto a Kelios | Malva | Kelios, Geoda, Dúrdurein, Sacrio |
| **Túnderor** | Norte, entre Aret, Theris y Coria | Granate oscuro | Coria, Theris, Aret |
| **Olok-Tei** | Sur interior, entre Deengar, Caedras y Fireon | Gris oscuro | Deengar, Fireon, Caedras |
| **Asnare** | Costa suroeste | Violeta | Neidimia, Ygoran, Caedras |
| **Sacrio** | Costa oeste, bajo Thuay | Melocotón | Thuay, Dúrdurein, Kovax, Ygoran, Deengar, Caedras |
| **Daarigath** | Sur-suroeste, pequeña | Rosa viejo | Sountor, Itsu |
| **Trei** | Norte, enclave entre Theris y Geoda | Morado oscuro | Geoda, Theris |
| **Ygoran** | Costa centro-oeste, franja estrecha | Morado muy oscuro | Dúrdurein, Asnare, Sacrio, Caedras |
| **Saébal** | Costa oeste, frente a Kelios | Gris verdoso | Kelios |
| **Klivian** | Dentro de Deengar, como un lago | Azul oscuro | Deengar |

**Formas sin nombre en el SVG**: la pieza rosada junto a Kelios, la franja azul marino al sur de Caedras, la región azul de la costa sur bajo Sountor, la pequeña pieza verde y roja al oeste de Sountor, la franja cian bajo Coria (probablemente parte de Kovax) y el **subcontinente blanco** del sur.

**Nombres del canon que no están en el SVG**: Zenit, Turtei, Taorun, Valdara, Úntor, Ochoas, Anfiros, Amaroth (ciudad).

## Contradicciones wiki ↔ mapa

- **Saébal**: la wiki la pone "al sur"; en el mapa es una franja costera del oeste, frente a Kelios. Afecta a "Vail se asienta en una isla al norte de Saébal".
- **Túnderor**: la wiki la agrupa en el este/sureste; en el mapa está en el norte, entre Aret, Theris y Coria.
- **Dúrdurein, Caedras, Kaurün, Klivian, Deengar**: la wiki los agrupa en el este/sureste; en el mapa están en el centro y el suroeste. Klivian es una región pequeña dentro de Deengar.
- **Liga Kovax**: la wiki la sitúa en el sur/suroeste; en el mapa ocupa el centro, entre Geoda, Coria y Nurn.
- **Itsu**: la wiki dice "desierto en el interior"; en el mapa es la gran región del sur, en contacto con la tierra blanca austral.
- Coinciden: Coria (noreste), Aret (norte), Theris (con montañas al sur hacia Geoda y Trei), Kelios y Thuay (costa oeste, juntas), Ygoran y Sacrio (costa oeste, vecinas), Neidimia (suroeste), Nurn (centro-este), Siphias (sureste, vecina de Fireon).

Pendiente de Marcos: decidir si manda el mapa o la wiki en cada contradicción. Hasta entonces, para escenas de geografía concreta, el mapa (`mapa.svg`) es la referencia visual y la wiki la narrativa.

## Rutas de Arteria conocidas

- **Thuay → Liga Kovax (Amaroth)**: usada por Eris en el Prólogo al volver de Indra. Cruza la costa por el norte de Kelios sobre el Mar Menor.
- **Liga Kovax (Amaroth) → Coria**: **Arteria de Jomla**. 1 hora por Arteria; 14+ días a pie.
- **Ygoran → Liga Kovax / Imperio Nurn**: mencionada en la wiki (ruta de pesca).
- **Turtei → Coria**: mencionada en la wiki.

## Vecindades deducidas de la wiki

- ~~**Dúrdurein** limita con **Caedras** al norte y **Kaurün** al sur~~ → **Confirmado por Marcos (2026-12-01): Caedras está al sur de Dúrdurein**, como en el mapa. Kaurün no toca Dúrdurein.
- **Ochoas** al norte de Theris (el mapa no los nombra; Aret ocupa la punta norte).
- **Saébal** pequeño y costero ✓ (pero en el oeste, no en el sur).
- **Vail** se asienta en una **isla al norte de Saébal**.
- **Theris** tiene montañas al sur hacia Geoda y Anvur ✓ (Trei, de los Anvur, es un enclave entre Theris y Geoda).
- **Trei** (Anvur): con acceso hacia el sur por montañas ✓.
- **Geoda** y **Coria**: vecinas ✓ (frontera directa en el mapa).
- **Kelios** ↔ **Thuay**: costas próximas ✓ (vecinas en el mapa).

## Pendiente de confirmar

- La web antigua **vaugar (2022)** trae «Geoda menor», Moruntyr y Heleryan como regiones, y llama Atalaya a la capital de Theris. Ver `draft/referencias-marcos/vaugar-2022.md` (fuente sin validar).

- Ubicación exacta de **Valdara** en el mapa. Costera (dominio Naggar), probablemente al este o sur de Coria.
- Ubicación de **Lorin**, **Norel**, **Orio**, **Kiral Ree**: todos dentro de Elis.
- Ubicación de **La Grieta** en el mapa (cascadas en la fractura del planeta — borde occidental u oriental dependiendo del mapa). Ubicación de **Taorun** (archipiélago cerca de la Grieta).
- Posición del **Mar Menor** usado en la Arteria Thuay–Kovax.
- Qué son las **formas sin nombre** del SVG (ver *Regiones del mapa*) y si la pieza suroeste de Geoda es **Baja Geoda**.
- Cuál manda en cada **contradicción wiki ↔ mapa**.
- Qué subcontinente blanco es al sur (¿Untor/luna negra cayó allí? ¿zona polar? ¿continente austral?).

Marcos puede ir confirmando a medida que se mencione cada lugar en la narrativa.
