# Fuentes de la presentación · MF1443_3 · UD 2

Cadena reproducible para generar `../presentacion_MF1443_3_UD2.pptx` y su PDF de
vista previa sin depender de PowerPoint: se escribe un `.fodp` (XML plano de
LibreOffice) desde Python y se convierte con `soffice --headless`.

## Requisitos

| Herramienta | Para qué | Comprobación |
|---|---|---|
| Python 3.9+ | generar y auditar | `python3 -V` |
| `lxml` | auditar y posprocesar el `.pptx` | `python3 -c "import lxml"` |
| LibreOffice 7+ | convertir `.fodp` → `.pptx` / `.pdf` | `command -v soffice` |
| `poppler-utils` | revisar el PDF como imagen (`pdftoppm`, `pdfinfo`) | `command -v pdftoppm` |
| `Pillow` + `fonts-liberation` | medir el texto y ajustar la altura de tarjetas y bandas (`theme_aula.py`) | `python3 -c "from PIL import ImageFont; import os; os.path.exists('/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf')"` |

## Generar

```bash
cd MF1443_3/fuentes
python3 generar_presentacion_ud2.py                       # .fodp + .alt.json aquí
soffice --headless --convert-to pptx --outdir .. presentacion_MF1443_3_UD2.fodp
soffice --headless --convert-to pdf  --outdir .. presentacion_MF1443_3_UD2.fodp
python3 postprocess_pptx.py ../presentacion_MF1443_3_UD2.pptx \
        --alt presentacion_MF1443_3_UD2.alt.json          # metadatos, alt, fuentes
python3 check_deck.py ../presentacion_MF1443_3_UD2.pptx --strict   # auditoría
```

El `.fodp` y el `.alt.json` se quedan en esta carpeta, junto al generador; en la
raíz del módulo solo viven los dos entregables (`.pptx` y `.pdf`).

El orden importa: `postprocess_pptx.py` actúa sobre el `.pptx` que produce
LibreOffice y `check_deck.py` se ejecuta al final, porque comprueba justo lo que
el posproceso ha arreglado.

## UD 3 · materiales y presentaciones multimedia (13 láminas)

Sigue el índice de la unidad 3 del manual (pp. 85–102): el proyector multimedia
(3.1), la presentación multimedia (3.2) y la prevención de riesgos y protección
medioambiental (3.3). El manual se usa como índice; el desarrollo es material
propio contrastado con la normativa que se cita en la última lámina.

```bash
python3 generar_presentacion_ud3.py
soffice --headless --convert-to pptx --outdir .. presentacion_MF1443_3_UD3.fodp
soffice --headless --convert-to pdf  --outdir .. presentacion_MF1443_3_UD3.fodp
python3 postprocess_pptx.py ../presentacion_MF1443_3_UD3.pptx \
        --alt presentacion_MF1443_3_UD3.alt.json
python3 check_deck.py ../presentacion_MF1443_3_UD3.pptx --strict
```

Salida esperada: 13 diapositivas, 13 con notas, 216 decorativas marcadas, una
sola tipografía (Arial), 9 pt como cuerpo mínimo y 7 enlaces externos al BOE
(láminas 9 y 11).

| Archivo | Qué hace |
|---|---|
| `generar_presentacion_ud3.py` | Contenido de las 13 láminas, notas del orador y nombres accesibles |
| `presentacion_MF1443_3_UD3.fodp` | Origen generado: XML plano de LibreOffice. No se edita a mano |
| `presentacion_MF1443_3_UD3.alt.json` | Mapa `lámina + forma → alt text` que consume `postprocess_pptx.py` |

Las láminas 3.2.4 y 3.3 reutilizan los criterios de la UD 1 (licencias,
fórmula TASL y tabla de riesgos del puesto) para que las dos unidades no se
contradigan; la tarjeta de la lámina 3.2.5 recoge el uso de Gemini Notebook
(antes NotebookLM) como apoyo con cita obligada de la fuente.

Los siete enlaces al BOE de las láminas 9 y 11 se escriben con tramos de tres
elementos, `('texto', 'LinkCard', 'https://www.boe.es/...')`, y se ven en
proyección y en el PDF: el texto va en azul y subrayado, no solo enlazado. La
lámina 11 repite el patrón con `LinkSm` porque sus tarjetas llevan más texto.

El estado de las fuentes, el mapa epígrafe → lámina y las anotaciones del
formador viven en [`../cuaderno_MF1443_3_UD3.md`](../cuaderno_MF1443_3_UD3.md):
se lee antes de tocar el generador y cada anotación se cierra repitiendo la
cadena de arriba.

## Epígrafe 1.2.2 · el párrafo (23 láminas)

El mismo motor y el mismo tema generan la versión PowerPoint del deck HTML
`../presentacion_MF1443_3_1.2.2_parrafo.html`: mismos textos, mismo orden y las
mismas notas del orador, para proyectar o editar sin navegador.

```bash
python3 generar_presentacion_112.py
soffice --headless --convert-to pptx --outdir .. presentacion_MF1443_3_1.2.2_parrafo.fodp
soffice --headless --convert-to pdf  --outdir .. presentacion_MF1443_3_1.2.2_parrafo.fodp
python3 postprocess_pptx.py ../presentacion_MF1443_3_1.2.2_parrafo.pptx \
        --alt presentacion_MF1443_3_1.2.2_parrafo.alt.json
python3 check_deck.py ../presentacion_MF1443_3_1.2.2_parrafo.pptx --strict
```

Salida esperada: 23 diapositivas, 23 con notas, 285 decorativas marcadas, una
sola tipografía (Arial) y 9 pt como cuerpo mínimo.

| Archivo | Qué hace |
|---|---|
| `generar_presentacion_112.py` | Contenido de las 23 láminas, notas del orador y nombres accesibles |
| `presentacion_MF1443_3_1.2.2_parrafo.fodp` | Origen generado: XML plano de LibreOffice. No se edita a mano |
| `presentacion_MF1443_3_1.2.2_parrafo.alt.json` | Mapa `lámina + forma → alt text` que consume `postprocess_pptx.py` |

Ese generador destapó un fallo de `deck._spans`: dos tramos de texto sin estilo
seguidos en el mismo párrafo lanzaban `IndexError` porque el segundo intentaba
colgarse de un span que no existía. Ahora el texto sin estilo se concatena al
párrafo cuando aún no hay hijos, y el resultado para los casos anteriores es el
mismo. Si añades contenido nuevo, compila con `python3 -m py_compile` y vuelve a
pasar `check_deck.py --strict` antes de dar la lámina por buena.

## Epígrafe 1.2.2 · deck de aula para proyectar (13 láminas)

El mismo contenido del deck de estudio, en la escala que pide el epígrafe 3.2.5
de la UD 3: cuerpo de 24–28 pt y seis líneas por lámina como máximo. El de 23
láminas se queda como material de lectura; este es el que se proyecta en clase y
el que se sube a Drive para abrirlo con Google Slides.

```bash
python3 generar_presentacion_112_aula.py
soffice --headless --convert-to pptx --outdir .. presentacion_MF1443_3_1.2.2_parrafo_aula.fodp
soffice --headless --convert-to pdf  --outdir .. presentacion_MF1443_3_1.2.2_parrafo_aula.fodp
python3 postprocess_pptx.py ../presentacion_MF1443_3_1.2.2_parrafo_aula.pptx \
        --alt presentacion_MF1443_3_1.2.2_parrafo_aula.alt.json
python3 check_deck.py ../presentacion_MF1443_3_1.2.2_parrafo_aula.pptx --strict
```

Salida esperada: 13 diapositivas, 13 con notas, 119 decorativas marcadas, una
sola tipografía (Arial) y 12 pt como tamaño mínimo (el pie; el cuerpo mínimo es
22 pt en las casillas y 24 pt en párrafos y tarjetas).

| Archivo | Qué hace |
|---|---|
| `generar_presentacion_112_aula.py` | Contenido de las 13 láminas de aula y sus notas |
| `theme_aula.py` | Escala de proyección: mismos estilos y componentes que `theme.py`, con `cards()`, `band()` y altura calculada |
| `presentacion_MF1443_3_1.2.2_parrafo_aula.fodp` | Origen generado del deck de aula |
| `presentacion_MF1443_3_1.2.2_parrafo_aula.alt.json` | Mapa `lámina + forma → alt text` del deck de aula |

La entrega en Drive y los pasos para el formador (subir, convertir a Slides,
permisos, Classroom, presentar en aula, por qué no hace falta ningún complemento)
están en [`../guia_formador_1.2.2.html`](../guia_formador_1.2.2.html).

`card()` y `band()` de `theme_aula.py` **miden el texto** con Liberation Sans
(métrica idéntica a Arial) y calculan su altura: a 24 pt una tarjeta pasa de dos
a cuatro líneas según lo que mida el texto, y a ojo siempre queda corta o larga.
`cards()` reparte una fila con la misma altura para todas. Las funciones
devuelven su borde inferior, así que el generador encadena bloques sin coordenadas
a mano, y `check_space()` avisa si algo baja del límite del pie (17,2 cm).

## Archivos
| Archivo | Qué hace |
|---|---|
| `deck.py` | Motor XML: escribe el `.fodp` (`Deck`, `Slide`) y el mapa de alt text. Sin dependencias externas. |
| `theme.py` | Paleta, estilos de párrafo, formas, `head()`, `card()` y `kpi()`. Tocar aquí cambia las diez láminas a la vez. |
| `theme_aula.py` | La misma paleta y los mismos componentes en escala de proyección (cuerpo 24–28 pt), con altura de tarjeta y banda medida con PIL. |
| `generar_presentacion_112_aula.py` | Contenido de las trece láminas que se proyectan en clase (epígrafe 1.2.2). |
| `generar_presentacion_ud2.py` | Contenido de las diez diapositivas, notas del orador y nombres accesibles. |
| `generar_presentacion_ud3.py` | Contenido de las trece láminas de la UD 3, con sus bandas, tarjetas y notas. |
| `presentacion_MF1443_3_UD2.fodp` | Origen generado: XML plano de LibreOffice. No se edita a mano. |
| `presentacion_MF1443_3_UD2.alt.json` | Mapa `lámina + forma → alt text` que consume `postprocess_pptx.py`. |
| `postprocess_pptx.py` | Corrige lo que pierde la conversión: metadatos, alt text, fuente del marcador de fin de párrafo y marca nativa de «decorativo». |
| `check_deck.py` | Auditoría previa a la entrega: metadatos, notas, alt text, tipografía, tamaño mínimo y enlaces. |

## API mínima

```python
from deck import Deck, Slide
from theme import build, head, card, kpi   # build() devuelve el Deck ya temado

s = Slide(d, 'Nombre de la lámina')        # nombre estable: no cambies los ya usados
head(s, '03 · TIPOS', 'Título', 'Subtítulo opcional')
s.grid(2.0, 6.0, [8.6, 11.2, 10.0], filas, row_h=0.92, name='errores')
s.rect('CardBg', x, y, w, h, name='banda', desc='')   # desc='' = decorativa
s.text(x, y, w, h, [{'s': 'H2', 'r': [('Texto', None)]}])
s.text(x, y, w, h, [{'s': 'Body', 'r': [('Texto', None), ('Real Decreto Legislativo 1/1996', 'LinkSm', 'https://www.boe.es/...')]}])
s.footer('MF1443_3 · UD 2 · Medios y recursos gráficos', '8')
s.notes('Lo que se dice, no lo que se lee.')
```

Las coordenadas van en centímetros y la lámina mide **33,87 × 19,05 cm** (16:9).
`name` debe ser único en la diapositiva: el mapa de alt text se indexa por
`número de lámina + nombre`.

## Decisiones que conviene conocer

1. **Formato de origen `.fodp` y no `.pptx`.** El XML plano es escribible a mano,
   se versiona bien y LibreOffice lo convierte sin pérdidas de color ni de
   posición. Editar el `.pptx` a mano con `python-pptx` habría exigido reescribir
   el motor entero.
2. **Arial como única tipografía.** El `.pptx` la declara; en Linux,
   LibreOffice sustituye por Liberation Sans, que es métricamente idéntica (el
   PDF embebe `LiberationSans` y `NotoSans`), de modo que la paginación no cambia
   al abrirlo en Windows o Mac.
3. **Tres defectos de la conversión, corregidos en el posproceso.** LibreOffice
   exporta los párrafos con `endParaRPr` en Times New Roman (341 casos), deja
   vacíos los metadatos y no marca las formas como decorativas. Las tres cosas se
   arreglan sobre el `.pptx` ya generado, sin tocar el diseño.
4. **Las tablas no viajan como tablas.** `.fodp` → `.pptx` convierte la rejilla en
   formas independientes (no hay `<a:tbl>`), así que en PowerPoint se editan como
   cajas de texto. Es estable para proyectar y para exportar a PDF; si necesitas
   una tabla editable de verdad, ver `../retoques_powerpoint.md`.
5. **Notas del orador en todas las láminas.** Se escriben en el `.fodp` y
   sobreviven a la conversión (`notesSlide`). Son la parte que no se proyecta: lo
   que se dice, no lo que se lee.
6. **Nada de animaciones ni transiciones.** El módulo enseña a usarlas con
   criterio; la presentación que las explica no las necesita.
7. **Los enlaces van con el estilo fuera del `text:a`.** LibreOffice ignora el
   estilo de carácter puesto en `text:a` y, si `text:a` solo envuelve un
   `text:span`, se pierde el hipervínculo en la conversión. La forma que sí
   sobrevive es un `text:span` externo con el estilo (`LinkSm` o `LinkCard`) que
   envuelve a `text:a` con el texto directo dentro. Por eso `_spans` acepta
   tramos `(texto, estilo, url)` y `tstyle` entiende `underline`; los estilos
   de enlace están en `theme.py`.

## Verificación rápida

```bash
python3 check_deck.py ../presentacion_MF1443_3_UD2.pptx --strict; echo $?   # 0
pdftoppm -r 70 -png ../presentacion_MF1443_3_UD2.pdf /tmp/lamina            # revisión visual
```

Salida esperada: 10 diapositivas, 10 con notas, 136 decorativas marcadas, una
sola tipografía (Arial) y 9 pt como cuerpo mínimo.

## Lo que no automatiza esta carpeta

La revisión en PowerPoint o Google Slides (fuentes reales, panel de
accesibilidad, tablas y exportación final). Está en
[`../retoques_powerpoint.md`](../retoques_powerpoint.md).
