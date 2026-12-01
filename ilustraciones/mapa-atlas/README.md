# Atlas de Anira

Mapa por capas, generado con `python3 generar.py`:

- `atlas.svg`: el mapa completo, autónomo.
- `capas.svg` y `regiones.json`: lo que usa el artifact interactivo (`draft/artifact-mapa-deengar/`).

Capas: profundidad del mar, tierra, color de regiones, fronteras, costa y lagos, Arterias, símbolos y nombres.

De dónde sale cada cosa:

- Costa, islas y lagos salen de `canon/lugares/mapa.png`.
- Las regiones salen de los ids de `mapa.svg`.
- Las Arterias salen de la capa «arterias» de `mapa.svg`.
- Los símbolos salen de `ilustraciones/simbolos-regiones/`.

El lago interior de la Liga Kovax es el lago blanco (Marcos, 2026-12-01) y se pinta blanco lechoso.

**La profundidad del mar no es canon**: se calcula por la distancia a la costa. Si algún día hay batimetría propia (fosas, plataformas, la Grieta), se sustituye aquí.
