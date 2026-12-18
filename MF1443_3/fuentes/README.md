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
| `wkhtmltopdf` | guía-chuleta de la sesión en PDF (`--sin-pdf` genera solo el HTML) | `command -v wkhtmltopdf` |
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

## Guía del formador · el deck de la guía (19 láminas)

La guía del formador ([`../guia_formador_1.2.2.html`](../guia_formador_1.2.2.html))
tiene su propio deck: mismo contenido y mismo orden, con un tema nuevo
(`theme_canva.py`) de composición más de revista —bloques a sangre, la cifra
gigante del «0 complementos», tarjetas numeradas y llamadas de color—. Título a
40 pt y cuerpo a 20 pt: es para leer en pantalla o en PDF, no para proyectar
desde la última fila (para eso está el deck de aula de 13 láminas).

```bash
python3 generar_presentacion_guia_formador.py
soffice --headless --convert-to pptx --outdir .. presentacion_MF1443_3_guia_formador_1.2.2.fodp
soffice --headless --convert-to pdf  --outdir .. presentacion_MF1443_3_guia_formador_1.2.2.fodp
python3 postprocess_pptx.py ../presentacion_MF1443_3_guia_formador_1.2.2.pptx \
        --alt presentacion_MF1443_3_guia_formador_1.2.2.alt.json
python3 check_deck.py ../presentacion_MF1443_3_guia_formador_1.2.2.pptx --strict
```

| Archivo | Qué hace |
|---|---|
| `generar_presentacion_guia_formador.py` | Contenido de las 19 láminas de la guía (pasos 1 a 8, checklist, enlaces y cierre) y sus notas |
| `theme_canva.py` | Tema del deck-guía: escala 40/20, formas redondeadas, `chip()`, `cards()`, `numcards()`, `callout()`, `tile()` y `linklist()` |
| `presentacion_MF1443_3_guia_formador_1.2.2.fodp` | Origen generado del deck-guía |
| `presentacion_MF1443_3_guia_formador_1.2.2.alt.json` | Mapa `lámina + forma → alt text` del deck-guía |

`theme_canva.py` no redefine estilos de `theme_aula.py`: los suyos llevan sufijo
`G` (`TitleG`, `CardBodyG`, `CellSmG`…) y se miden con el mismo `block_h()`. Las
pastillas y las tarjetas usan `draw:corner-radius` (`radius=` en `Deck.graphic`),
que LibreOffice conserva al exportar el `.pptx`.

Ese `block_h()` del tema lleva el interlineado real de Impress: la línea se compone
sobre la caja natural de la fuente (≈1,115 em) y **después** se aplica el porcentaje
del estilo, así que 20 pt al 115 % ocupan 25,65 pt y no 23. El factor está medido
sobre el PDF con `pdftotext -bbox` (lámina 17) y sin él las tarjetas se quedan
cortas por una línea. `linklist()` mide además cada tramo a su cuerpo, porque un
enlace en negrita a 18 pt dentro de un párrafo de 19 pt no ocupa lo mismo.

## Taller de Google Slides · ejercicio evaluable (23 láminas)

Deck del taller de simulación que se hace en el aula con el móvil o el portátil:
`../guia_formador_1.2.2.html` da los pasos y esta presentación los proyecta.
Sigue el mismo tema de 40/20 que el deck-guía (`theme_canva.py`), ampliado en
`theme_ejercicio.py` con las piezas que pide una lámina didáctica: iconos en
cuadro de color, gráficas de barras hechas con formas, barra de reparto, teclas
dibujadas y listas de visto bueno.

Está pensado para alumnado con poca experiencia informática: incluye la lámina
«Modo de uso fácil» (cinco pasos numerados) y la de «Ventajas e inconvenientes»
(con el arreglo de cada inconveniente al lado). La paleta de `theme_ejercicio.py`
asigna un significado a cada color —azul = paso o arreglo, verde = ventaja o
visto bueno, rosa = error o inconveniente, ámbar = atención— y todos los pares
texto/fondo superan el contraste AA. El pie de cada lámina lleva el folio
`n / 23` para orientarse dentro del taller.

```bash
python3 generar_presentacion_ejercicio_slides.py
soffice --headless --convert-to pptx --outdir .. presentacion_MF1443_3_ejercicio_slides.fodp
soffice --headless --convert-to pdf  --outdir .. presentacion_MF1443_3_ejercicio_slides.fodp
python3 postprocess_pptx.py ../presentacion_MF1443_3_ejercicio_slides.pptx \
        --alt presentacion_MF1443_3_ejercicio_slides.alt.json
python3 check_deck.py ../presentacion_MF1443_3_ejercicio_slides.pptx --strict
```

Salida esperada: 23 diapositivas, 23 con notas, 312 decorativas marcadas, una
sola tipografía (Arial), 12 pt como tamaño mínimo (el pie) y un enlace externo:
la guía del formador, en la lámina de cierre.

| Archivo | Qué hace |
|---|---|
| `generar_presentacion_ejercicio_slides.py` | Contenido de las 23 láminas (modo de uso fácil, reto, recorrido, pantalla, edición, formato, insertar, gráficas, transiciones, opciones, permisos, Classroom, ventajas e inconvenientes, ejercicio, lista de comprobación, rúbrica y autocomprobación) y sus notas |
| `theme_ejercicio.py` | Sobre `theme_canva.py`: repinta la paleta con los colores accesibles del taller y añade `icon()`, `iconcard()`, `iconcards()`, `rowcards()`, `pills()`, `barchart()`, `stackbar()`, `keycaps()`, `ok_item()`, `bad_item()`, `checkcard()`, `color_key()`, `pro_item()` y `con_item()` |
| `presentacion_MF1443_3_ejercicio_slides.fodp` | Origen generado del deck del taller |
| `presentacion_MF1443_3_ejercicio_slides.alt.json` | Mapa `lámina + forma → alt text` del deck del taller |

Los glifos de icono son solo los que se dibujan en negro con las fuentes del
sistema: los de Liberation Sans (`► ▲ ■ ● → ← ⌂`) y los de DejaVu, que Impress usa
como reserva (`✓ ★ ✎ ☰ ⚑`). `▶` y `⚙` se descartan porque salen como emoji de
color y cambian según el equipo. La gráfica de líneas por diapositiva, la de
datos del taller, la barra de reparto de la rúbrica y las teclas de presentar
son **formas** dibujadas por el tema, no imágenes: se exportan a PDF sin
depender de nada externo y llevan su alt text.

### Copia en Google Slides

El `.pptx` está importado como presentación nativa en la cuenta
`crujeink@gmail.com`:

- Título: *Google Slides de principio a fin · taller de simulación · MF1443_3*
- Enlace: <https://docs.google.com/presentation/d/1QROUY04YsyTIWBAwKDd1BOSMU6tZiC8rVKhRs2li9AM/edit>
- ID de Drive: `1QROUY04YsyTIWBAwKDd1BOSMU6tZiC8rVKhRs2li9AM`

(La copia anterior de 21 láminas, `12Qgaga-4T0z_sIvAxNB3bKQZYbU4W4h6QykYyM2rc9w`,
se movió a la papelera al reimportar el deck corregido de 23 láminas.)

La importación se hace con `subir a Drive desde URL` y tipo de destino
`application/vnd.google-apps.presentation`: Drive descarga el `.pptx` de una URL
pública (rama temporal `slides-import-tmp` de este repo, borrada después) y lo
convierte. Al abrirla se comprueban las 23 láminas, el 16:9, la fuente Arial y
que las notas del orador llegan con su texto. Si se regenera el deck, conviene
repetir la importación con otro nombre o subir el `.pptx` nuevo con
«Abrir con → Google Slides» desde Drive para no dejar dos copias vivas.

## Sesión formativa de Google Slides (9 láminas)

Deck breve (20–30 minutos) para alumnado de nivel básico: qué es Google Slides,
cómo se crea, cómo se insertan imágenes y texto, los cuatro menús que se usan,
cómo se guarda y se comparte, ventajas e inconvenientes, una práctica guiada y
el cierre. Reutiliza el tema 40/20 (`theme_canva.py` + `theme_ejercicio.py`) y
es el único deck de la carpeta con elementos no estáticos: el GIF de la portada,
el vídeo de práctica (34 s) incrustado en la lámina 2 —el posproceso mete el mp4
en el `.pptx`, sobre la imagen del póster, y lo deja en reproducción automática—
y una transición nativa de «cortinilla» en las nueve láminas.

```bash
python3 generar_presentacion_sesion_google_slides.py
soffice --headless --convert-to pptx --outdir .. presentacion_MF1443_3_sesion_google_slides.fodp
soffice --headless --convert-to pdf  --outdir .. presentacion_MF1443_3_sesion_google_slides.fodp
python3 postprocess_pptx.py ../presentacion_MF1443_3_sesion_google_slides.pptx \
        --alt presentacion_MF1443_3_sesion_google_slides.alt.json \
        --transition 1-9=wipe:l:800 \
        --video 2:poster-video=presentacion_MF1443_3_sesion_google_slides/video_sesion_google_slides.mp4
python3 check_deck.py ../presentacion_MF1443_3_sesion_google_slides.pptx --strict
python3 generar_guia_chuleta_sesion_google_slides.py   # ../guia_chuleta_sesion_google_slides.pdf
```

Las notas del orador las escribe `guion_sesion_google_slides.py`
(`guion.notas('clave')`): si cambian los tiempos o el guion, se regeneran deck
y chuleta en la misma pasada y los dos dicen lo mismo. El detalle está en
«Guía-chuleta sincronizada y reloj único», justo debajo de la tabla de archivos.

Salida esperada: 9 diapositivas, 9 con notas, 89 decorativas marcadas y 5 formas
con descripción, una sola tipografía (Arial), 12 pt como tamaño mínimo y, en el
resumen del posproceso, «transiciones: 9 láminas — wipe:l a 800 ms × 9» y
«vídeo: lámina 2 · poster-video → ppt/media/video_sesion_google_slides.mp4
(incrustado, 3.9 MB)».

| Archivo | Qué hace |
|---|---|
| `generar_presentacion_sesion_google_slides.py` | Contenido de las 9 láminas, notas del orador (que salen del guion) y alt text de capturas y vídeo |
| `guion_sesion_google_slides.py` | Fuente única de los relojes: tramo, hitos, guion literal, recorte exprés y validación de que cada guion cabe |
| `generar_guia_chuleta_sesion_google_slides.py` | Genera la guía-chuleta de 10 páginas (HTML y PDF) a partir del guion |
| `presentacion_MF1443_3_sesion_google_slides/` | Materiales de la sesión: tres capturas, `portada_editor_fuente.gif` (original), `portada_animada.gif` (el que va en la lámina), `video_poster.jpg` y el vídeo de la práctica (`.mp4`) |
| `hacer_gif_portada.py` | Recorta la ventana del editor de `portada_editor_fuente.gif` y la recompone sobre blanco para `portada_animada.gif`; el pastel de la portada lo dibuja la lámina (`pastel_bg`) |
| `presentacion_MF1443_3_sesion_google_slides.fodp` | Origen generado del deck de la sesión |
| `presentacion_MF1443_3_sesion_google_slides.alt.json` | Mapa `lámina + forma → alt text` del deck de la sesión |

### Guía-chuleta sincronizada y reloj único

`guion_sesion_google_slides.py` es la **fuente única de verdad** de esta sesión.
De él salen dos cosas a la vez, para que nunca digan números distintos:

- las **notas del orador** del deck (`guion.notas('clave')`, una llamada por
  lámina en el generador) —primera línea `Tiempo: 4:00, … (reloj 1:00–5:00,
  lámina 2 / 9).`, debajo el guion en orden con sus avisos `▶`, lo que hay que
  hacer en pantalla, la frase-puente y el recorte exprés—;
- la **guía-chuleta** impresa, 10 páginas A4: la primera con la tabla maestra de
  los dos relojes (30:00 y 20:00), cómo se usa y la sincronía con el deck, y una
  página por lámina con «qué se ve», el guion literal, los hitos, «en pantalla»,
  «si vas justo» y la frase-puente.

```bash
python3 guion_sesion_google_slides.py                    # imprime la tabla de relojes y valida
python3 generar_guia_chuleta_sesion_google_slides.py     # ../guia_chuleta_sesion_google_slides.html + .pdf
python3 generar_guia_chuleta_sesion_google_slides.py --sin-pdf   # solo el HTML (sin wkhtmltopdf)
```

Dos relojes, los dos con la suma exacta de lo que se anuncia en portada y cierre:

| Reloj | Total | Cómo se obtiene |
|---|---|---|
| completo | 30:00 (`SESION_S`) | los tramos `dur` de las nueve láminas |
| exprés | 20:00 (`CORTA_S`) | los tramos `dur_corta`; la práctica de la lámina 8 sigue siendo de 8:00, como dice la propia lámina |

El **vídeo de la lámina 2** (34 s, arranca solo) y la **cortinilla** de 0,8 s de
cada cambio van **dentro** del tramo de su lámina: no se suman aparte, y el
presupuesto de voz de la lámina 2 descuenta esos 34 s. El ritmo de dicción con
el que se mide todo es `PPM = 130` palabras/min (aula, con pausas): `palabras *
60 / PPM` es lo que se tarda en leer el guion. `check()` —que se llama solo al
inicio de los dos generadores— falla con el detalle si un guion no cabe en su
tramo, si los hitos se salen o van desordenados, si los totales no suman 30:00 y
20:00 exactos o si una clave de lámina se repite; antes de generar nada.

La chuleta comprueba así la frase que hace de puente con el deck: la línea
`Tiempo: …` es idéntica en la página de la lámina y en las notas del orador, y
el pie de cada página lleva «lámina n / 9 · página n de 10».

Dos convenciones del tema que empezaron aquí y afectan a cualquier deck:
`TITLE_INSET` y `BODY_INSET` (`theme_canva.py`) sustituyen a las viejas medidas
`w - 1,15` / `w - 1,35`; el marco de texto que dibuja `card()` no añade margen
interno, así que medir 5 mm **por debajo** de la caja real es lo que evita líneas
falsas y tarjetas con una línea de más (un párrafo de más son casi 2 cm). Las
pastillas pastel (`CHIP_LIGHT`: `ChipLIndigo`, `ChipLTeal`, `ChipLMagenta`,
`ChipLAmber`) llevan tinta `ChipTextD`: cada par pasa de 11:1 y sirven igual
sobre blanco —portada y cierre claros, con `pastel_bg`— que sobre un impacto
oscuro; el blanco sobre las cuatro pastillas saturadas no llegaba a AA en
ámbar. `chip()` y `chips()` aceptan `style='ChipTextD'` para eso.

### Transición de lámina (`--transition`)

Impress exporta el `<p:transition>` **vacío** dentro de un `mc:AlternateContent`
—el envoltorio que usa para no romper PowerPoint 2007—, así que el `.pptx` sale
sin efecto al pasar de lámina aunque el `.fodp` no lleve nada raro. Con
`--transition` el posproceso rellena ese nodo, o lo inserta tras
`cSld`/`clrMapOvr` si no existe, con un efecto nativo y su duración (`p14:dur` en
el `mc:Choice`, `spd` heredado en el `Fallback`):

```bash
--transition 1-9=wipe:l:800     # cortinilla desde la izquierda, 0,8 s (el de la sesión)
--transition all=fade           # desvanecer
--transition 2,4,7=push:u:500   # empujar hacia arriba, 0,5 s
```

`LÁMINAS` admite `all`/`todas`, rangos (`1-9`) y listas (`2,4,7`); el efecto es
`wipe`, `push`, `cover` o `fade`, con dirección `l`, `r`, `u`, `d` en los tres
primeros (por defecto `l`) y `MS` por defecto 800. La opción se puede repetir y
es **opt-in**: el resto de decks se quedan sin transición, como explica el punto
6 de «Decisiones». Se comprueba con la vuelta completa —volver a convertir el
`.pptx` parcheado con `soffice --convert-to pptx` y ver que se reescribe
`<p:wipe dir="l" p14:dur="800">`—, que es la prueba de que Impress lo lee como
transición propia y no como un nodo ignorado.

### Vídeo incrustado (`--video`)

Impress **no exporta vídeo**: el `.pptx` sale con el póster (un `p:pic` normal)
pero sin el mp4 en `ppt/media`, sin relación y sin animación. Con `--video` el
posproceso incrusta el archivo en esa imagen y le añade lo que escribe
PowerPoint:

- dos relaciones en `ppt/slides/_rels/slideN.xml.rels`: tipo `…/video` para
  `a:videoFile r:link` y tipo `…/media` para `p14:media r:embed`, que va en un
  `p:extLst` con el GUID `{DAA4B4D4-6D71-4841-9C94-3DE7FCFB9230}`;
- el mp4 como parte `ppt/media/…` y un `Default Extension="mp4"` con
  `video/mp4` en `[Content_Types].xml`;
- un `p:timing` al final de `p:sld` (después del `mc:AlternateContent` de la
  transición) con `presetClass="mediacall"` y `p:cmd cmd="playFrom(0.0)"` sobre
  el `spid` de la imagen: el vídeo arranca solo al entrar en la lámina.

El póster sigue siendo el `p:blipFill` de la forma, así que se ve en la miniatura
y en cualquier visor que no reproduzca el vídeo. La opción se puede repetir
(`--video LÁMINA:FORMA=RUTA.mp4`) y es idempotente: si la forma ya lleva
`a:videoFile`, no se toca. Comprobado con LibreOffice —al reconvertir el `.pptx`
parcheado la lámina 2 sigue pintando el póster y el mp4 sale idéntico byte a
byte— y con `check_deck.py --strict`, que sigue dando «listo para entregar».

### Copia en Google Slides

El `.pptx` está importado como presentación nativa en la cuenta
`crujeink@gmail.com`, en la raíz de Mi unidad:

- Título: *SESIÓN FORMATIVA – Presentación Multimedia – Google Slides (9 láminas · MF1443_3) · v4*
- Enlace: <https://docs.google.com/presentation/d/1SYhBT2OzLe2gjsAd4b9S7bujmKxFwniX_ryxljK7kfY/edit>
- ID de Drive: `1SYhBT2OzLe2gjsAd4b9S7bujmKxFwniX_ryxljK7kfY`

Es la versión clara (portada y cierre en pastel, GIF sobre blanco) con el vídeo
incrustado en el `.pptx`. Se importa igual que el taller: `subir a Drive desde URL`
con tipo de destino `application/vnd.google-apps.presentation`, sirviendo el `.pptx`
desde una rama temporal de este repo (`import/sesion-google-slides-v4`, borrada al
terminar) para que la URL sea pública. Al abrirla: 9 láminas y 16:9
(12192000 × 6858000 EMU). Dos cosas solo se pueden dar por buenas a ojo en
*Presentar → Animaciones* y en el selector de fuente: la cortinilla (la API de
Slides no expone las transiciones de lámina) y que Arial no se haya sustituido por
una fuente del sistema.

**El vídeo no ha viajado en la importación.** Comprobado con la API de Slides
(`presentations.get` sobre la lámina 2): solo hay una imagen —el póster—, ningún
elemento `video`. La importación de medios de PowerPoint no está garantizada y esta
vez no ha entrado, así que en la copia de Drive se sustituye en la lámina 2 con
*Insertar → Vídeo → Subir* y el `.mp4` de la carpeta de materiales
(`video_sesion_google_slides.mp4`), que es el mismo archivo que va incrustado en el
`.pptx`; después, en *Presentar → Animaciones* del vídeo: «Iniciar automáticamente».

La versión anterior de este deck, sin los arreglos de contraste ni la cortinilla
(`1Bp1S8_MDIZ_04Lzf2M2b3DwYkMoEDBHUMS0pPsODybo`), y la anterior a esa
(`1MEtSrzr1zFj7dhxFM1rfKMD3COCmxKVIaTlnt8ZvFUU`), siguen vivas hasta que se decida
borrarlas; la versión publicada es la de arriba.

### Vídeo-resumen narrado (10:19)

`../video_resumen_google_slides.mp4` es la versión contada de esta sesión: 13
capítulos, 1920×1080 a 25 fps, H.264 + AAC, con las nueve láminas del deck, tres
insertos de capturas reales con rótulo y pie, el clip de práctica de 34 s
incrustado en su capítulo y la frase del guion **quemada como subtítulo** en una
franja negra fija de 120 px al pie (fondo negro, texto blanco, una o dos líneas
equilibradas): el texto no depende del fondo de la lámina y se lee siempre. No
hay que montar nada a mano: el texto sale del mismo guion que las notas del
orador y la voz la pone Google TTS. **No hace falta ffmpeg ni espeak** (no están
en esta máquina); se monta con GStreamer y con la voz que se descarga una vez y
se queda en caché.

```bash
python3 generar_video_resumen_google_slides.py                  # voz + mp4 + .srt + póster
python3 generar_video_resumen_google_slides.py --solo-guion     # valida el guion y sale
python3 generar_video_resumen_google_slides.py --refrescar-voz  # vuelve a pedir toda la voz
```

Requisitos: `pdftoppm` (láminas), `Pillow` + Liberation Sans (insertos), GStreamer
1.24 con `x264enc`, `avenc_aac`, `mp4mux`, `mpegaudioparse`/`mpg123audiodec`,
`multifilesink` y `gst-discoverer-1.0`, y salida a internet para las 53 frases
(mp3 de 24 kHz). Comprobación: `command -v gst-launch-1.0 pdftoppm` y
`gst-inspect-1.0 x264enc avenc_aac mp4mux`.

Se cuenta en **fotogramas enteros de 25 fps sobre la duración real del audio**:
cada frase ocupa los fotogramas que pida su mp3 más `PAUSA_S = 0,45` s, cada
capítulo `PAUSA_TRAMO_S = 0,7` s, y el capítulo del clip se rellena hasta sus 848
fotogramas, así que voz y vídeo no se desfasan aunque el TTS cambie de ritmo.
El subtítulo de cada frase aguanta en la franja hasta que empieza la siguiente
(así no parpadea en las pausas) y calla en los cambios de capítulo. `check()` de
`guion_video_resumen_google_slides.py` —puerta antes de generar— exige entre 9:20
y 10:40 de voz y que el clip quepa en su capítulo; si no, falla con el detalle.

| # | Capítulo | Tramo | Visual |
|---|---|---|---|
| 1 | Diez minutos para tu primera presentación | 0:00–0:26 | lámina 1 |
| 2 | Qué es Google Slides: tres ideas | 0:26–1:12 | lámina 2 |
| 3 | Dónde está Presentaciones | 1:12–1:37 | inserto `apps` (menú de aplicaciones) |
| 4 | En blanco o con plantilla | 1:37–2:29 | lámina 3 |
| 5 | La galería de plantillas y lo reciente | 2:29–3:07 | inserto `plantillas` (página de inicio) |
| 6 | Imagen y texto: los tres clics | 3:07–4:13 | lámina 4 |
| 7 | Los cuatro menús que se usan | 4:13–5:08 | lámina 5 |
| 8 | Se guarda solo y se comparte con un clic | 5:08–6:35 | lámina 6 |
| 9 | El botón Compartir en detalle | 6:35–7:27 | inserto `boton` (recorte con el candado enmarcado) |
| 10 | Lo bueno y lo que conviene saber | 7:27–8:18 | lámina 7 |
| 11 | Ejemplo real: abrir Drive y crear (34 s) | 8:18–8:52 | clip de práctica, fotograma a fotograma |
| 12 | Práctica en cinco pasos | 8:52–9:45 | lámina 8 |
| 13 | Tres ideas para llevarte | 9:45–10:19 | lámina 9 |

Además del mp4 salen `../video_resumen_google_slides.srt` (un subtítulo por
frase, con los tiempos reales) y `../video_resumen_google_slides_poster.jpg`.
La carpeta de trabajo `video_resumen_google_slides/` guarda láminas, insertos,
los 848 JPEG del clip, el WAV maestro y la caché de voz (`voz/<sha1>.mp3` + `.wav`);
se puede borrar entera —se regenera y la caché evita volver a pedir lo mismo—.

Tres cosas aprendidas al montarlo, por si se toca el codificador: el `appsrc` va
**por señal `need-data` con la cola topada** (`max-bytes` = 4 fotogramas), no
empujando en bucle; el empuje a ciegas (por defecto `block=false`) llena la cola
más rápido de lo que `x264enc` consume y el proceso acaba en el OOM killer del
kernel tras 10 GB de RSS. El mp3 de Google TTS no lo decodifica `mpg123audiodec`
a pelo: necesita `mpegaudioparse` delante. Y `videoconvert` entrega RGB, así que
sin forzar `video/x-raw,format=I420` antes de `x264enc` el mp4 sale en
**H.264 High 4:4:4** y hay reproductores, navegadores y presentadores que no lo
abren; `verificar()` lo comprueba y falla si aparece «4:4:4».

## UD 4 · Internet: conceptos asociados (15 láminas)

Actividad de la UD 4: nueve conceptos (WWW, HTTP/HTTPS, URL, HTML, CSS,
JavaScript, servidores web, IP y navegadores) con su significado, su uso, un
esquema, su aplicación didáctica, foto e icono propios y una gráfica de
navegadores (StatCounter, nov. 2026). Incluye una lámina de ventajas y límites
en el proceso de enseñanza-aprendizaje y cierra con la de agradecimiento de
Antonio Jesús y Jacob. Tema pastel `theme_internet.py` y fotos en
`../*.jpg/.jpeg/.png` recortadas a `presentacion_MF1443_3_UD4_fotos/`.

```bash
python3 generar_presentacion_ud4.py
soffice --headless --convert-to pptx --outdir .. presentacion_MF1443_3_UD4.fodp
soffice --headless --convert-to pdf  --outdir .. presentacion_MF1443_3_UD4.fodp
python3 postprocess_pptx.py ../presentacion_MF1443_3_UD4.pptx \
        --alt presentacion_MF1443_3_UD4.alt.json \
        --animate presentacion_MF1443_3_UD4.anim.json \
        --transition 1=fade --transition 2=push:u:700 --transition 3=cover:r:800 \
        --transition 4=wipe:l:800 --transition 5=push:r:700 --transition 6=cover:u:800 \
        --transition 7=wipe:u:800 --transition 8=push:d:700 --transition 9=cover:l:800 \
        --transition 10=wipe:d:800 --transition 11=push:l:700 --transition 12=cover:d:800 \
        --transition 13=wipe:r:800 --transition 14=split:horz-in:800 \
        --transition 15=split:vert-out:800
python3 check_deck.py ../presentacion_MF1443_3_UD4.pptx --strict
```

Salida esperada: 15 diapositivas, 15 con notas, 294 formas con alt text,
223 decorativas marcadas, una sola tipografía (Arial), 15 transiciones distintas
(una por lámina, con `split` en las dos últimas) y 560 animaciones de entrada
(fade, fade-up y wipes). El
`--animate` lee el `.anim.json` que escribe `Slide.animate` y construye el
`p:timing` nativo; el HTML gemelo es
[`../presentacion_MF1443_3_UD4.html`](../presentacion_MF1443_3_UD4.html), con
una transición CSS distinta por lámina y modo presentación.

| Archivo | Qué hace |
|---|---|
| `generar_presentacion_ud4.py` | Contenido de las 13 láminas, notas, fotos, alt text y animaciones (`Slide.animate`) |
| `theme_internet.py` | Tema pastel «happy friendly»: paleta, fondos, tarjetas, iconos, botones y gráfica |
| `iconos_internet.py` | Dibuja con Pillow los iconos PNG 512×512 en `presentacion_MF1443_3_UD4_iconos/` |
| `presentacion_MF1443_3_UD4.fodp` · `.alt.json` · `.anim.json` | Origen generado y mapas de alt text y animaciones |
| `presentacion_MF1443_3_UD4_fotos/` | Fotos recortadas a cuadrado que se incrustan en el `.pptx` |

## Archivos
| Archivo | Qué hace |
|---|---|
| `guion_video_resumen_google_slides.py` | Fuente única del vídeo-resumen: 13 capítulos con su voz, los 3 insertos, el clip y `check()` (duración, palabras, ventana 9:20–10:40). |
| `generar_video_resumen_google_slides.py` | Monta el vídeo con GStreamer y Google TTS: láminas a 1080p, insertos con PIL, voz cacheada, WAV maestro, mp4, `.srt` y póster. |
| `deck.py` | Motor XML: escribe el `.fodp` (`Deck`, `Slide`) y el mapa de alt text. Sin dependencias externas. |
| `theme.py` | Paleta, estilos de párrafo, formas, `head()`, `card()` y `kpi()`. Tocar aquí cambia las diez láminas a la vez. |
| `theme_aula.py` | La misma paleta y los mismos componentes en escala de proyección (cuerpo 24–28 pt), con altura de tarjeta y banda medida con PIL. |
| `theme_canva.py` | El tema del deck-guía: títulos 40, cuerpo 20, formas redondeadas, pastillas de color y los dos fondos, `dark_bg` (impacto) y `pastel_bg` (blanco con manchas pastel). |
| `theme_ejercicio.py` | Ampliación del tema anterior para el taller: paleta accesible (un color = una idea), iconos, tarjetas con icono, barras, reparto, teclas y leyenda de colores. |
| `generar_presentacion_ejercicio_slides.py` | Contenido de las 23 láminas del taller-ejercicio de Google Slides. |
| `generar_presentacion_guia_formador.py` | Contenido de las 19 láminas de la guía del formador. |
| `generar_presentacion_sesion_google_slides.py` | Contenido de las 9 láminas de la sesión de Google Slides, con la transición y el vídeo documentados en su cadena de conversión. |
| `guion_sesion_google_slides.py` | Fuente única de los relojes de la sesión: tramos, hitos, guion literal, recorte exprés, `notas()` para el deck y `check()`. |
| `generar_guia_chuleta_sesion_google_slides.py` | Vuelca ese guion en la guía-chuleta de 10 páginas (`../guia_chuleta_sesion_google_slides.html` y `.pdf`). |
| `generar_presentacion_112_aula.py` | Contenido de las trece láminas que se proyectan en clase (epígrafe 1.2.2). |
| `generar_presentacion_ud2.py` | Contenido de las diez diapositivas, notas del orador y nombres accesibles. |
| `generar_presentacion_ud3.py` | Contenido de las trece láminas de la UD 3, con sus bandas, tarjetas y notas. |
| `presentacion_MF1443_3_UD2.fodp` | Origen generado: XML plano de LibreOffice. No se edita a mano. |
| `presentacion_MF1443_3_UD2.alt.json` | Mapa `lámina + forma → alt text` que consume `postprocess_pptx.py`. |
| `postprocess_pptx.py` | Corrige lo que pierde la conversión: metadatos, alt text, fuente del marcador de fin de párrafo, marca nativa de «decorativo» y, con `--transition`, la transición de lámina; con `--video`, incrusta el mp4 en la imagen del póster y lo deja en reproducción automática. |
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
6. **Nada de animaciones ni transiciones, salvo donde se pide.** El módulo
   enseña a usarlas con criterio; la presentación que las explica no las
   necesita. La única excepción es la sesión de 9 láminas, que lleva una
   «cortinilla» nativa (`wipe` desde la izquierda, 0,8 s) añadida con
   `--transition 1-9=wipe:l:800`: es opt-in, así que el resto de decks sale sin
   transición aunque se regenere la carpeta entera. Esa misma sesión es la única
   que lleva un vídeo incrustado (`--video`): el mp4 de práctica, con
   reproducción automática, sobre la imagen del póster en la lámina 2.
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
