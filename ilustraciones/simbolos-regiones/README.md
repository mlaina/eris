# Símbolos de las regiones de Anira

Sacados del Google Doc «Wiki Estados Anira» (exportado a .docx el 2026-12-01). En la wiki, cada región abre con su símbolo.

- `originales/`: las imágenes tal como estaban en la wiki, una por región.
- `svg/<region>.svg`: el mismo símbolo vectorizado en un solo color (`fill="currentColor"`, `viewBox="0 0 100 100"`).
- `simbolos.svg`: todos en un solo archivo, como `<symbol id="sim-<region>">`. En el mapa se usan con `<use href="#sim-deengar"/>`, y toman el color del texto que los rodea.
- `simbolos.json`: el path de cada símbolo, por si se prefiere meterlo en línea.
- `comparacion.png`: original frente a vectorizado. `vista-previa.html`: todos los SVG sobre fondo claro y oscuro.
- `vectorizar.py`: regenera todo lo anterior a partir de `originales/` (solo usa numpy y Pillow).

Notas:

- Daarigath no tiene símbolo en la wiki.
- Zenit y Untor tienen símbolo aunque no aparecen en `mapa.svg`. Táos no está incluido: su apartado de la wiki empieza con una foto, no con un símbolo claro.
- El símbolo de Sountor es rojo en la wiki; el SVG es de un solo color.
- Los de Thuay y Zenit vienen de bancos de logos y tenían marca de agua; el SVG ya no la lleva, pero el dibujo sigue siendo de origen ajeno.
- Kelios era de dos tonos de gris y queda en uno. Klivian, un anillo de pincel, queda algo más grueso que el original.

## Símbolo de Aniradnam

`svg/aniradnam.svg`: el símbolo del mundo, un remolino de nueve aspas curvas alrededor de una estrella central. Confirmado por Marcos el 2026-12-01 y sacado del emblema de la web vaugar (2022, `src/components/Anira.jsx`). No está en `simbolos.svg` porque no es de ninguna región.
