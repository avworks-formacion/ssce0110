#!/usr/bin/env python3
"""Genera la sesión formativa de Google Slides (9 láminas).

Deck breve (20–30 minutos) para un nivel básico de ofimática: qué es Google
Slides, cómo se crea una presentación, cómo se insertan imágenes y texto, los
cuatro menús que se usan, cómo se guarda y se comparte, ventajas e
inconvenientes, una práctica guiada y el cierre.

Incluye dos elementos no estáticos: un GIF animado en la portada y un vídeo de
práctica (34 s) incrustado en la diapositiva 2 —el postproceso mete el mp4 en
el .pptx, sobre la imagen del póster, y lo deja en reproducción automática—;
además de una transición nativa de «cortinilla» (`wipe` desde la izquierda,
0,8 s) en las nueve láminas, que se añade en el postproceso porque Impress no
la exporta.

Uso:
    python3 generar_presentacion_sesion_google_slides.py
    soffice --headless --convert-to pptx --outdir .. presentacion_MF1443_3_sesion_google_slides.fodp
    soffice --headless --convert-to pdf  --outdir .. presentacion_MF1443_3_sesion_google_slides.fodp
    python3 postprocess_pptx.py ../presentacion_MF1443_3_sesion_google_slides.pptx \\
            --alt presentacion_MF1443_3_sesion_google_slides.alt.json \\
            --transition 1-9=wipe:l:800 \\
            --video 2:poster-video=presentacion_MF1443_3_sesion_google_slides/video_sesion_google_slides.mp4
    python3 check_deck.py ../presentacion_MF1443_3_sesion_google_slides.pptx --strict
    python3 generar_guia_chuleta_sesion_google_slides.py

Las notas del orador no se escriben aquí: las pone `guion.notas('clave')` a partir
de guion_sesion_google_slides.py, que es la fuente única de los relojes y de la
guía-chuleta, y que valida con `guion.check()` (antes de generar nada) que cada
guion cabe en su tramo y que los totales suman 30:00 y 20:00.
"""
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

from deck import Slide as _Slide  # noqa: E402
from theme_aula import check_space  # noqa: E402
from theme_ejercicio import (  # noqa: E402
    build, _badge, pro_item, con_item,
)
from theme_canva import (  # noqa: E402
    head, cards, numcards, callout, chip, chips, pastel_bg, PASTEL_BLOBS_CIERRE,
    block_h, card, tile,
)
import guion_sesion_google_slides as guion  # noqa: E402

SRC = os.path.join(BASE, 'presentacion_MF1443_3_sesion_google_slides')
ASSETS = SRC  # las imágenes y el vídeo viven en esta carpeta
AUTOR = 'Amelia, Antonio Jesús, Jacob y María Gallego'
AUTOR_FULL = AUTOR + ' · CEFI Formación (Almonte)'
PIE = 'MF1443_3 · Sesión formativa · Google Slides'
TOTAL = 9


class Slide(_Slide):
    """Lámina de la sesión: el pie lleva el folio «n / 9»."""

    def footer(self, left, right):
        return super().footer(left, '%d / %d' % (self.n, TOTAL))


d = build()
guion.check()  # los relojes y los guiones cuadran, o no se genera nada
d.meta(
    title='Presentación multimedia – Google Slides · sesión formativa · MF1443_3',
    author=AUTOR_FULL,
    subject='SSCE0110 · MF1443_3 · sesión formativa de Google Slides',
    description=('Nueve láminas para una sesión formativa de 20–30 minutos sobre '
                 'Google Slides a nivel básico: qué es, cómo se crea, cómo se '
                 'insertan imágenes y texto, los menús, cómo se guarda y se '
                 'comparte, ventajas e inconvenientes y una práctica guiada. '
                 'Incluye un GIF animado en la portada y un vídeo de práctica '
                 'incrustado en la segunda lámina.'),
    keywords=('SSCE0110, MF1443_3, Google Slides, presentación multimedia, '
              'sesión formativa, ofimática básica, imágenes, vídeo'),
)

# ---------- 1 · PORTADA ----------
s = Slide(d, 'Portada')
pastel_bg(s)
chip(s, 2.3, 2.35, 'SESIÓN FORMATIVA · NIVEL BÁSICO', 'ChipLTeal', 'ChipTextD')
ty = 3.3
tw = 19.0
titulo = 'Presentación multimedia – Google Slides'
th = block_h(s, [{'s': 'TitleP', 'r': [(titulo, None)]}], tw)
s.text(2.3, ty, tw, th + 0.35,
       [{'s': 'TitleP', 'r': [(titulo, None)]}], name='titulo')
sy = ty + th + 0.35
subtitulo = ('Aprende a crear, editar y presentar una presentación sencilla '
             'con texto, imágenes y algún elemento multimedia.')
sh = block_h(s, [{'s': 'SubG', 'r': [(subtitulo, None)]}], 18.8)
s.text(2.3, sy, 18.8, sh + 0.3,
       [{'s': 'SubG', 'r': [(subtitulo, None)]}], name='subtitulo')
cy = sy + sh + 0.45
chips(s, 2.3, cy, [('20–30 MIN', 'ChipLMagenta'),
                   ('PRÁCTICA GUIADA', 'ChipLAmber'),
                   ('0 INSTALACIONES', 'ChipLTeal')], style='ChipTextD')
s.text(2.3, cy + 1.2, 18.8, 0.9,
       [{'s': 'BodySG', 'r': [('Imparten: ', None), (AUTOR, 'AccentSpanG')]}],
       name='autoria')
s.image(os.path.join(ASSETS, 'portada_animada.gif'), 23.1, 3.1, 8.4, 12.775,
        name='gif-portada',
        desc=('Animación en bucle de tres diapositivas de ejemplo: portada, '
              'una idea con imagen y una gráfica sencilla.'))
s.footer('SSCE0110 · ' + AUTOR_FULL + ' · 16/12/2026', None)
s.notes(guion.notas('portada'))


# ---------- 2 · QUÉ ES Y VÍDEO ----------
s = Slide(d, 'QueEs')
y = head(s, '1 · QUÉ ES', '¿Qué es Google Slides?',
         'Gratis, en el navegador y sin instalar nada.')
b = card(s, 2.0, y + 0.15, 13.4, None, 'En tres ideas', [
    {'s': 'BodySG', 'r': [('Es el editor de presentaciones de Google. ', 'AccentSpanG'),
                           ('Se usa en el navegador.', None)]},
    {'s': 'BodySG', 'r': [('Lo que escribes ', None),
                           ('se guarda solo en Google Drive', 'AccentSpanG'),
                           (': no hay que pulsar Guardar.', None)]},
    {'s': 'BodySG', 'r': [('Para entrar, abre ', None),
                           ('drive.google.com', 'AccentSpanG'),
                           (' con tu cuenta de Google.', None)]},
])
px, py, pw = 16.8, y + 0.15, 15.0
ph = pw / (1400 / 688.0)
s.image(os.path.join(ASSETS, 'video_poster.jpg'), px, py, pw, ph,
        name='poster-video',
        desc=('Vista de la página de inicio de Google Slides con un botón de '
              'reproducción: abre el vídeo de práctica de 34 segundos.'))
cap = 'Vídeo de práctica: abrir Drive y crear una presentación (34 s).'
capy = py + ph + 0.18
caph = block_h(s, [{'s': 'SmallG', 'r': [(cap, None)]}], pw)
s.text(px, capy, pw, caph + 0.2,
       [{'s': 'SmallG', 'r': [(cap, None)]}], name='pie-video')
b = max(b, capy + caph)
b = callout(s, b + 0.3, 'info',
            [{'s': 'BodySG', 'r': [('Si es tu primera vez, mira el vídeo y repite los mismos clics.', None)]}])
check_space(b, 'cierre de la lámina 2')
s.footer(PIE, '2')
s.notes(guion.notas('que_es'))

# ---------- 3 · EN BLANCO O PLANTILLA ----------
s = Slide(d, 'Crear')
y = head(s, '2 · CREAR', 'En blanco o con plantilla',
         'Dos formas de empezar: hoja vacía o diseño ya hecho.')
cy = y + 0.2
img_w = 12.4
img_h = img_w / (513 / 184.0)
body_left = [
    {'s': 'CardBodyG', 'r': [('Empiezas con una hoja vacía; también puedes partir de una plantilla.', None)]},
]
body_right = [
    {'s': 'CardBodyG', 'r': [('Eliges un diseño de la galería y cambias solo el texto.', None)]},
]
text_y = cy + 1.32 + img_h + 0.22
body_h = max(block_h(s, body_left, img_w),
             block_h(s, body_right, img_w))
card_h = (text_y - cy) + body_h + 0.35
for x, img, title, body, alt, nm in (
    (2.0, 'captura_en_blanco.png', 'En blanco',
     body_left,
     ('Captura de la ventana Crear una presentación con las opciones '
      'Presentación en blanco y Planificación lectiva.'), 'cap-en-blanco'),
    (17.4, 'captura_plantillas.png', 'Con plantilla',
     body_right,
     ('Captura de la Galería de plantillas con varios diseños listos '
      'para usar.'), 'cap-plantillas'),
):
    s.rect('RoundW', x, cy, 14.4, card_h, desc='')
    s.text(x + 0.55, cy + 0.26, 13.2, 1.0,
           [{'s': 'CardTitleG', 'r': [(title, None)]}])
    s.image(os.path.join(ASSETS, img), x + 1.0, cy + 1.32,
            img_w, img_h, name=nm, desc=alt)
    s.text(x + 0.55, text_y, img_w, body_h + 0.2, body)
b = callout(s, cy + card_h + 0.2, 'ok',
            [{'s': 'BodySG', 'r': [('Regla sencilla: ', None),
                                   ('si vas justo de tiempo, plantilla; si tienes claro el contenido, en blanco.',
                                    'AccentSpanG')]}])
check_space(b, 'cierre de la lámina 3')
s.footer(PIE, '3')
s.notes(guion.notas('crear'))

# ---------- 4 · IMAGEN Y TEXTO ----------
s = Slide(d, 'ImagenTexto')
y = head(s, '3 · IMAGEN Y TEXTO', 'Insertar una imagen y escribir texto',
         'Las tres zonas que se tocan en este paso, marcadas en la captura.')
iy = y + 0.15
# La tarjeta de los tres pasos es más ancha que antes (11,4 cm en vez de 10,5):
# con 10,5 el texto de la fila 1 medía 9,18 cm en una caja de 8,55 y se partía en
# dos líneas, de modo que la fila 3 quedaba pegada al borde inferior.
lx, lw = 20.40, 11.4
iw = lx - 2.0 - 0.5
ih = iw / (1721 / 853.0)
s.image(os.path.join(ASSETS, 'captura_editor.png'), 2.0, iy, iw, ih,
        name='cap-editor',
        desc=('Captura del editor de Google Slides con tres marcas numeradas: '
              'el menú Insertar, la herramienta Texto y el lienzo de la diapositiva.'))
s.rect('RoundW', lx, iy, lw, ih, desc='')
s.text(lx + 0.55, iy + 0.3, lw - 1.1, 1.0,
       [{'s': 'CardTitleG', 'r': [('Los tres clics', None)]}])
rows = [
    ('1', 'Menú Insertar', 'Imagen, texto, forma o vídeo.'),
    ('2', 'Herramienta Texto', 'Crea un cuadro de texto.'),
    ('3', 'Lienzo', 'Arrastra y mueve la caja.'),
]
filas = [[{'s': 'BodySG', 'r': [(titulo, 'AccentSpanG')]},
          {'s': 'CardBodyG', 'r': [(texto, None)]}] for _, titulo, texto in rows]
hrow = [block_h(s, f, lw - 2.0) for f in filas]
# El aire entre filas se reparte por el alto de la tarjeta: así no queda un
# hueco al final cuando el texto ocupa menos que la captura.
rgap = max(0.28, min(0.72, (ih - 1.28 - sum(hrow) - 0.35) / (len(rows) - 1)))
yy = iy + 1.28
for (num, _, _), items, hf in zip(rows, filas, hrow):
    _badge(s, lx + 0.55, yy + 0.05, num, size=0.68)
    s.text(lx + 1.5, yy, lw - 1.95, hf + 0.2, items)
    yy += hf + rgap
b = callout(s, iy + ih + 0.3, 'ok',
            [{'s': 'BodySG', 'r': [('Prueba: inserta una imagen y escribe un título de seis palabras.', None)]}])
check_space(b, 'cierre de la lámina 4')
s.footer(PIE, '4')
s.notes(guion.notas('imagen_texto'))

# ---------- 5 · LOS CUATRO MENÚS ----------
s = Slide(d, 'Menus')
y = head(s, '4 · LOS MENÚS', 'Los cuatro menús que se usan',
         'Archivo, Editar, Ver e Insertar: con estos cuatro basta.')
b = cards(s, y + 0.15, [
    ('Archivo', [
        {'s': 'CardBodyG', 'r': [('Renombrar y descargar.', None)]},
        {'s': 'CardBodyG', 'r': [('Recuperar versiones anteriores.', None)]},
    ], 'PillIndigo'),
    ('Editar', [
        {'s': 'CardBodyG', 'r': [('Deshacer, cortar y pegar.', None)]},
        {'s': 'CardBodyG', 'r': [('Ctrl + Z deshace.', None)]},
    ], 'PillTeal'),
], w=14.45, gap=0.9)
b = cards(s, b + 0.35, [
    ('Ver', [
        {'s': 'CardBodyG', 'r': [('Zoom y pantalla completa.', None)]},
        {'s': 'CardBodyG', 'r': [('Notas del orador.', None)]},
    ], 'PillMagenta'),
    ('Insertar', [
        {'s': 'CardBodyG', 'r': [('Imagen, texto, forma y vídeo.', None)]},
        {'s': 'CardBodyG', 'r': [('El menú de lo multimedia.', None)]},
    ], 'PillAmber'),
], w=14.45, gap=0.9)
b = callout(s, b + 0.4, 'info',
            [{'s': 'BodySG', 'r': [('Truco: ', None),
                                   ('si no recuerdas dónde está algo, búscalo en Insertar o en Formato.',
                                    'AccentSpanG')]}])
check_space(b, 'cierre de la lámina 5')
s.footer(PIE, '5')
s.notes(guion.notas('menus'))

# ---------- 6 · GUARDAR Y COMPARTIR ----------
s = Slide(d, 'Guardar')
y = head(s, '5 · GUARDAR Y COMPARTIR', 'Se guarda solo y se comparte con un clic',
         'No hay botón de guardar: Google Slides guarda cada cambio.')
b = cards(s, y + 0.15, [
    ('Se guarda solo',
     [{'s': 'CardBodyG', 'r': [('Cada cambio queda en Drive.', None)]}],
     'PillIndigo'),
    ('Renombrar',
     [{'s': 'CardBodyG', 'r': [('Clic en el título para renombrar.', None)]}],
     'PillTeal'),
    ('Compartir',
     [{'s': 'CardBodyG', 'r': [('Botón azul: elige el permiso.', None)]}],
     'PillMagenta'),
    ('Descargar',
     [{'s': 'CardBodyG', 'r': [('Archivo → Descargar → PDF.', None)]}],
     'PillAmber'),
], w=7.15, gap=0.4)
b = cards(s, b + 0.4, [
    ('Lector', [{'s': 'CardBodyG', 'r': [('Solo mira; no cambia nada.', None)]}], 'PillTeal'),
    ('Comentador', [{'s': 'CardBodyG', 'r': [('Mira y deja comentarios.', None)]}], 'PillAmber'),
    ('Editor', [{'s': 'CardBodyG', 'r': [('Escribe y cambia el diseño.', None)]}], 'PillMagenta'),
], w=9.6, gap=0.5)
b = callout(s, b + 0.4, 'info',
            [{'s': 'BodySG', 'r': [('Ponle nombre antes de compartir: ', None),
                                   ('es lo primero que se ve.', 'AccentSpanG')]}])
check_space(b, 'cierre de la lámina 6')
s.footer(PIE, '6')
s.notes(guion.notas('guardar'))

# ---------- 7 · VENTAJAS E INCONVENIENTES ----------
s = Slide(d, 'Ventajas')
y = head(s, '6 · VENTAJAS E INCONVENIENTES', 'Lo bueno y lo que conviene saber',
         'Ventajas claras y tres límites que se resuelven fácil.')
b1 = card(s, 2.0, y + 0.15, 14.45, None, 'Ventajas', [
    pro_item('Gratis y en el navegador. ', 'No hay que instalar nada.'),
    pro_item('Se guarda solo. ', 'Y se puede recuperar una versión anterior.'),
    pro_item('Se comparte fácil. ', 'Un enlace y cada uno elige su permiso.'),
], pill='PillTeal')
b2 = card(s, 17.35, y + 0.15, 14.45, None, 'Inconvenientes', [
    con_item('Sin internet no se edita. ', 'descarga una copia o usa el modo sin conexión.'),
    con_item('Depende de la cuenta. ', 'necesitas una cuenta de Google.'),
    con_item('Plantillas repetidas. ', 'cambia el título y añade una imagen propia.'),
], pill='PillMagenta')
b = max(b1, b2)
b = callout(s, b + 0.4, 'ok',
            [{'s': 'BodySG', 'r': [('Conclusión: ', None),
                                   ('para clase y trabajo en grupo funciona; para presentar sin conexión, descarga el PDF como copia de seguridad.',
                                    'AccentSpanG')]}])
check_space(b, 'cierre de la lámina 7')
s.footer(PIE, '7')
s.notes(guion.notas('ventajas'))

# ---------- 8 · PRÁCTICA GUIADA ----------
s = Slide(d, 'Practica')
y = head(s, '7 · PRÁCTICA GUIADA', 'Ahora te toca: crea tu primera diapositiva',
         'Cinco pasos y ocho minutos para hacerlo tú.')
b = numcards(s, y + 0.15, [
    ('1', 'Entra',
     [{'s': 'CardBodyG', 'r': [('Abre Drive con tu cuenta.', None)]}]),
    ('2', 'Crea',
     [{'s': 'CardBodyG', 'r': [('Nuevo → Google Slides.', None)]}], 'BtnTeal'),
    ('3', 'Escribe',
     [{'s': 'CardBodyG', 'r': [('Título y una idea.', None)]}], 'BtnMagenta'),
    ('4', 'Inserta',
     [{'s': 'CardBodyG', 'r': [('Insertar → Imagen.', None)]}], 'BtnAmber'),
    ('5', 'Presenta',
     [{'s': 'CardBodyG', 'r': [('Pulsa Presentar.', None)]}], 'BtnTeal'),
], w=5.64, gap=0.4)
b = callout(s, b + 0.3, 'ok',
            [{'s': 'BodySG', 'r': [('Cuando termines: ', None),
                                   ('cambia el nombre, comparte el enlace y pruébalo en modo presentación.',
                                    'AccentSpanG')]}])
b = tile(s, 2.0, b + 0.3, 29.8,
         'Al terminar, cada persona enseña su diapositiva al grupo en menos de un minuto.')
check_space(b, 'cierre de la lámina 8')
s.footer(PIE, '8')
s.notes(guion.notas('practica'))

# ---------- 9 · CIERRE ----------
s = Slide(d, 'Cierre')
pastel_bg(s, PASTEL_BLOBS_CIERRE)
chip(s, 2.3, 3.75, 'CIERRE · SESIÓN FORMATIVA', 'ChipLTeal', 'ChipTextD')
ty = 5.1
titulo = 'Ya sabes crear y presentar'
th = block_h(s, [{'s': 'TitleP', 'r': [(titulo, None)]}], 29.0)
s.text(2.3, ty, 29.0, th + 0.35,
       [{'s': 'TitleP', 'r': [(titulo, None)]}], name='titulo')
sy = ty + th + 0.55
subtitulo = ('Una idea por diapositiva, una imagen que ayude y una prueba '
             'antes de presentar.')
sh = block_h(s, [{'s': 'SubG', 'r': [(subtitulo, None)]}], 24.0)
s.text(2.3, sy, 24.0, sh + 0.3,
       [{'s': 'SubG', 'r': [(subtitulo, None)]}], name='subtitulo')
cy = sy + sh + 0.65
chips(s, 2.3, cy, [('20–30 MIN', 'ChipLMagenta'),
                   ('NIVEL BÁSICO', 'ChipLAmber'),
                   ('PREGUNTAS', 'ChipLTeal')], style='ChipTextD')
s.text(2.3, cy + 1.65, 22.0, 1.8,
       [{'s': 'BodySG', 'r': [('Imparten: ', None), (AUTOR, 'AccentSpanG')]}],
       name='autoria')
s.footer('SSCE0110 · ' + AUTOR_FULL + ' · revisado el 16/12/2026', None)
s.notes(guion.notas('cierre'))

d.save(SRC + '.fodp')
d.save_alt(SRC + '.alt.json')
if Slide.n != TOTAL:
    raise SystemExit('El pie anuncia %d láminas y se han generado %d'
                     % (TOTAL, Slide.n))
print('Generado %s.fodp (%d láminas) y %s.alt.json' % (SRC, Slide.n, SRC))
