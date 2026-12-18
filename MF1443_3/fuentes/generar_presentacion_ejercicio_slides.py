#!/usr/bin/env python3
"""Genera el deck-ejercicio de Google Slides (23 láminas).

Taller de simulación para el módulo MF1443_3: qué es Google Slides, cómo se
usa, qué opciones tiene y un ejercicio guiado (una clase en cinco diapositivas)
con su lista de comprobación, su rúbrica y una autocomprobación. Lenguaje de
aula, sin tecnicismos, con esquemas, iconos y dos gráficas hechas con formas.

Incluye dos láminas de apoyo para alumnado con poca experiencia informática:
«Modo de uso fácil» (cinco pasos) y «Ventajas e inconvenientes» (con el
arreglo de cada inconveniente al lado).

Uso:
    python3 generar_presentacion_ejercicio_slides.py
    soffice --headless --convert-to pptx --outdir .. presentacion_MF1443_3_ejercicio_slides.fodp
    soffice --headless --convert-to pdf  --outdir .. presentacion_MF1443_3_ejercicio_slides.fodp
    python3 postprocess_pptx.py ../presentacion_MF1443_3_ejercicio_slides.pptx \\
            --alt presentacion_MF1443_3_ejercicio_slides.alt.json
    python3 check_deck.py ../presentacion_MF1443_3_ejercicio_slides.pptx --strict
"""
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

from deck import Slide as _Slide  # noqa: E402
from theme_aula import check_space  # noqa: E402
from theme_ejercicio import (  # noqa: E402
    build, iconcards, iconcard, rowcards, icon, pills, barchart, stackbar, keycaps,
    ok_item, bad_item, checkcard, check_need, _badge, color_key, pro_item,
    con_item,
)
from theme_canva import (  # noqa: E402
    head, cards, numcards, callout, chip, chips, dark_bg, footer_dark,
    linklist, tile, block_h,
)

SRC = os.path.join(BASE, 'presentacion_MF1443_3_ejercicio_slides')
AUTOR = 'Aj Fonts · CEFI Formación (Almonte)'
PIE = 'MF1443_3 · Taller de Google Slides · simulación'
GUIA = 'https://avworks-formacion.github.io/ssce0110/MF1443_3/guia_formador_1.2.2.html'
GUIA_TXT = 'avworks-formacion.github.io/ssce0110/MF1443_3/guia_formador_1.2.2.html'
TOTAL = 23  # láminas del deck: el pie muestra «n / TOTAL» para orientarse


class Slide(_Slide):
    """Lámina del taller: el pie lleva el folio «n / 23» en vez de solo «n»."""

    def footer(self, left, right):
        return super().footer(left, '%d / %d' % (self.n, TOTAL))


d = build()
d.meta(
    title='Google Slides de principio a fin · taller de simulación · MF1443_3',
    author=AUTOR,
    subject='SSCE0110 · MF1443_3 · taller de Google Slides',
    description=('Veintitrés láminas para un taller de simulación sobre Google '
                 'Slides: modo de uso fácil en cinco pasos, el reto, la pantalla, '
                 'cómo se edita y se da formato, qué se inserta, dos gráficas, '
                 'transiciones, opciones, permisos, Classroom, ventajas e '
                 'inconvenientes, un ejercicio de cinco diapositivas con lista de '
                 'comprobación, rúbrica y autocomprobación.'),
    keywords=('SSCE0110, MF1443_3, Google Slides, taller, simulación, ejercicio, '
              'diapositivas, gráficas, Classroom'),
)

# ---------- 1 · PORTADA ----------
s = Slide(d, 'Portada')
dark_bg(s)
chip(s, 2.3, 2.6, 'TALLER · SIMULACIÓN', 'BtnTeal')
s.text(2.3, 4.05, 28.6, 4.9,
       [{'s': 'TitleD', 'r': [('Google Slides, de principio a fin', None)]}],
       name='titulo')
s.text(2.3, 9.5, 26.6, 3.2,
       [{'s': 'SubLD', 'r': [('Montar, compartir y presentar una clase: los pasos que se tocan, '
                             'las opciones que importan y una gráfica que lo explica.', None)]}],
       name='subtitulo')
chips(s, 2.3, 13.4, [('23 LÁMINAS', 'BtnTeal'), ('90 MINUTOS', 'BtnMagenta'),
                     ('0 INSTALACIONES', 'BtnAmber')])
footer_dark(s, 'SSCE0110 · Aj Fonts · CEFI Formación (Almonte) · revisado el 16/12/2026',
            '%d / %d' % (s.n, TOTAL))
s.notes('Qué decir: esto no es un curso de informática; es una simulación para perder el miedo a la herramienta.\n'
        'Se hace todo a la vez: el formador proyecta y cada uno repite en su portátil o en su móvil.\n'
        'Al final hay un ejercicio corto (una clase en cinco diapositivas) con lista de comprobación y rúbrica.')

# ---------- 2 · EL RETO ----------
s = Slide(d, 'Reto')
y = head(s, 'EL RETO', 'Tu clase en cinco diapositivas',
         'Simulación: cada uno monta una mini clase y la presenta en un minuto.')
b = cards(s, y, [
    ('Qué vas a hacer',
     [{'s': 'CardBodyG', 'r': [('Cinco diapositivas con una idea cada una, un gráfico '
                                   'con tus números y la nota del orador escrita.', None)]}]),
    ('Cuánto tienes',
     [{'s': 'CardBodyG', 'r': [('Quince minutos para montarla y un minuto para '
                                   'presentarla al grupo.', None)]}], 'PillTeal'),
    ('Con qué',
     [{'s': 'CardBodyG', 'r': [('Una cuenta de Google y un navegador. Ni programas, '
                                   'ni complementos, ni instalar nada.', None)]}], 'PillMagenta'),
])
callout(s, b + 0.5, 'ok',
        [{'s': 'BodySG', 'r': [('Se evalúa la claridad, no la herramienta: ', None),
                               ('si el grupo entiende tu idea en un minuto, está bien hecha.', 'AccentSpanG')]}])
s.footer(PIE, '2')
s.notes('Qué decir: la simulación tiene trampa buena: el tiempo es corto a propósito.\n'
        'Quince minutos para construir y uno para presentar obligan a escribir poco y pensar la idea.\n'
        'Lo que se evalúa es si el grupo entiende la idea; la herramienta es solo el soporte.')

# ---------- 3 · MODO DE USO FÁCIL ----------
s = Slide(d, 'ModoUso')
y = head(s, 'EMPIEZA AQUÍ', 'Modo de uso fácil: cinco pasos',
         'Si solo te llevas una lámina, que sea esta. Se hace en este orden.')
b = numcards(s, y, [
    ('1', 'Entra',
     [{'s': 'CardBodyG', 'r': [('Entra en Google Drive con tu cuenta.', None)]}]),
    ('2', 'Crea',
     [{'s': 'CardBodyG', 'r': [('Botón «Nuevo» → Google Slides → En blanco.', None)]}]),
    ('3', 'Escribe',
     [{'s': 'CardBodyG', 'r': [('Doble clic y escribe una idea por diapositiva.', None)]}]),
    ('4', 'Comparte',
     [{'s': 'CardBodyG', 'r': [('Botón «Compartir» y elige el permiso.', None)]}],
     'BtnTeal'),
    ('5', 'Presenta',
     [{'s': 'CardBodyG', 'r': [('Botón «Presentar». Avanza con → y sal con Esc.', None)]}],
     'BtnTeal'),
], 5.64, 0.4)
b = callout(s, b + 0.45, 'ok',
            [{'s': 'BodySG', 'r': [('Atajo que se usa siempre: ', None),
                                   ('Ctrl + M añade una diapositiva y Ctrl + Z deshace el último cambio.', 'AccentSpanG')]}])
check_space(b, 'cierre de la lámina de modo de uso')
s.footer(PIE, '3')
s.notes('Qué decir: esta es la receta mínima para empezar hoy mismo, aunque nunca hayas abierto Google Slides.\n'
        'Se hace a la vez, paso a paso, y se espera en cada paso a que todo el grupo lo tenga hecho.\n'
        'El paso 4 (Compartir) y el 5 (Presentar) se pueden probar en cuanto haya una diapositiva escrita.\n'
        'Los colores ayudan: azul = lo que se hace; verde = lo que ya está hecho o se comparte.')

# ---------- 4 · EL RECORRIDO ----------
s = Slide(d, 'Recorrido')
y = head(s, 'EL RECORRIDO', 'Seis paradas y a presentar',
         'El mismo orden que vas a seguir en tu ordenador, con el formador proyectando a la vez.')
b = rowcards(s, y, [
    ('1', 'Indigo', 'Abrir', [{'s': 'CardBodyG', 'r': [('Entra y mira.', None)]}]),
    ('2', 'Teal', 'Editar', [{'s': 'CardBodyG', 'r': [('Escribe y ordena.', None)]}]),
    ('3', 'Magenta', 'Formato', [{'s': 'CardBodyG', 'r': [('Tema y contraste.', None)]}]),
], w=9.6, gap=0.5)
b = rowcards(s, b + 0.35, [
    ('4', 'Amber', 'Insertar', [{'s': 'CardBodyG', 'r': [('Imagen y gráfico.', None)]}]),
    ('5', 'Teal', 'Compartir', [{'s': 'CardBodyG', 'r': [('Permisos y enlace.', None)]}]),
    ('6', 'Indigo', 'Presentar', [{'s': 'CardBodyG', 'r': [('Notas y tiempo.', None)]}]),
], w=9.6, gap=0.5)
callout(s, b + 0.5, 'info',
        [{'s': 'BodySG', 'r': [('Un minuto por parada: ', None),
                               ('se explica, se toca y se sigue. Lo que no dé tiempo, queda anotado para el ejercicio.', 'AccentSpanG')]}])
s.footer(PIE, '3')
s.notes('Qué decir: el taller sigue este orden y cada parada tiene su lámina delante.\n'
        'No se avanza sin tocar: si alguien se pierde, levanta la mano en la parada, no al final.\n'
        'La parada 6 (presentar) se hace dos veces: una de prueba y una buena.')

# ---------- 5 · UN ARCHIVO, TRES VISTAS ----------
s = Slide(d, 'TresVistas')
y = head(s, 'CÓMO FUNCIONA', 'Un archivo, tres vistas',
         'Lo que haces en una se ve en las otras: no son tres archivos, es el mismo.')
b = iconcards(s, y, [
    ('⌂', 'Indigo', 'Drive',
     [{'s': 'CardBodyG', 'r': [('Vive aquí y desde aquí se comparte.', None)]}]),
    ('✎', 'Teal', 'Slides',
     [{'s': 'CardBodyG', 'r': [('El editor: se escribe y se da formato.', None)]}]),
    ('►', 'Magenta', 'Presentar',
     [{'s': 'CardBodyG', 'r': [('La proyección, a pantalla completa.', None)]}]),
], w=8.6, gap=2.0)
for ax in (10.6, 21.2):
    s.text(ax, y + 2.55, 2.0, 1.0, [{'s': 'ArrMid', 'r': [('→', None)]}],
           anchor='frMid')
b = callout(s, b + 0.5, 'info',
            [{'s': 'BodySG', 'r': [('Cambias una coma en Slides y el proyector ya la enseña: ', None),
                                   ('es el mismo archivo, no una copia.', 'AccentSpanG')]}])
b = tile(s, 2.0, b + 0.4, 29.8,
         'La cuarta vista son las notas del orador: solo las ves tú al presentar.')
check_space(b, 'cierre de la lámina 4')
s.footer(PIE, '4')
s.notes('Qué decir: la primera duda de todo el mundo es dónde está el archivo. Está en Drive, se edita en Slides y se enseña con Presentar.\n'
        'Son tres vistas del mismo documento: si compartes el enlace y alguien edita, lo ves al momento.\n'
        'Las notas del orador van dentro del archivo, pero no se proyectan: son tu guion.')

# ---------- 6 · LA PANTALLA ----------
s = Slide(d, 'Pantalla')
y = head(s, 'LA PANTALLA', 'La pantalla de Google Slides',
         'Cinco zonas y ya está: lo demás se aprende tocando.')
x0, w0 = 2.0, 19.4
y0 = y + 0.15
# leyenda de las cinco zonas: se mide primero para igualar la altura del esquema
lx, lw = 22.2, 9.6
rows = [
    ('1', 'Menú', 'archivo, insertar y formato'),
    ('2', 'Herramientas', 'lo que usas cada minuto'),
    ('3', 'Miniaturas', 'el orden de la clase'),
    ('4', 'Lienzo', 'lo que se proyecta'),
    ('5', 'Presentar', 'el botón que lo lanza'),
]


def _legend_row(s, num, title, desc):
    return block_h(s, [{'s': 'BodySG', 'r': [(title, 'AccentSpanG'), (' · ' + desc, None)]}],
                   lw - 1.6) + 0.18


rh = [_legend_row(s, r[0], r[1], r[2]) for r in rows]
H = max(10.0, sum(rh) + 0.55)
# barra de título y botón Presentar
s.rect('RoundDark', x0, y0, w0, 0.8, desc='')
s.text(x0 + 0.5, y0, 12.0, 0.8, [{'s': 'SmallDark', 'r': [('MF1443_3 · Taller de Google Slides', None)]}],
       anchor='frMid')
_badge(s, x0 + w0 - 4.25, y0 + 0.09, 5)
s.rect('BtnAmber', x0 + w0 - 3.55, y0 + 0.14, 3.2, 0.55, desc='')
s.text(x0 + w0 - 3.55, y0 + 0.14, 3.2, 0.55, [{'s': 'PillMiniW', 'r': [('► Presentar', None)]}],
       anchor='frMid')
# menú
s.rect('CellBgW', x0, y0 + 0.8, w0, 0.72, desc='')
_badge(s, x0 + 0.22, y0 + 0.85, 1)
s.text(x0 + 0.98, y0 + 0.86, w0 - 1.2, 0.6,
       [{'s': 'MenuG', 'r': [('Archivo    Editar    Ver    Insertar    Formato    Diapositiva    Herramientas', None)]}],
       anchor='frMid')
# barra de herramientas
s.rect('CellBgW', x0, y0 + 1.52, w0, 0.8, desc='')
_badge(s, x0 + 0.22, y0 + 1.61, 2)
pills(s, x0 + 0.98, y0 + 1.61, [('+ Diapositiva', 'Indigo'), ('T  Texto', 'Teal'),
                               ('Imagen', 'Magenta'), ('Forma', 'Amber')])
# panel con miniaturas y lienzo
s.rect('Panel', x0, y0 + 2.4, w0, H - 2.4, desc='')
_badge(s, x0 + 0.25, y0 + 2.58, 3)
for i in range(4):
    ty = y0 + 3.32 + i * 1.66
    if i == 0:
        s.rect('BtnIndigo', x0 + 0.25, ty, 3.35, 1.48, desc='')
        s.text(x0 + 0.25, ty, 3.35, 1.48, [{'s': 'NumMini', 'r': [('1', None)]}], anchor='frMid')
    else:
        s.rect('CellBgW', x0 + 0.25, ty, 3.35, 1.48, desc='')
        s.text(x0 + 0.25, ty, 3.35, 1.48, [{'s': 'NumGrey', 'r': [(str(i + 1), None)]}],
               anchor='frMid')
# lienzo
cx, cy, cw, ch = x0 + 3.95, y0 + 2.58, w0 - 4.5, H - 2.63
s.rect('RoundW', cx, cy, cw, ch, desc='')
_badge(s, cx + 0.25, cy + 0.25, 4)
s.text(cx + 0.95, cy + 0.9, cw - 1.9, 1.2,
       [{'s': 'CardTitleG', 'r': [('Tu título aquí', None)]}])
s.text(cx + 0.95, cy + 2.1, cw - 1.9, 0.75,
       [{'s': 'SmallG', 'r': [('Una idea por diapositiva', None)]}])
iw = (cw - 1.9 - 0.5) / 2
for i, (soft, head_t, sub_t) in enumerate((('CallTeal', 'Idea 1', 'Seis palabras'),
                                           ('CallAmber', 'Idea 2', 'Una imagen'))):
    bx = cx + 0.95 + i * (iw + 0.5)
    s.rect(soft, bx, cy + 2.95, iw, 2.4, desc='')
    s.text(bx + 0.4, cy + 3.25, iw - 0.8, 1.0, [{'s': 'BodySG', 'r': [(head_t, None)]}])
    s.text(bx + 0.4, cy + 4.15, iw - 0.8, 0.8, [{'s': 'SmallG', 'r': [(sub_t, None)]}])
s.text(cx + 0.95, cy + 5.75, cw - 1.9, 0.9,
       [{'s': 'SmallG', 'r': [('Aquí hablas tú: la diapositiva solo acompaña.', None)]}])
# leyenda de las cinco zonas
s.rect('RoundW', lx, y0, lw, H, desc='')
yy = y0 + 0.3
for (num, title, desc), hrow in zip(rows, rh):
    _badge(s, lx + 0.45, yy + 0.08, num)
    s.text(lx + 1.25, yy, lw - 1.5, hrow - 0.1,
           [{'s': 'BodySG', 'r': [(title, 'AccentSpanG'), (' · ' + desc, None)]}])
    yy += hrow
check_space(y0 + H, 'leyenda de la pantalla')
s.footer(PIE, '5')
s.notes('Qué decir: no hay que memorizar menús. Estas son las cinco zonas y cada una tiene una sola función.\n'
        '1 Menú: archivo, insertar, formato. 2 Herramientas: lo de cada minuto, con el botón + para una diapositiva nueva.\n'
        '3 Miniaturas: el orden de la clase, se arrastran. 4 Lienzo: lo que se ve en el proyector. 5 Presentar: arriba a la derecha.\n'
        'Pregunta para el grupo: ¿qué zona tocaríais para cambiar el color de fondo de todas? Respuesta: el menú Diapositiva o el panel de tema.')

# ---------- 7 · EDITAR: CINCO ACCIONES ----------
s = Slide(d, 'Editar')
y = head(s, 'EDITAR', 'Cinco acciones y ya está',
         'Lo que se hace en una clase entera cabe en esta tabla.')
b = s.grid(2.0, y + 0.2, [7.4, 14.4, 8.0], [
    [('Qué quieres', 'CellHeadG'), ('Dónde está', 'CellHeadG'),
     ('Atajo o truco', 'CellHeadG')],
    [('Añadir', 'CellBigG'), ('El botón «+» de las miniaturas', 'CellSmG'),
     ('Ctrl + M', 'CellSmG')],
    [('Escribir', 'CellBigG'), ('Doble clic dentro y escribe', 'CellSmG'),
     ('Esc para salir', 'CellSmG')],
    [('Reordenar', 'CellBigG'), ('Arrastra la miniatura a su sitio', 'CellSmG'),
     ('Clic y arrastrar', 'CellSmG')],
    [('Duplicar', 'CellBigG'), ('Clic derecho sobre la miniatura', 'CellSmG'),
     ('Duplicar diapositiva', 'CellSmG')],
    [('Borrar', 'CellBigG'), ('Selecciona la miniatura y pulsa Supr', 'CellSmG'),
     ('Ctrl + Z lo deshace', 'CellSmG')],
], row_h=1.4, head_h=1.0, name='acciones')
callout(s, b + 0.5, 'info',
        [{'s': 'BodySG', 'r': [('Lo demás (negrita, color, alinear) está en la barra de herramientas ', None),
                               ('y funciona como en un procesador de textos.', 'AccentSpanG')]}])
s.footer(PIE, '6')
s.notes('Qué decir: con estas cinco acciones se monta una presentación entera; el resto es adorno.\n'
        'Se hace en directo: añadir una con Ctrl+M, escribir con doble clic, arrastrar para reordenar, duplicar con clic derecho y borrar con Supr.\n'
        'Truco que se repite mucho: Ctrl+Z deshace; si alguien borra sin querer, se recupera en un segundo.')

# ---------- 8 · FORMATO SIN SER DISEÑADOR ----------
s = Slide(d, 'Formato')
y = head(s, 'FORMATO', 'Dar formato sin ser diseñador',
         'Tres decisiones y el resto lo hace el tema por ti.')
b = cards(s, y, [
    ('El tema lo hace todo',
     [{'s': 'CardBodyG', 'r': [('Menú Diapositiva → Cambiar tema. Un clic y cambian '
                                   'colores, fuentes y fondos de todas a la vez.', None)]}]),
    ('Tres tamaños y basta',
     [{'s': 'CardBodyG', 'r': [('Título grande, texto de 24 a 28 pt y pie pequeño. '
                                   'Un solo tipo de letra en toda la presentación.', None)]}], 'PillTeal'),
    ('Contraste y aire',
     [{'s': 'CardBodyG', 'r': [('Texto oscuro sobre fondo claro. Nada pegado al '
                                   'borde: deja margen y deja respirar.', None)]}], 'PillMagenta'),
])
callout(s, b + 0.5, 'warn',
        [{'s': 'BodySG', 'r': [('Si dudas: ', None),
                               ('una idea por diapositiva y seis líneas como máximo.', 'AccentSpanG')]}])
s.footer(PIE, '7')
s.notes('Qué decir: la tentación es cambiar fuente y color en cada diapositiva; así se estropea una presentación en dos minutos.\n'
        'El tema hace el trabajo: se elige una vez y se aplica a todo. Después solo se decide tamaño y contraste.\n'
        'Prueba de fuego: ponerse de pie y mirar la diapositiva desde el fondo. Si no se lee, se sube el cuerpo o se quita texto.')

# ---------- 9 · LO QUE SE LEE DESDE EL FONDO (GRÁFICA) ----------
s = Slide(d, 'Lectura')
y = head(s, 'MEDIR PARA LEER', 'Lo que se lee desde el fondo',
         'La letra no se elige a ojo: seis líneas es el límite cómodo para leer de pie.')
b = barchart(s, 2.0, y + 0.3, 29.8, 7.8, [
    ('Cómodo', 6, 'Teal'),
    ('Justo', 12, 'Amber'),
    ('No se lee', 20, 'Magenta'),
], vmax=20, fmt='%s líneas')
b = callout(s, b + 0.4, 'ok',
            [{'s': 'BodySG', 'r': [('En este taller: ', None),
                                   ('cinco diapositivas, tres ideas, una gráfica y una pregunta. Lo demás, a las notas.', 'AccentSpanG')]}])
s.footer(PIE, '8')
s.notes('Qué decir: esta gráfica es la regla del taller. Seis líneas se leen de pie, desde el fondo y sin esfuerzo.\n'
        'Doce líneas se leen a medias: el grupo deja de mirar y empieza a leer. Veinte ya no se leen: se copian en el móvil.\n'
        'No es un número mágico: es la diferencia entre acompañar lo que dices y sustituirlo. Si hay veinte líneas, van a las notas del orador.')

# ---------- 10 · INSERTAR ----------
s = Slide(d, 'Insertar')
y = head(s, 'INSERTAR', 'Seis botones, mil recursos',
         'Todo lo que se añade a una diapositiva sale del menú Insertar.')
b = rowcards(s, y, [
    ('■', 'Indigo', 'Imagen', [{'s': 'CardBodyG', 'r': [('Foto o esquema propio.', None)]}]),
    ('▲', 'Teal', 'Forma', [{'s': 'CardBodyG', 'r': [('Flechas, cuadros y marcos.', None)]}]),
    ('↑', 'Magenta', 'Gráfico', [{'s': 'CardBodyG', 'r': [('Tus datos, en barras.', None)]}]),
], w=9.6, gap=0.5)
b = rowcards(s, b + 0.35, [
    ('►', 'Amber', 'Vídeo', [{'s': 'CardBodyG', 'r': [('Enlace de YouTube.', None)]}]),
    ('#', 'Indigo', 'Tabla', [{'s': 'CardBodyG', 'r': [('Dos columnas, tres filas.', None)]}]),
    ('→', 'Teal', 'Diagrama', [{'s': 'CardBodyG', 'r': [('Ideas en cadena.', None)]}]),
], w=9.6, gap=0.5)
b = callout(s, b + 0.45, 'warn',
            [{'s': 'BodySG', 'r': [('Antes de insertar, pregúntate: ', None),
                                   ('¿esto ayuda a entender o solo decora? Si solo decora, fuera.', 'AccentSpanG')]}])
check_space(b, 'cierre de la lámina 9')
s.footer(PIE, '9')
s.notes('Qué decir: no hace falta saber dibujar. Una foto propia, una flecha y un gráfico con datos del grupo dan más vida que veinte efectos.\n'
        'El vídeo se inserta con el enlace de YouTube: no se descarga nada y suena dentro de la diapositiva.\n'
        'Costumbre que ahorra dudas: doble clic para escribir, un clic para seleccionar y Esc para salir del cuadro.\n'
        'Aviso que se repite: cada imagen, forma o vídeo tiene que ganarse el sitio. Si no ayuda a entender, se quita.')

# ---------- 11 · GRÁFICAS CON DATOS (GRÁFICA) ----------
s = Slide(d, 'Graficas')
y = head(s, 'GRÁFICAS', 'Cuando hay datos, una gráfica',
         'Tres preguntas, tres gráficas: comparar, seguir en el tiempo y repartir.')
s.text(2.0, y + 0.05, 17.2, 0.85,
       [{'s': 'ChartTitleG', 'r': [('¿Qué red usas más? · 28 respuestas del taller', None)]}],
       name='titulo-grafica')
cb = barchart(s, 2.0, y + 1.05, 17.2, 7.1, [
    ('WhatsApp', 12, 'Teal'),
    ('Instagram', 8, 'Indigo'),
    ('Correo', 5, 'Amber'),
    ('Ninguna', 3, 'Magenta'),
], vmax=12)
yy = y + 1.05
for txt in ('Barras: comparar cantidades.',
            'Línea: ver cómo cambia en el tiempo.',
            'Tarta: repartir un total en partes.'):
    yy = tile(s, 20.1, yy, 11.7, txt, style='BodySG') + 0.4
t = max(cb, yy - 0.4)
check_space(t, 'cierre de la lámina 10')
b = callout(s, t + 0.45, 'warn',
            [{'s': 'BodySG', 'r': [('Cinco barras como máximo ', None),
                                   ('y un título que diga la conclusión.', 'AccentSpanG')]}])
s.footer(PIE, '10')
s.notes('Qué decir: el gráfico se elige por la pregunta, no por el gusto. Comparar → barras; ver cómo cambia → línea; repartir un total → tarta.\n'
        'El gráfico de barras se hace en Insertar → Gráfico y se rellena como una hoja de cálculo; el resultado se ve en la diapositiva.\n'
        'Lo que casi nadie hace y cambia todo: el título de la gráfica es la conclusión (“gana el móvil”), no una etiqueta aburrida.')

# ---------- 12 · TRANSICIONES Y ANIMACIONES ----------
s = Slide(d, 'Transiciones')
y = head(s, 'MOVIMIENTO', 'Transiciones y animaciones, con criterio',
         'Dos cosas distintas que se confunden todo el tiempo.')
b = cards(s, y, [
    ('Transición',
     [{'s': 'CardBodyG', 'r': [('El efecto al pasar de una diapositiva a otra. '
                                   'Elige uno sobrio, como Fundido, y el mismo en todas.', None)]}]),
    ('Animación',
     [{'s': 'CardBodyG', 'r': [('Cómo aparece lo que hay dentro. Un objeto cada vez '
                                   'y con un clic, al ritmo de lo que dices.', None)]}], 'PillTeal'),
], w=14.65, gap=0.5)
b = callout(s, b + 0.5, 'warn',
            [{'s': 'BodySG', 'r': [('Si el efecto se nota, distrae: ', None),
                                   ('una animación por diapositiva y solo si ayuda a entender.', 'AccentSpanG')]}])
b = tile(s, 2.0, b + 0.4, 29.8,
         'Están en el menú Diapositiva: Transición y Animación. Se aplican a la diapositiva seleccionada.',
         style='BodySG')
check_space(b, 'cierre de la lámina 11')
s.footer(PIE, '11')
s.notes('Qué decir: transición es entre diapositivas; animación es dentro de la diapositiva. Con eso ya no se confunden.\n'
        'El fundido no cansa a la décima diapositiva; la cortinilla y el rebote sí.\n'
        'La animación útil es la que ordena: aparece primero el problema y después la solución, cuando lo dices.')

# ---------- 13 · OPCIONES QUE CASI NADIE TOCA ----------
s = Slide(d, 'Opciones')
y = head(s, 'OPCIONES', 'Cuatro ajustes que salvan el día',
         'No están en la barra de herramientas y se usan más de lo que parece.')
b = cards(s, y, [
    ('Historial de versiones',
     [{'s': 'CardBodyG', 'r': [('Archivo → Historial de versiones: vuelves a la de ayer '
                                   'sin perder la de hoy.', None)]}]),
    ('Descargar',
     [{'s': 'CardBodyG', 'r': [('Archivo → Descargar: .pptx para PowerPoint y .pdf para '
                                   'proyectar sin red.', None)]}], 'PillTeal'),
    ('Imprimir con notas',
     [{'s': 'CardBodyG', 'r': [('Archivo → Imprimir → Notas del orador: tu guion cabe '
                                   'en una mano.', None)]}], 'PillMagenta'),
    ('Cambiar el fondo',
     [{'s': 'CardBodyG', 'r': [('Diapositiva → Cambiar fondo: color liso y contraste alto '
                                   'en cualquier proyector.', None)]}], 'PillAmber'),
], w=7.15, gap=0.4)
b = callout(s, b + 0.4, 'info',
            [{'s': 'BodySG', 'r': [('El historial guarda cada cambio: ', None),
                                   ('se recupera sin copias de seguridad.', 'AccentSpanG')]}])
s.footer(PIE, '12')
s.notes('Qué decir: estas cuatro opciones son las que se usan cuando algo falla o cuando no hay red en el aula.\n'
        'El historial de versiones es el seguro: se abre en Archivo y se vuelve a una versión anterior sin perder el trabajo posterior.\n'
        'Imprimir con notas del orador da un guion de papel: sirve para ensayar sin pantalla y para sustituir al formador.')

# ---------- 14 · COMPARTIR ----------
s = Slide(d, 'Compartir')
y = head(s, 'COMPARTIR', 'Tres permisos y un botón',
         'El botón Compartir está arriba a la derecha: lo que decide es el permiso.')
b = cards(s, y, [
    ('Ver',
     [{'s': 'CardBodyG', 'r': [('Solo mira: lee, pasa diapositivas y nada más. '
                                   'Para apuntes o repaso.', None)]}]),
    ('Comentar',
     [{'s': 'CardBodyG', 'r': [('Propone cambios sin tocar el texto: notas al margen '
                                   'y respuestas.', None)]}], 'PillTeal'),
    ('Editar',
     [{'s': 'CardBodyG', 'r': [('Cambia el archivo. Es el permiso de tu compañero '
                                   'o de quien monta la unidad contigo.', None)]}], 'PillMagenta'),
])
callout(s, b + 0.5, 'warn',
        [{'s': 'BodySG', 'r': [('Cualquiera con el enlace ve lo que compartes: ', None),
                               ('si no es para todo el grupo, no lo compartas.', 'AccentSpanG')]}])
s.footer(PIE, '13')
s.notes('Qué decir: el permiso se elige en el desplegable del botón Compartir, y se puede cambiar cuando quieras.\n'
        'Ver y Comentar son seguros para el alumnado; Editar se deja para quien construye el material contigo.\n'
        'Ojo con el enlace: con el permiso “cualquiera con el enlace” el archivo puede salir del aula. Si es material de clase, se comparte con el grupo y nada más.')

# ---------- 15 · CLASSROOM ----------
s = Slide(d, 'Classroom')
y = head(s, 'CLASSROOM', 'De la tarea a la copia de cada alumno',
         'Tres clics y cada estudiante tiene su propia presentación para escribir encima.')
b = numcards(s, y, [
    ('1', 'Crear la tarea',
     [{'s': 'CardBodyG', 'r': [('Classroom → Trabajo en clase → Tarea. Título, fecha '
                                   'y instrucciones.', None)]}]),
    ('2', 'Adjuntar',
     [{'s': 'CardBodyG', 'r': [('Botón de Drive: eliges la presentación de tu unidad.', None)]}],
     'BtnTeal'),
    ('3', 'Copiar para cada alumno',
     [{'s': 'CardBodyG', 'r': [('Cada estudiante recibe su copia; tú ves todas las '
                                   'entregas en tu panel.', None)]}], 'BtnMagenta'),
], 9.6, 0.5)
callout(s, b + 0.5, 'info',
        [{'s': 'BodySG', 'r': [('Si solo tienen que verlo, se adjunta el enlace o el PDF; ', None),
                               ('la copia es para escribir encima.', 'AccentSpanG')]}])
s.footer(PIE, '14')
s.notes('Qué decir: Classroom pregunta al adjuntar si los alumnos solo ven el archivo, lo comentan o reciben una copia.\n'
        'La opción “Hacer una copia para cada alumno” es la que se usa cuando el ejercicio es rellenar la presentación.\n'
        'Cada copia queda en el Drive del estudiante y la entrega vuelve a tu panel de Classroom con su nombre.')

# ---------- 16 · VENTAJAS E INCONVENIENTES ----------
s = Slide(d, 'VentajasInconv')
y = head(s, 'VENTAJAS E INCONVENIENTES', 'Lo bueno y lo no tan bueno',
         'En verde, lo que ganas; en rosa, lo que conviene prever.')
y = color_key(s, y, [('✓', 'Teal', 'verde = ventaja'),
                     ('×', 'Magenta', 'rosa = inconveniente'),
                     ('→', 'Indigo', 'azul = arreglo')]) + 0.35
b = cards(s, y, [
    ('✓ Ventajas',
     [pro_item('Gratis: ', 'solo el navegador.'),
      pro_item('Se guarda solo: ', 'sin pulsar nada.'),
      pro_item('Se comparte: ', 'enlace o Classroom.'),
      pro_item('En equipo: ', 'varios escriben a la vez.'),
      pro_item('Historial: ', 'vuelves a la de ayer.'),
      pro_item('Se descarga: ', 'en .pptx o .pdf.')],
     'PillTeal'),
    ('× Inconvenientes',
     [con_item('Sin internet.', 'descarga el .pptx.'),
      con_item('Tu cuenta.', 'apunta la clave.'),
      con_item('Menos temas.', 'usa un solo tema.'),
      con_item('Enlace público.', 'solo con el grupo.'),
      con_item('Borrado ajeno.', 'Ctrl + Z o Historial.')],
     'PillMagenta'),
], w=14.65, gap=0.5)
b = callout(s, b + 0.45, 'info',
            [{'s': 'BodySG', 'r': [('Regla fácil: ', None),
                                   ('Google Slides para el aula; si no hay internet, descarga el .pptx.', 'AccentSpanG')]}])
check_space(b, 'cierre de la lámina de ventajas')
s.footer(PIE, '16')
s.notes('Qué decir: en verde, las ventajas que más se notan en clase: es gratis, se guarda solo y se comparte con un enlace.\n'
        'En rosa, los límites que conviene tener previstos, y al lado de cada uno su arreglo en azul.\n'
        'El más importante: sin internet no se edita; se descarga el .pptx o el .pdf y se lleva en un pendrive.\n'
        'Se pregunta al grupo: ¿qué ventaja os importa más? ¿y qué haríais si un día no hay internet en el aula?')

# ---------- 17 · EJERCICIO A: LA CLASE EN CINCO DIAPOSITIVAS ----------
s = Slide(d, 'EjercicioA')
y = head(s, 'EJERCICIO · PASO 1', 'Tu clase en cinco diapositivas',
         'Quince minutos. Una idea por diapositiva, seis palabras por idea.')
b = s.grid(2.0, y + 0.2, [6.2, 18.8, 4.8], [
    [('Diapositiva', 'CellHeadG'), ('Qué poner', 'CellHeadG'), ('Tiempo', 'CellHeadG')],
    [('1 · Portada', 'CellBigG'), ('El título de tu clase y una imagen que lo resuma.', 'CellSmG'),
     ('3 min', 'CellSmG')],
    [('2 · Por qué', 'CellBigG'), ('La pregunta que abre la clase, en una frase.', 'CellSmG'),
     ('3 min', 'CellSmG')],
    [('3 · Cómo', 'CellBigG'), ('Tres pasos numerados, seis palabras cada uno.', 'CellSmG'),
     ('3 min', 'CellSmG')],
    [('4 · Datos', 'CellBigG'), ('Un gráfico con tus números y su conclusión.', 'CellSmG'),
     ('3 min', 'CellSmG')],
    [('5 · Cierre', 'CellBigG'), ('La idea que se llevan y una pregunta para el grupo.', 'CellSmG'),
     ('3 min', 'CellSmG')],
], row_h=1.4, head_h=1.0, name='ejercicio')
callout(s, b + 0.5, 'ok',
        [{'s': 'BodySG', 'r': [('Total: quince minutos para construirla ', None),
                               ('y uno para presentarla al grupo.', 'AccentSpanG')]}])
s.footer(PIE, '15')
s.notes('Qué decir: este es el ejercicio. Se elige un tema del módulo (por ejemplo, “el párrafo”, “la convocatoria”, “el correo formal”) y se monta en cinco diapositivas.\n'
        'La portada lleva imagen; la de datos, un gráfico con números reales o inventados del grupo.\n'
        'Se avisa del tiempo en voz alta: tres minutos por diapositiva y se para a los quince. Quien no acabe, termina en casa.')

# ---------- 18 · EJERCICIO B: LISTA DE COMPROBACIÓN ----------
s = Slide(d, 'EjercicioB')
y = head(s, 'EJERCICIO · PASO 2', 'La lista de comprobación',
         'Antes de levantar la mano: cinco vistos buenos. Si falla uno, se arregla.')
left = [{'s': 'CardTitleG', 'r': [('Mientras la construyes', None)]},
        ok_item('Se lee de pie', ' y tiene una idea por lámina.'),
        ok_item('Seis líneas', ' como máximo y nada en los bordes.'),
        ok_item('La gráfica', ' tiene tus datos y un título claro.'),
        ok_item('Mismo tema', ' en las cinco diapositivas.')]
right = [{'s': 'CardTitleG', 'r': [('Antes de presentar', None)]},
         ok_item('Notas escritas', ' en las cinco diapositivas.'),
         ok_item('Cronómetro', ' probado: un minuto justo.'),
         ok_item('Teclas probadas', ': →, B y S.'),
         ok_item('Otra mirada', ': alguien del grupo la ha visto.')]
lw = 14.65
hmax = max(check_need(s, lw, left), check_need(s, lw, right))
checkcard(s, 2.0, y, lw, left, h=hmax)
b = checkcard(s, 17.15, y, lw, right, h=hmax)
b = callout(s, b + 0.45, 'info',
            [{'s': 'BodySG', 'r': [('Si algo falla, no es culpa de Slides: ', None),
                                   ('es que la clase aún tiene demasiado texto.', 'AccentSpanG')]}])
check_space(b, 'cierre de la lámina 16')
s.footer(PIE, '16')
s.notes('Qué decir: la lista se repasa en voz alta, punto por punto, con la presentación abierta.\n'
        'El fallo más frecuente es el tercero y el octavo: texto en los bordes y presentar sin cronómetro.\n'
        'Quien tenga los ocho vistos buenos ya puede presentar; quien no, corrige primero y presenta después.')

# ---------- 19 · CAZA DE ERRORES ----------
s = Slide(d, 'Errores')
y = head(s, 'CAZA DE ERRORES', 'Seis errores y sus seis arreglos',
         'Cada error cuesta un minuto de arreglo. Ninguno necesita saber diseño.')
y = color_key(s, y, [('×', 'Magenta', 'rosa = error'),
                     ('→', 'Indigo', 'azul = arreglo')]) + 0.3
b = cards(s, y, [
    ('Muro de texto', bad_item('Doce líneas.', '→ Una idea y seis líneas.')),
    ('Sin jerarquía', bad_item('Todo igual.', '→ Título grande, texto menor.')),
    ('Cien colores', bad_item('Cinco colores.', '→ Un tema y dos colores.')),
], w=9.6, gap=0.5)
b = cards(s, b + 0.4, [
    ('Gráfica muda', bad_item('Sin título.', '→ Un título que concluya.')),
    ('Animación de feria', bad_item('Todo entra volando.', '→ Un fundido, o nada.')),
    ('Sin ensayo', bad_item('Leer la pantalla.', '→ Notas propias y cronómetro.')),
], w=9.6, gap=0.5)
check_space(b, 'cierre de la lámina 17')
s.footer(PIE, '17')
s.notes('Qué decir: esta lámina resume los seis tropiezos más habituales, y cada uno lleva su arreglo al lado.\n'
        'Se puede jugar: se enseña una diapositiva con el error y el grupo dice cuál de los seis es y cómo se arregla.\n'
        'La buena noticia es que ninguno de los seis arreglos hace falta saber diseño: se recorta texto, se elige un tema y se escribe un título.')

# ---------- 20 · PRESENTAR: TECLAS ----------
s = Slide(d, 'Presentar')
y = head(s, 'PRESENTAR', 'Tres formas y cinco teclas',
         'Lo que se pulsa delante del grupo: se aprende en un minuto y se olvida nunca.')
b = cards(s, y, [
    ('Presentación',
     [{'s': 'CardBodyG', 'r': [('Pantalla completa para el grupo, desde el botón Presentar.', None)]}]),
    ('Vista de presentador',
     [{'s': 'CardBodyG', 'r': [('Tu pantalla muestra notas y cronómetro; el proyector, '
                                   'solo la diapositiva.', None)]}], 'PillTeal'),
    ('Ventana',
     [{'s': 'CardBodyG', 'r': [('Se ve dentro del navegador: útil para grabar o compartir pantalla.', None)]}],
     'PillMagenta'),
])
b = keycaps(s, b + 0.5, [
    ('→', 'Avanzar'), ('←', 'Volver'), ('B', 'Pantalla en negro'),
    ('S', 'Notas del orador'), ('Esc', 'Salir'),
])
b = callout(s, b + 0.45, 'info',
            [{'s': 'BodySG', 'r': [('El cronómetro solo lo ves tú: ', None),
                                   ('el proyector no lo muestra.', 'AccentSpanG')]}])
check_space(b, 'cierre de la lámina 18')
s.footer(PIE, '18')
s.notes('Qué decir: la vista de presentador es la que se usa en el aula: el grupo ve la diapositiva y tú ves notas, cronómetro y siguiente diapositiva.\n'
        'Se abre con el botón Presentar, arriba a la derecha, eligiendo “Vista de presentador”.\n'
        'Las tres teclas que salvan: → para avanzar, B para tapar la pantalla mientras hablas y S para abrir tus notas. Esc sale.')

# ---------- 21 · RÚBRICA ----------
s = Slide(d, 'Rubrica')
y = head(s, 'RÚBRICA', 'Cómo se reparte la nota',
         'Cien puntos: la mitad, el contenido; la otra mitad, que se vea y se entienda.')
b = stackbar(s, 2.0, y, 29.8, [
    ('Contenido: una idea por lámina', 40, 'Indigo'),
    ('Diseño: se lee de pie', 25, 'Teal'),
    ('Gráfica con datos', 20, 'Magenta'),
    ('Oral', 15, 'Amber'),
])
b = cards(s, b + 0.45, [
    ('Contenido',
     [{'s': 'CardBodyG', 'r': [('40 %. Una idea por diapositiva, en el orden pedido.', None)]}]),
    ('Diseño',
     [{'s': 'CardBodyG', 'r': [('25 %. Se lee de pie: contraste y margen.', None)]}], 'PillTeal'),
    ('Gráfica',
     [{'s': 'CardBodyG', 'r': [('20 %. Datos propios y título con conclusión.', None)]}],
     'PillMagenta'),
    ('Oral',
     [{'s': 'CardBodyG', 'r': [('15 %. Un minuto, sin leer y con tus notas.', None)]}],
     'PillAmber'),
], w=7.15, gap=0.4)
b = callout(s, b + 0.4, 'info',
            [{'s': 'BodySG', 'r': [('Se corrige con la rúbrica delante: ', None),
                                   ('primero aciertos y después mejoras.', 'AccentSpanG')]}])
check_space(b, 'cierre de la lámina 19')
s.footer(PIE, '19')
s.notes('Qué decir: la rúbrica se reparte antes del ejercicio, no después: así se sabe qué se espera.\n'
        'El 40 % de contenido pesa más que todo lo demás: una presentación bonita sin idea no aprueba.\n'
        'La corrección se hace en común: se dice primero lo que funciona y después las dos mejoras concretas.')

# ---------- 22 · AUTOCOMPROBACIÓN ----------
s = Slide(d, 'Autocomprobacion')
y = head(s, 'AUTOCOMPROBACIÓN', 'Seis preguntas para salir seguros',
         'Se contestan en voz alta y en común: las respuestas están en las notas.')
b = cards(s, y, [
    ('1 · Líneas', [{'s': 'CardBodyG', 'r': [('¿Cuántas líneas se leen de pie sin perderse?', None)]}]),
    ('2 · Teclas', [{'s': 'CardBodyG', 'r': [('¿Qué tecla deja la pantalla en negro?', None)]}], 'PillTeal'),
    ('3 · Permisos', [{'s': 'CardBodyG', 'r': [('¿Qué permiso deja escribir a un alumno?', None)]}], 'PillMagenta'),
], w=9.6, gap=0.5)
b = cards(s, b + 0.35, [
    ('4 · Classroom', [{'s': 'CardBodyG', 'r': [('¿Qué opción da una copia a cada alumno?', None)]}]),
    ('5 · Versiones', [{'s': 'CardBodyG', 'r': [('¿Dónde se recupera la versión de ayer?', None)]}], 'PillTeal'),
    ('6 · Animación', [{'s': 'CardBodyG', 'r': [('¿Cuántas animaciones lleva una diapositiva?', None)]}], 'PillMagenta'),
], w=9.6, gap=0.5)
b = callout(s, b + 0.4, 'ok',
            [{'s': 'BodySG', 'r': [('Respuestas en las notas del orador: ', None),
                                   ('se corrigen en voz alta y en común.', 'AccentSpanG')]}])
check_space(b, 'cierre de la lámina 20')
s.footer(PIE, '20')
s.notes('Respuestas: 1) Seis líneas. 2) La B. 3) Editar. 4) «Hacer una copia para cada alumno», al adjuntar desde Drive. 5) Archivo → Historial de versiones. 6) Una como máximo, y solo si ayuda.\n'
        'Se pregunta una a una y se deja responder al grupo antes de dar la respuesta.\n'
        'Cada fallo se vuelve a explicar en su lámina: líneas, 9; teclas, 20; permisos, 14; Classroom, 15; versiones, 13; animación, 12.')

# ---------- 23 · CIERRE ----------
s = Slide(d, 'Cierre')
dark_bg(s)
chip(s, 2.3, 2.6, 'TALLER · GOOGLE SLIDES', 'BtnTeal')
s.text(2.3, 4.05, 28.6, 4.9,
       [{'s': 'TitleD', 'r': [('Seis paradas, una clase', None)]}], name='titulo')
s.text(2.3, 9.3, 26.6, 2.6,
       [{'s': 'SubLD', 'r': [('Ya sabes montar, compartir y presentar una sesión '
                             'sin instalar nada.', None)]}], name='subtitulo')
chips(s, 2.3, 12.3, [('5 DIAPOSITIVAS', 'BtnTeal'), ('1 MINUTO PARA PRESENTAR', 'BtnMagenta'),
                     ('0 PROGRAMAS', 'BtnAmber')])
s.text(2.3, 14.2, 29.2, 1.7,
       [{'s': 'BodySLight', 'r': [('Guía del formador · ', None), (GUIA_TXT, 'LinkDarkG', GUIA)]}],
       name='enlace-guia')
footer_dark(s, 'SSCE0110 · Aj Fonts · CEFI Formación (Almonte) · revisado el 16/12/2026',
            '%d / %d' % (s.n, TOTAL))
s.notes('Cierre: cada uno se lleva su clase de cinco diapositivas y la lista de comprobación.\n'
        'La herramienta es lo de menos: lo que se lleva el grupo es la idea, y que se lea desde el fondo.\n'
        'Si hay que repetir el taller, basta el enlace de la guía y esta misma presentación.')

d.save(SRC + '.fodp')
d.save_alt(SRC + '.alt.json')
if Slide.n != TOTAL:
    raise SystemExit('El pie anuncia %d láminas y se han generado %d'
                     % (TOTAL, Slide.n))
print('Generado %s.fodp (%d láminas) y %s.alt.json' % (SRC, Slide.n, SRC))
