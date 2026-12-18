#!/usr/bin/env python3
"""Genera el deck de la actividad «INTERNET: CONCEPTOS ASOCIADOS» (UD 4 · MF1443_3).

Trece láminas pastel («happy friendly») para investigar y presentar los nueve
conceptos asociados a Internet y su uso en la enseñanza: WWW, HTTP/HTTPS, URL,
HTML, CSS, JavaScript, servidores web, IP y navegadores. Cada concepto tiene su
icono PNG propio (`iconos_internet.py`), una tarjeta «¿Qué significa?», una
frase para recordarlo, un esquema visual y su aplicación didáctica.

Incluye notas del orador en las trece láminas, texto alternativo en iconos y
formas descriptivas, y animaciones de entrada por forma (`Slide.animate`) que
`postprocess_pptx.py --animate` convierte en el `p:timing` nativo.

Uso:
    python3 generar_presentacion_ud4.py
    soffice --headless --convert-to pptx --outdir .. presentacion_MF1443_3_UD4.fodp
    soffice --headless --convert-to pdf  --outdir .. presentacion_MF1443_3_UD4.fodp
    python3 postprocess_pptx.py ../presentacion_MF1443_3_UD4.pptx \\
            --alt presentacion_MF1443_3_UD4.alt.json \\
            --animate presentacion_MF1443_3_UD4.anim.json \\
            --transition 1=fade --transition 2=push:u:700 ...
    python3 check_deck.py ../presentacion_MF1443_3_UD4.pptx --strict
"""
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

from deck import Slide as _Slide  # noqa: E402
from theme_aula import check_space, _width  # noqa: E402
from theme_internet import (  # noqa: E402
    build, head, pastel_bg, blob, PASTEL_CIERRE, iconimg, icon_label, soft_box,
    dot, arrow, icon_card, icon_cards, card, cards, numcards, callout, chip,
    chips, tile, linklist, code_panel, barchart, footer_dark, block_h,
)
from iconos_internet import (  # noqa: E402
    generar as generar_iconos, ruta as icono_ruta, ALT as ICONO_ALT,
)
from PIL import Image as PILImage  # noqa: E402

FOTOS_DIR = os.path.join(BASE, 'presentacion_MF1443_3_UD4_fotos')
MF_ROOT = os.path.dirname(BASE)


def preparar_foto(archivo, lado=2.45):
    """Recorta la foto a cuadrado (centro) para la fila del concepto."""
    os.makedirs(FOTOS_DIR, exist_ok=True)
    im = PILImage.open(os.path.join(MF_ROOT, archivo))
    if im.mode in ('RGBA', 'P', 'LA'):
        im = im.convert('RGBA')
        fondo = PILImage.new('RGB', im.size, 'white')
        fondo.paste(im, mask=im.split()[-1])
        im = fondo
    else:
        im = im.convert('RGB')
    w, h = im.size
    m = min(w, h)
    im = im.crop(((w - m) // 2, (h - m) // 2, (w - m) // 2 + m, (h - m) // 2 + m))
    px = 600
    im = im.resize((px, px), PILImage.LANCZOS)
    out = os.path.join(FOTOS_DIR, os.path.splitext(archivo)[0] + '.jpg')
    im.save(out, quality=88)
    return out


FOTO_ALT = {
    'navegadores_web.jpeg': 'Logotipos de navegadores web sobre fondo de color',
    'http_https.png': 'Dos candados: HTTP abierto y HTTPS cerrado',
    'url_image.jpeg': 'Barra de direcciones con una URL de ejemplo',
    'html_image.jpeg': 'Etiquetas HTML y un documento HTML de ejemplo',
    'css_image.jpeg': 'Logotipo de CSS junto a reglas de estilo',
    'JavaScript_image.jpg': 'Engranajes con HTML, CSS, JavaScript y PHP',
    'servidor-web.jpg': 'Un servidor conectado a Internet y a varios equipos',
    'ip_dns_image.png': 'Esquema de IP, DNS y sitio web',
    'navegadores_web.webp': 'Logotipos de cinco navegadores web',
}

AUTOR = 'Antonio Jesús y Jacob · CEFI Formación (Almonte)'
PIE = 'MF1443_3 · UD 4 · Internet: conceptos asociados'
TOTAL = 15
U_MDN = 'https://developer.mozilla.org/es/docs/'
U_URL = ('https://developer.mozilla.org/es/docs/Learn_web_development/'
         'Howto/Web_mechanics/What_is_a_URL')
U_INT = ('https://developer.mozilla.org/es/docs/Learn_web_development/'
         'Howto/Web_mechanics/How_does_the_Internet_work')
U_SRV = ('https://developer.mozilla.org/es/docs/Learn_web_development/'
         'Howto/Web_mechanics/What_is_a_web_server')
U_DOM = ('https://developer.mozilla.org/es/docs/Learn_web_development/'
         'Howto/Web_mechanics/What_is_a_domain_name')
U_NAV = 'https://developer.mozilla.org/es/docs/Glossary/Browser'
U_RFC = 'https://www.rfc-editor.org/rfc/rfc9110.html'
U_STAT = 'https://gs.statcounter.com/browser-market-share'


class Slide(_Slide):
    """Lámina del deck: el pie lleva el folio «n / 13»."""

    def footer(self, left, right):
        return super().footer(left, '%d / %d' % (self.n, TOTAL))


generar_iconos()

d = build()
d.meta(
    title='INTERNET: CONCEPTOS ASOCIADOS · UD 4 · MF1443_3',
    author=AUTOR,
    subject='SSCE0110 · MF1443_3 · UD 4 · Utilización de la web como recurso didáctico',
    description=('Quince láminas para la actividad de la UD 4: los nueve '
                 'conceptos asociados a Internet (WWW, HTTP/HTTPS, URL, HTML, '
                 'CSS, JavaScript, servidores web, IP y navegadores), con su '
                 'significado, su uso, un esquema, su aplicación en la '
                 'enseñanza, iconos propios, una gráfica de navegadores, una '
                 'lámina de ventajas y límites en el proceso de enseñanza-'
                 'aprendizaje y el cierre de agradecimiento de Antonio Jesús y '
                 'Jacob.'),
    keywords=('SSCE0110, MF1443_3, UD 4, Internet, WWW, HTTP, HTTPS, URL, '
              'HTML, CSS, JavaScript, servidor web, IP, navegador, '
              'recurso didáctico, accesibilidad'),
)

# ---------- piezas reutilizables ----------
def puntos(items, estilo='CardBodyG'):
    return [{'s': estilo, 'r': [('• ', 'AccentSpanG'), (t, None)]}
            for t in items]


def panel(s, x, y, w, h, titulo, color='Indigo'):
    """Panel blanco redondeado con barra de color y título; devuelve y interior."""
    s.rect('RoundW', x, y, w, h, desc='')
    s.rect('Pill' + color, x, y, 0.16, h, desc='')
    s.text(x + 0.5, y + 0.13, w - 1.0, 0.72,
           [{'s': 'PanelTitle', 'r': [(titulo, None)]}])
    return y + 1.0


def mock_ventana(s, x, y, w, h, url, color='Indigo', contenido=None):
    """Ventana de navegador pastel con tres puntos y su barra de direcciones."""
    s.rect('RoundW', x, y, w, h, desc='')
    s.rect('Call' + color, x + 0.12, y + 0.12, w - 0.25, 0.82, desc='')
    for i in range(3):
        s.ellipse('Dot' + color, x + 0.34 + i * 0.42, y + 0.40, 0.24, 0.24,
                  desc='')
    s.rect('WhiteFlat', x + 1.95, y + 0.26, w - 2.25, 0.52, desc='')
    s.text(x + 2.15, y + 0.30, w - 2.55, 0.44,
           [{'s': 'MiniBody', 'r': [(url, None)]}], anchor='frMid')
    if contenido:
        contenido(s, x + 0.35, y + 1.15, w - 0.7, h - 1.35)
    return y + h


def animar_cabecera(s):
    s.animate(['antetitulo-fondo', 'antetitulo'], 'fade', 0, 350)
    s.animate('titulo', 'wipe-up', 120, 550)
    s.animate('subtitulo', 'fade-up', 320, 480)


def bloque_significado(s, y, icono, definicion, frase, color='Indigo',
                       efecto_icono='fade', foto=None):
    """Fila superior: foto (o icono) + tarjeta «¿Qué significa?» con la frase."""
    mi = s.mark()
    if foto:
        ruta_foto = preparar_foto(foto)
        s.image(ruta_foto, 2.0, y, 2.45, 2.45, name='foto-concepto',
                desc=FOTO_ALT.get(foto, 'Fotografía del concepto'))
        s.image(icono_ruta(icono), 3.63, y + 1.58, 0.85, 0.85,
                name='icono-concepto', desc=ICONO_ALT[icono])
    else:
        iconimg(s, 2.0, y, 2.45, icono, name='icono-concepto')
    s.animate_since(mi, efecto_icono, 420, 500)
    mb = s.mark()
    cuerpo = [{'s': 'CardBodyS', 'r': [(definicion, None)]},
              {'s': 'CardBodyS', 'r': [('«' + frase + '»', 'BoldInkSm')]}]
    b = card(s, 4.95, y, 26.85, None, '¿Qué significa?', cuerpo,
             'Pill' + color)
    s.animate_since(mb, 'fade-up', 480, 450, step=45)
    return check_space(max(y + 2.45, b) + 0.22, 'bloque de significado')


def callout_ensenanza(s, y, texto, extra=None):
    """Llamada verde «En la enseñanza» con animación de entrada."""
    mc = s.mark()
    items = [{'s': 'BodySG', 'r': [('En la enseñanza: ', 'TealSpanG'),
                                   (texto, None)]}]
    if extra:
        items.append({'s': 'BodySG', 'r': [('En el aula: ', 'AccentSpanG'),
                                           (extra, None)]})
    b = callout(s, y, 'ok', items)
    s.animate_since(mc, 'fade', 900, 500, step=55)
    return b


# ---------- 1 · PORTADA ----------
s = Slide(d, 'Portada')
pastel_bg(s)
mk = s.mark()
chip(s, 2.3, 2.25, 'UD 4 · MF1443_3 · ACTIVIDAD', 'BtnViolet')
s.animate_since(mk, 'fade', 0, 400)

mk = s.mark()
s.text(2.3, 3.2, 19.0, 4.4, [
    {'s': 'TitleXL', 'r': [('INTERNET:', None)]},
    {'s': 'TitleXL2', 'r': [('CONCEPTOS ASOCIADOS', None)]},
], name='titulo')
s.animate_since(mk, 'fade-up', 150, 600)

mk = s.mark()
s.text(2.3, 9.05, 18.0, 2.8,
       [{'s': 'SubG', 'r': [('Nueve conceptos para entender la web y usarla '
                             'como recurso didáctico: significado, uso, '
                             'esquema y aplicación en el aula.', None)]}],
       name='subtitulo')
s.animate_since(mk, 'fade-up', 350, 500)

mk = s.mark()
chips(s, 2.3, 12.6, [('9 CONCEPTOS', 'BtnIndigo'), ('15 LÁMINAS', 'BtnTeal'),
                     ('HTML + POWERPOINT', 'BtnMagenta')])
s.animate_since(mk, 'fade-up', 550, 450, step=55)

mk = s.mark()
s.text(2.3, 13.95, 18.0, 0.8,
       [{'s': 'MiniLbl', 'r': [('Autores: Antonio Jesús y Jacob · Actividad '
                                  'de la UD 4 · MF1443_3', None)]}])
s.animate_since(mk, 'fade-up', 720, 400, step=45)

mk = s.mark()
chip(s, 21.4, 2.75, '9 CONCEPTOS · 9 ICONOS', 'BtnIndigo')
s.animate_since(mk, 'fade', 600, 400)

ICONOS_PORTADA = [
    ('www', 'WWW', 21.7, 4.0), ('http', 'HTTP / HTTPS', 24.7, 4.0),
    ('url', 'URL', 27.7, 4.0),
    ('html', 'HTML', 21.7, 7.25), ('css', 'CSS', 24.7, 7.25),
    ('javascript', 'JAVASCRIPT', 27.7, 7.25),
    ('servidor', 'SERVIDOR', 21.7, 10.5), ('ip', 'IP', 24.7, 10.5),
    ('navegador', 'NAVEGADOR', 27.7, 10.5),
]
mk = s.mark()
for clave, etiqueta, gx, gy in ICONOS_PORTADA:
    icon_label(s, gx, gy, 2.35, clave, etiqueta)
s.animate_since(mk, 'fade-up', 800, 420, step=45)

s.footer('SSCE0110 · Antonio Jesús y Jacob · CEFI Formación (Almonte) · diciembre 2026', '1')
s.notes('Qué decir: esta es la presentación de la actividad de la UD 4. No es un '
        'temario que se lee: son nueve conceptos que hay que investigar y saber '
        'explicar con un ejemplo de aula cada uno.\n'
        'Se presenta en dos minutos por concepto: qué significa, para qué se usa, '
        'el esquema que lo resume y cómo se aprovecha en la enseñanza.\n'
        'Los nueve iconos son la pista visual de cada lámina; el orden va del '
        'más general (la Web) al más cercano (el navegador).')

# ---------- 2 · MAPA DE LA ACTIVIDAD ----------
s = Slide(d, 'Mapa')
y = head(s, 'CÓMO USAR ESTA PRESENTACIÓN', 'Nueve conceptos, una misma red',
         'Tres preguntas por concepto: qué significa, para qué se usa y cómo ayuda a enseñar.')
animar_cabecera(s)

ml = s.mark()
soft_box(s, 2.0, y, 14.3, 7.35, 'Indigo')
iconimg(s, 2.35, y + 0.35, 1.1, 'red')
s.text(3.6, y + 0.38, 12.3, 0.55,
       [{'s': 'MiniTitle', 'r': [('INTERNET · la infraestructura', None)]}])
s.text(3.6, y + 1.05, 12.3, 1.15,
       [{'s': 'MiniLbl', 'r': [('La red mundial de ordenadores conectados: '
                                  'cables, routers y direcciones IP.', None)]}])
soft_box(s, 4.6, y + 2.35, 11.2, 3.3, 'Teal')
iconimg(s, 4.95, y + 2.6, 1.05, 'www')
s.text(6.15, y + 2.62, 9.2, 0.55,
       [{'s': 'MiniTitle', 'r': [('WEB (WWW) · el servicio', None)]}])
s.text(6.15, y + 3.32, 9.2, 2.0,
       [{'s': 'MiniLbl', 'r': [('Páginas enlazadas por hipervínculos que se '
                                  'piden con HTTP/HTTPS y se ven en el '
                                  'navegador.', None)]}])
s.text(4.6, y + 5.9, 11.2, 1.2,
       [{'s': 'MiniLbl', 'r': [('Otros servicios que también viajan por '
                                  'Internet: correo, videollamada, mensajería '
                                  'y juegos en red.', None)]}])
s.animate_since(ml, 'fade', 380, 450, step=35)

MAPA = [
    ('www', 'Indigo', '1 · WWW', 'Páginas enlazadas'),
    ('http', 'Teal', '2 · HTTP/HTTPS', 'Petición y respuesta'),
    ('url', 'Magenta', '3 · URL', 'La dirección única'),
    ('html', 'Amber', '4 · HTML', 'La estructura'),
    ('css', 'Violet', '5 · CSS', 'La presentación'),
    ('javascript', 'Sky', '6 · JAVASCRIPT', 'La interactividad'),
    ('servidor', 'Teal', '7 · SERVIDOR', 'Quién entrega'),
    ('ip', 'Amber', '8 · IP', 'La dirección de red'),
    ('navegador', 'Violet', '9 · NAVEGADOR', 'La ventana a la web'),
]
mk = s.mark()
for i, (ic, col, ti, clue) in enumerate(MAPA):
    cx = 17.1 + (i % 3) * 4.9
    cy = y + (i // 3) * 2.35
    soft_box(s, cx, cy, 4.5, 2.05, col)
    iconimg(s, cx + 0.15, cy + 0.6, 0.85, ic)
    s.text(cx + 1.05, cy + 0.3, 3.35, 0.5,
           [{'s': 'MiniCardT', 'r': [(ti, None)]}])
    s.text(cx + 1.05, cy + 0.82, 3.35, 1.05,
           [{'s': 'MiniCardB', 'r': [(clue, None)]}])
s.animate_since(mk, 'fade-up', 500, 380, step=25)

mc = s.mark()
callout(s, y + 7.6, 'info',
        [{'s': 'BodySG', 'r': [('La actividad: ', 'AccentSpanG'),
                               ('elige un concepto, investiga y completa su '
                                'ficha (significado · uso · esquema · '
                                'aplicación en el aula).', None)]}])
s.animate_since(mc, 'fade', 1050, 500, step=50)

s.footer(PIE, '2')
s.notes('Qué decir: antes de entrar en cada concepto, dejamos claro el mapa: '
        'Internet es la gran red; la Web (WWW) es uno de los servicios que '
        'funcionan sobre ella, junto al correo o la videollamada.\n'
        'Cada una de las nueve láminas siguientes responde a las tres mismas '
        'preguntas: qué significa, para qué se usa y cómo ayuda a enseñar.\n'
        'La actividad consiste en completar una ficha por concepto; se puede '
        'hacer en grupos de dos o tres y presentar cada ficha en dos minutos.')

# ---------- 3 · WWW ----------
s = Slide(d, 'WWW')
y = head(s, 'CONCEPTO 1 DE 9 · WWW', 'WWW: la telaraña de páginas enlazadas',
         'Páginas unidas por hipervínculos, accesibles con un navegador.')
animar_cabecera(s)
y = bloque_significado(
    s, y, 'www',
    'Sistema de páginas y documentos enlazados por hipervínculos, accesibles '
    'con un navegador. La Web es un servicio que corre sobre Internet.',
    'Internet es la red; la Web es el servicio que enlaza páginas.',
    'Indigo', 'fade', foto='navegadores_web.jpeg')

mks = s.mark()
panel(s, 2.0, y, 29.8, 3.85, 'Del clic a la página: cuatro piezas que ya conoces', 'Indigo')
PIEZAS = [
    ('navegador', 'Violet', 'Navegador', 'pide la URL'),
    ('url', 'Magenta', 'URL', 'dirección única'),
    ('http', 'Teal', 'HTTP / HTTPS', 'petición y respuesta'),
    ('servidor', 'Indigo', 'Servidor', 'entrega la página'),
]
bx = 2.5
for ic, col, ti, clue in PIEZAS:
    soft_box(s, bx, y + 1.0, 5.35, 1.7, col)
    iconimg(s, bx + 0.2, y + 1.22, 0.85, ic)
    s.text(bx + 1.15, y + 1.14, 4.05, 0.5,
           [{'s': 'MiniCB', 'r': [(ti, None)]}])
    s.text(bx + 0.25, y + 1.84, 4.85, 0.5,
           [{'s': 'MiniC', 'r': [(clue, None)]}])
    if bx < 22.0:
        arrow(s, bx + 5.4, y + 1.4, 1.1, 0.9)
    bx += 6.55
s.text(2.5, y + 2.9, 28.8, 0.75,
       [{'s': 'MiniLbl', 'r': [('La Web es la parte de Internet que enlaza '
                                  'páginas: un clic en un hipervínculo lleva a '
                                  'otra URL y a otra página.', None)]}])
s.animate_since(mks, 'fade-up', 360, 420, step=25)

callout_ensenanza(
    s, y + 3.98,
    'convierte enlaces en una caza del tesoro.',
    'pide citar con enlace y fecha (TASL).')
s.footer(PIE, '3')
s.notes('Qué decir: la Web es un servicio de Internet, no toda Internet. '
        'Insiste en esa diferencia con un ejemplo: el correo y la videollamada '
        'también viajan por Internet, pero no son la WWW.\n'
        'El esquema resume el viaje de un clic: el navegador usa una URL, pide '
        'la página con HTTP/HTTPS y el servidor la entrega.\n'
        'En la enseñanza la Web es sobre todo una fuente de recursos: hay que '
        'curar, comprobar y citar. La fórmula TASL recuerda qué datos pedir: '
        'título, autoría, fuente, licencia y enlace.')

# ---------- 4 · HTTP / HTTPS ----------
s = Slide(d, 'HTTP')
y = head(s, 'CONCEPTO 2 DE 9 · HTTP · HTTPS',
         'HTTP y HTTPS: petición y respuesta',
         'El navegador pide y el servidor responde; HTTPS cifra.')
animar_cabecera(s)
y = bloque_significado(
    s, y, 'http',
    'Protocolo que define cómo se piden y transmiten los mensajes entre '
    'navegador y servidor. Sin estado: cada petición aparte.',
    'Con HTTPS, el mensaje viaja cifrado por el camino.',
    'Teal', 'fade-up', foto='http_https.png')

mks = s.mark()
panel(s, 2.0, y, 29.8, 3.55, 'Una petición, paso a paso', 'Teal')
soft_box(s, 2.5, y + 1.02, 3.0, 0.9, 'Indigo')
s.text(2.55, y + 1.02, 2.9, 0.9, [{'s': 'MiniCB', 'r': [('Petición', None)]}],
       anchor='frMid')
soft_box(s, 5.65, y + 1.02, 4.25, 0.9, 'Violet')
s.text(5.75, y + 1.02, 4.05, 0.9, [{'s': 'MiniCB', 'r': [('Navegador', None)]}],
       anchor='frMid')
arrow(s, 9.95, y + 1.02, 0.9, 0.9)
soft_box(s, 10.9, y + 1.02, 5.5, 0.9, 'Indigo')
s.text(11.0, y + 1.02, 5.3, 0.9,
       [{'s': 'MiniCB', 'r': [('GET /curso/index.html', None)]}],
       anchor='frMid')
arrow(s, 16.45, y + 1.02, 0.9, 0.9)
soft_box(s, 17.4, y + 1.02, 4.3, 0.9, 'Teal')
s.text(17.5, y + 1.02, 4.1, 0.9, [{'s': 'MiniCB', 'r': [('Servidor web', None)]}],
       anchor='frMid')
soft_box(s, 2.5, y + 2.32, 3.0, 0.9, 'Teal')
s.text(2.55, y + 2.32, 2.9, 0.9, [{'s': 'MiniCB', 'r': [('Respuesta', None)]}],
       anchor='frMid')
soft_box(s, 5.65, y + 2.32, 4.25, 0.9, 'Violet')
s.text(5.75, y + 2.32, 4.05, 0.9, [{'s': 'MiniCB', 'r': [('Navegador', None)]}],
       anchor='frMid')
soft_box(s, 10.9, y + 2.32, 5.5, 0.9, 'Teal')
s.text(11.0, y + 2.32, 5.3, 0.9,
       [{'s': 'MiniCB', 'r': [('200 OK + HTML', None)]}], anchor='frMid')
soft_box(s, 17.4, y + 2.32, 4.3, 0.9, 'Teal')
s.text(17.5, y + 2.32, 4.1, 0.9, [{'s': 'MiniCB', 'r': [('Servidor web', None)]}],
       anchor='frMid')
arrow(s, 9.95, y + 2.32, 0.9, 0.9, '←')
arrow(s, 16.45, y + 2.32, 0.9, 0.9, '←')
soft_box(s, 22.3, y + 1.02, 8.9, 2.2, 'Teal')
iconimg(s, 22.5, y + 1.14, 0.8, 'http')
s.text(23.4, y + 1.18, 7.6, 0.5,
       [{'s': 'MiniTitle', 'r': [('HTTPS = HTTP + TLS', None)]}])
s.text(22.5, y + 1.86, 8.5, 1.25,
       [{'s': 'MiniLbl', 'r': [('El candado cifra contraseñas, formularios y '
                                  'datos del alumnado.', None)]}])
s.animate_since(mks, 'wipe-right', 360, 420, step=20)

callout_ensenanza(
    s, y + 3.72,
    'comprueba el candado HTTPS antes de pedir datos.',
    'compara una URL http con su https.')
s.footer(PIE, '4')
s.notes('Qué decir: HTTP es el idioma que hablan navegador y servidor: una '
        'petición (GET, POST…) y una respuesta con un código (200, 404, 500). '
        'Es «sin estado»: el servidor no recuerda la petición anterior.\n'
        'HTTPS es el mismo protocolo dentro de un túnel cifrado TLS. El '
        'candado no dice que la web sea buena o fiable: dice que el viaje va '
        'cifrado. Aun así, es obligatorio cuando hay contraseñas o datos.\n'
        'En el aula se puede pedir al alumnado que abra el panel de red del '
        'navegador y vea una petición y su código de respuesta.')

# ---------- 5 · URL ----------
s = Slide(d, 'URL')
y = head(s, 'CONCEPTO 3 DE 9 · URL', 'URL: la dirección única de un recurso',
         'La dirección única de un recurso: qué se pide y a quién.')
animar_cabecera(s)
y = bloque_significado(
    s, y, 'url',
    'Dirección única de un recurso en Internet: página, imagen, vídeo o '
    'documento. El navegador la usa para pedirlo.',
    'Si cambia la URL, cambia el recurso.',
    'Magenta', 'fade', foto='url_image.jpeg')

mks = s.mark()
panel(s, 2.0, y, 29.8, 3.8, 'Anatomía de una URL', 'Magenta')
PARTES = [
    ('https://', 'Indigo', 'protocolo', 'seguro (TLS)'),
    ('www.cefi.es', 'Teal', 'dominio', 'el servidor'),
    ('/cursos/mf1443/', 'Amber', 'ruta', 'el recurso'),
    ('?modulo=4', 'Magenta', 'parámetros', 'opciones'),
    ('#recursos', 'Violet', 'ancla', 'salto interno'),
]
ws = [max(2.1, _width(t, True, 18) + 0.8) for t, _, _, _ in PARTES]
total = sum(ws) + 4 * 0.16
if total > 28.6:
    f = 28.6 / total
    ws = [w * f for w in ws]
    total = 28.6
bx = 2.5 + (28.8 - total) / 2.0
for (txt, col, lab, sub), wseg in zip(PARTES, ws):
    s.rect('Bar' + col, bx, y + 1.02, wseg, 0.9, desc='')
    s.text(bx, y + 1.02, wseg, 0.9, [{'s': 'UrlPart', 'r': [(txt, None)]}],
           anchor='frMid')
    s.text(bx - 0.15, y + 2.02, wseg + 0.3, 0.9,
           [{'s': 'MiniCB', 'r': [(lab, None)]},
            {'s': 'MiniC', 'r': [(sub, None)]}])
    bx += wseg + 0.16
s.text(2.5, y + 3.05, 28.8, 0.6,
       [{'s': 'MiniLbl', 'r': [('URL semántica y estable: minúsculas, sin '
                                  'espacios y con palabras con sentido.',
                                  None)]}])
s.animate_since(mks, 'fade', 360, 420, step=25)

callout_ensenanza(
    s, y + 4.0,
    'comparte la URL exacta de la fuente, no «búscalo».',
    'pide acortar una URL y crear un QR.')
s.footer(PIE, '5')
s.notes('Qué decir: la URL tiene cinco partes que se leen de izquierda a '
        'derecha: protocolo, dominio, ruta, parámetros y ancla. Cambiar '
        'cualquiera cambia el recurso.\n'
        'Un enlace permanente y semántico es más fácil de compartir y de citar; '
        'los enlaces con códigos largos suelen caducar.\n'
        'En la enseñanza: pegar la URL exacta también es citar. Si se usa un QR, '
        'conviene comprobarlo con el móvil antes de clase.')

# ---------- 6 · HTML ----------
s = Slide(d, 'HTML')
y = head(s, 'CONCEPTO 4 DE 9 · HTML', 'HTML: la estructura del contenido',
         'Etiquetas que dicen qué es cada cosa: la estructura del contenido.')
animar_cabecera(s)
y = bloque_significado(
    s, y, 'html',
    'Lenguaje de marcado que define la estructura del contenido: títulos, '
    'párrafos, enlaces, imágenes y listas.',
    'HTML pone el esqueleto; CSS viste y JavaScript actúa.',
    'Amber', 'fade-up', foto='html_image.jpeg')

mks = s.mark()
panel(s, 2.0, y, 29.8, 3.65, 'Del código a la página', 'Amber')
code_panel(s, 2.5, y + 1.0, 13.5,
           ['<h1>UD 4 · Internet</h1>',
            '<img src="mapa.png" alt="Mapa de la red">'],
           title='index.html')
arrow(s, 16.25, y + 1.9, 1.0, 0.9)
s.rect('RoundW', 17.55, y + 1.0, 13.7, 2.2, desc='')
s.rect('CallAmber', 17.7, y + 1.08, 13.4, 0.42, desc='')
s.text(17.9, y + 1.08, 13.0, 0.42,
       [{'s': 'MiniBody', 'r': [('<header>  cabecera', None)]}], anchor='frMid')
s.rect('CallViolet', 17.7, y + 1.54, 13.4, 0.38, desc='')
s.text(17.9, y + 1.54, 13.0, 0.38,
       [{'s': 'MiniBody', 'r': [('<nav>  menú de navegación', None)]}],
       anchor='frMid')
s.rect('CallIndigo', 17.7, y + 1.96, 8.3, 0.5, desc='')
s.text(17.85, y + 1.96, 8.0, 0.5,
       [{'s': 'MiniBody', 'r': [('<main>  <h1> y <p>', None)]}],
       anchor='frMid')
s.rect('CallTeal', 26.15, y + 1.96, 4.95, 0.5, desc='')
s.text(26.3, y + 1.96, 4.65, 0.5,
       [{'s': 'MiniBody', 'r': [('<img alt="…">', None)]}],
       anchor='frMid')
s.rect('CallIndigo', 17.7, y + 2.56, 13.4, 0.4, desc='')
s.text(17.9, y + 2.56, 13.0, 0.4,
       [{'s': 'MiniBody', 'r': [('<footer>  pie de página', None)]}],
       anchor='frMid')
s.animate_since(mks, 'wipe-left', 360, 420, step=25)

callout_ensenanza(
    s, y + 3.82,
    'redacta apuntes con encabezados, listas y tablas.',
    'pide una página HTML con su alt.')
s.footer(PIE, '6')
s.notes('Qué decir: HTML no programa: marca. Cada etiqueta dice qué es cada '
        'cosa y el navegador construye con ellas un árbol de contenido.\n'
        'La misma página del esquema se ve con etiquetas semánticas: header, '
        'nav, main y footer. Eso ayuda a los lectores de pantalla y a los '
        'buscadores.\n'
        'El atributo alt es obligatorio en las imágenes didácticas: describe lo '
        'que se ve para quien no puede verlo. En Moodle y H5P también se pide.')

# ---------- 7 · CSS ----------
s = Slide(d, 'CSS')
y = head(s, 'CONCEPTO 5 DE 9 · CSS', 'CSS: presentación y legibilidad',
         'Color, tipografía, espaciado y composición de la página.')
animar_cabecera(s)
y = bloque_significado(
    s, y, 'css',
    'Lenguaje de estilos que describe la presentación del HTML: colores, '
    'fuentes, tamaños, márgenes y diseño adaptable.',
    'El HTML dice «título»; el CSS decide cómo se lee.',
    'Violet', 'fade', foto='css_image.jpeg')

mks = s.mark()
panel(s, 2.0, y, 29.8, 3.85, 'La misma página, con y sin CSS', 'Violet')
s.text(2.5, y + 1.0, 13.4, 0.42,
       [{'s': 'MiniCB', 'r': [('Sin CSS: solo estructura', None)]}])
s.text(17.9, y + 1.0, 13.4, 0.42,
       [{'s': 'MiniCB', 'r': [('Con CSS: legible y jerárquica', None)]}])
s.rect('RoundW', 2.5, y + 1.5, 13.4, 1.55, desc='')
s.text(2.8, y + 1.56, 12.8, 1.4,
       [{'s': 'MiniBody', 'r': [('UD 4. Internet. La web como recurso '
                                  'didáctico. HTML estructura. CSS presenta. '
                                  'Todo seguido, sin jerarquía.', None)]}])
arrow(s, 16.25, y + 1.82, 1.0, 0.9)
s.rect('RoundW', 17.7, y + 1.5, 13.6, 1.55, desc='')
iconimg(s, 17.92, y + 1.54, 0.5, 'css')
s.text(18.52, y + 1.52, 12.5, 0.5,
       [{'s': 'MiniTitle', 'r': [('UD 4 · Internet', None)]}])
s.rect('CallViolet', 17.95, y + 2.15, 13.1, 0.32, desc='')
s.text(18.15, y + 2.15, 12.7, 0.32,
       [{'s': 'MiniBody', 'r': [('La web como recurso didáctico', None)]}],
       anchor='frMid')
s.text(17.95, y + 2.5, 13.1, 0.5,
       [{'s': 'MiniLbl', 'r': [('Títulos grandes, texto con aire y contraste.',
                                  None)]}])
s.text(2.5, y + 3.15, 28.8, 0.45,
       [{'s': 'MiniLbl', 'r': [('Regla, selector y propiedad:  h1 { '
                                  'font-size: 28pt; }  ·  la cascada aplica '
                                  'los estilos en orden.', None)]}])
s.animate_since(mks, 'fade-up', 360, 420, step=25)

callout_ensenanza(
    s, y + 3.98,
    'contraste alto y 24–28 pt para proyectar e imprimir.',
    'cambia solo el CSS y compara la legibilidad.')
s.footer(PIE, '7')
s.notes('Qué decir: CSS separa el contenido (HTML) de su presentación. Un '
        'cambio en una hoja de estilos cambia todas las páginas a la vez.\n'
        'Los dos recuadros enseñan el mismo texto: sin CSS todo pesa igual; con '
        'CSS hay jerarquía, aire y contraste. En un aula, eso es legibilidad.\n'
        'Para proyectar, cuerpo de 24–28 pt y contraste alto; para imprimir, '
        'comprobar el PDF. El diseño adaptable (responsive) evita que el '
        'alumnado tenga que hacer zoom en el móvil.')

# ---------- 8 · JAVASCRIPT ----------
s = Slide(d, 'JavaScript')
y = head(s, 'CONCEPTO 6 DE 9 · JAVASCRIPT', 'JavaScript: la página que responde',
         'El lenguaje que da comportamiento e interactividad en la web.')
animar_cabecera(s)
y = bloque_significado(
    s, y, 'javascript',
    'Lenguaje de programación que se ejecuta en el navegador: reacciona a '
    'clics, valida formularios y anima.',
    'HTML estructura, CSS viste y JavaScript actúa.',
    'Sky', 'fade-up', foto='JavaScript_image.jpg')

mks = s.mark()
panel(s, 2.0, y, 29.8, 3.7, 'Las tres capas de una página', 'Sky')
CAPAS = [
    ('html', 'Amber', 'HTML', 'estructura'),
    ('css', 'Violet', 'CSS', 'presentación'),
    ('javascript', 'Sky', 'JavaScript', 'comportamiento'),
]
bx = 2.5
for i, (ic, col, ti, clue) in enumerate(CAPAS):
    soft_box(s, bx, y + 1.0, 7.0, 1.75, col)
    iconimg(s, bx + 0.25, y + 1.2, 0.95, ic)
    s.text(bx + 1.35, y + 1.12, 5.4, 0.55,
           [{'s': 'MiniTitle', 'r': [(ti, None)]}])
    s.text(bx + 1.35, y + 1.66, 5.4, 0.6,
           [{'s': 'MiniLbl', 'r': [(clue, None)]}])
    if i < 2:
        s.text(bx + 7.05, y + 1.38, 0.75, 0.9,
               [{'s': 'Arrow', 'r': [('+', None)]}])
    bx += 7.8
soft_box(s, 2.5, y + 2.9, 28.8, 0.7, 'Teal')
s.text(2.7, y + 2.9, 28.4, 0.7,
       [{'s': 'MiniCB', 'r': [('= Página web interactiva: el HTML da la '
                                 'estructura, el CSS la presenta y JavaScript '
                                 'la hace reaccionar.', None)]}],
       anchor='frMid')
s.animate_since(mks, 'wipe-right', 360, 420, step=25)

callout_ensenanza(
    s, y + 3.88,
    'busca respuesta inmediata: cuestionarios y simuladores.',
    'prueba H5P o Moodle antes de programar.')
s.footer(PIE, '8')
s.notes('Qué decir: JavaScript es el único de los tres lenguajes de la web que '
        'es de programación. Se ejecuta en el navegador, no en el servidor (salvo '
        'Node.js) y sirve para que la página reaccione.\n'
        'Los ejemplos de aula son cotidianos: un cuestionario que corrige al '
        'momento, un botón que muestra una pista, una gráfica que se dibuja con '
        'los datos que escribe el grupo.\n'
        'Antes de programar desde cero, H5P y Moodle ya traen actividades '
        'interactivas accesibles y con seguimiento.')

# ---------- 9 · SERVIDORES WEB ----------
s = Slide(d, 'Servidores')
y = head(s, 'CONCEPTO 7 DE 9 · SERVIDORES WEB',
         'Servidores web: guardar y entregar',
         'Equipos y programas que guardan el sitio y atienden cada petición.')
animar_cabecera(s)
y = bloque_significado(
    s, y, 'servidor',
    'Equipo y programa que guardan el sitio y responden a las peticiones '
    'HTTP: contenido estático o generado con datos.',
    'El navegador pide; el servidor busca y responde.',
    'Teal', 'fade', foto='servidor-web.jpg')

mks = s.mark()
panel(s, 2.0, y, 29.8, 3.7, 'Del navegador al servidor, y vuelta', 'Teal')
NODOS = [
    (2.5, 7.2, 'Violet', 'navegador', 'Navegador', 'pide la URL'),
    (11.1, 9.0, 'Teal', 'servidor', 'Servidor web', 'busca y entrega el recurso'),
    (21.8, 9.3, 'Amber', 'datos', 'Archivos y datos',
     'contenido estático o dinámico'),
]
for nx, nw, col, ic, ti, clue in NODOS:
    soft_box(s, nx, y + 1.0, nw, 1.75, col)
    iconimg(s, nx + 0.22, y + 1.22, 0.9, ic)
    s.text(nx + 1.28, y + 1.1, nw - 1.45, 0.55,
           [{'s': 'MiniTitle', 'r': [(ti, None)]}])
    s.text(nx + 1.28, y + 1.65, nw - 1.45, 0.95,
           [{'s': 'MiniC', 'r': [(clue, None)]}])
arrow(s, 9.9, y + 1.4, 1.1, 0.9)
arrow(s, 20.35, y + 1.4, 1.1, 0.9)
s.text(2.5, y + 2.9, 28.8, 0.6,
       [{'s': 'MiniCB', 'r': [('← respuesta: la página (HTML + CSS + JS) '
                                 'vuelve al navegador', None)]}])
s.animate_since(mks, 'fade', 360, 420, step=25)

callout_ensenanza(
    s, y + 3.88,
    'Moodle y tu portfolio viven en un servidor: explícalo.',
    'distingue hospedaje, dominio y copia de seguridad.')
s.footer(PIE, '9')
s.notes('Qué decir: un servidor web puede ser hardware, software o los dos: '
        'un ordenador que ejecuta Apache, Nginx o IIS y guarda los archivos del '
        'sitio. Entiende URLs y HTTP y contesta con la página o con un error.\n'
        'El contenido puede ser estático (el archivo tal cual) o dinámico (se '
        'genera en el momento, como en Moodle o un blog, consultando una base '
        'de datos).\n'
        'En la enseñanza: publicar en GitHub Pages o usar el Moodle del centro '
        'hace tangible la diferencia entre hospedaje, dominio y copia de '
        'seguridad.')

# ---------- 10 · IP ----------
s = Slide(d, 'IP')
y = head(s, 'CONCEPTO 8 DE 9 · IP', 'IP: la dirección de cada dispositivo',
         'Número único de cada dispositivo; el DNS traduce el dominio.')
animar_cabecera(s)
y = bloque_significado(
    s, y, 'ip',
    'Número que identifica un dispositivo en la red: IPv4 son cuatro grupos '
    'de 0 a 255; IPv6 es más larga.',
    'Los nombres son para personas; las IP, para máquinas.',
    'Amber', 'fade-up', foto='ip_dns_image.png')

mks = s.mark()
panel(s, 2.0, y, 29.8, 3.9, 'Del nombre de dominio a la IP', 'Amber')
soft_box(s, 2.5, y + 1.0, 5.0, 1.4, 'Teal')
s.text(2.65, y + 1.06, 4.7, 0.5,
       [{'s': 'MiniTitle', 'r': [('www.cefi.es', None)]}])
s.text(2.65, y + 1.62, 4.7, 0.7,
       [{'s': 'MiniC', 'r': [('nombre de dominio', None)]}])
arrow(s, 7.65, y + 1.25, 0.95, 0.9)
soft_box(s, 8.7, y + 1.0, 4.2, 1.4, 'Indigo')
s.text(8.8, y + 1.06, 4.0, 0.5,
       [{'s': 'MiniCB', 'r': [('DNS', None)]}])
s.text(8.8, y + 1.62, 4.0, 0.7,
       [{'s': 'MiniC', 'r': [('nombre → IP', None)]}])
arrow(s, 13.05, y + 1.25, 0.95, 0.9)
soft_box(s, 14.1, y + 1.0, 5.9, 1.4, 'Teal')
s.text(14.2, y + 1.06, 5.7, 0.5,
       [{'s': 'MiniCB', 'r': [('203.0.113.24', None)]}])
s.text(14.2, y + 1.62, 5.7, 0.7,
       [{'s': 'MiniC', 'r': [('la IP del servidor', None)]}])
s.text(2.5, y + 2.62, 17.5, 1.05,
       [{'s': 'MiniLbl', 'r': [('El router del centro asigna IP privadas '
                                  '(192.168.x.x) a los equipos del aula; la IP '
                                  'pública es la del centro.', None)]}])
soft_box(s, 20.4, y + 1.0, 10.9, 2.9, 'Amber')
s.text(20.65, y + 1.1, 10.4, 0.55,
       [{'s': 'MiniTitle', 'r': [('IPv4 en cuatro grupos', None)]}])
bx = 20.65
for i, oct_ in enumerate(['192', '168', '1', '24']):
    s.rect('WhiteFlat', bx, y + 1.68, 2.0, 0.8, desc='')
    s.text(bx, y + 1.68, 2.0, 0.8, [{'s': 'MiniCB', 'r': [(oct_, None)]}],
           anchor='frMid')
    if i < 3:
        s.text(bx + 2.0, y + 1.68, 0.45, 0.8,
               [{'s': 'MiniCB', 'r': [('·', None)]}], anchor='frMid')
    bx += 2.45
s.text(20.65, y + 2.48, 10.4, 1.15,
       [{'s': 'MiniC', 'r': [('Cada grupo: 0–255 · 192.168.x.x es red local',
                              None)]},
        {'s': 'MiniC', 'r': [('IPv6: 2001:db8::24 (mucho más larga)', None)]}])
s.animate_since(mks, 'wipe-left', 360, 420, step=25)

callout_ensenanza(
    s, y + 4.0,
    'PDI, proyector y portátiles comparten red: la IP lo explica.',
    'no publiques IPs ni capturas de la red del centro.')
s.footer(PIE, '10')
s.notes('Qué decir: cada dispositivo conectado tiene una IP. IPv4 son cuatro '
        'números de 0 a 255 separados por puntos; IPv6 es mucho más larga y '
        'resuelve la falta de direcciones.\n'
        'El DNS es la guía de teléfonos de Internet: traduce un nombre fácil de '
        'recordar a la IP del servidor. Sin DNS habría que escribir números.\n'
        'En el aula, el router reparte IP privadas (192.168.x.x). Saber esto '
        'ayuda a diagnosticar «no hay internet» y a proteger la privacidad: no '
        'se publican IPs ni capturas de la red del centro.')

# ---------- 11 · NAVEGADORES ----------
s = Slide(d, 'Navegadores')
y = head(s, 'CONCEPTO 9 DE 9 · NAVEGADORES', 'Navegadores: la ventana a la web',
         'El programa que pide la página, la interpreta y la muestra.')
animar_cabecera(s)
y = bloque_significado(
    s, y, 'navegador',
    'Aplicación que da acceso a la Web: pide los recursos al servidor, '
    'interpreta HTML y CSS y ejecuta JavaScript.',
    'La misma página se ve casi igual en cualquier navegador.',
    'Violet', 'fade', foto='navegadores_web.webp')

mks = s.mark()
panel(s, 2.0, y, 14.4, 4.35, 'Partes de un navegador', 'Violet')


def _contenido_mock(s, x, yy, w, h):
    s.rect('CallIndigo', x, yy, w, 0.32, desc='')
    s.text(x + 0.2, yy, w - 0.4, 0.32,
           [{'s': 'MiniBody', 'r': [('<h1>  UD 4 · Internet', None)]}],
           anchor='frMid')
    s.text(x, yy + 0.34, w * 0.62, 0.4,
           [{'s': 'MiniBody', 'r': [('La web como recurso didáctico', None)]}])
    s.rect('CallAmber', x + w * 0.66, yy + 0.34, w * 0.34, 0.4, desc='')
    s.text(x + w * 0.67, yy + 0.34, w * 0.32, 0.4,
           [{'s': 'MiniC', 'r': [('imagen', None)]}], anchor='frMid')


mock_ventana(s, 2.45, y + 1.0, 13.5, 2.05, 'https://www.cefi.es/cursos/mf1443/',
             'Violet', _contenido_mock)
s.text(2.45, y + 3.08, 13.5, 1.2,
       [{'s': 'MiniLbl', 'r': [('Pestañas · barra de direcciones · candado '
                                  'HTTPS.', None)]},
        {'s': 'MiniLbl', 'r': [('Atrás, recargar y contenido HTML + CSS + JS.',
                                  None)]}])
s.animate_since(mks, 'fade', 360, 420, step=25)

mkc = s.mark()
panel(s, 16.8, y, 15.0, 4.35, 'Cuota mundial · StatCounter nov. 2026', 'Violet')
barchart(s, 17.35, y + 1.0, 13.9, 2.45,
         [('Chrome', 69.6, 'Indigo'), ('Safari', 16.2, 'Teal'),
          ('Edge', 5.0, 'Magenta'), ('Firefox', 2.5, 'Amber'),
          ('Otros', 6.7, 'Violet')],
         vmax=75, fmt='%.1f %%', gap=0.55)
s.text(17.35, y + 3.62, 13.9, 0.5,
       [{'s': 'MiniC', 'r': [('Fuente: StatCounter Global Stats · nov. 2026',
                              None)]}])
s.animate_since(mkc, 'wipe-up', 520, 420, step=30)

callout_ensenanza(
    s, y + 4.55,
    'elige un navegador común y actualizado y pruébalo.')
s.footer(PIE, '11')
s.notes('Qué decir: el navegador es el cliente de la Web. Pide los recursos, '
        'interpreta HTML y CSS, ejecuta JavaScript y pinta la página.\n'
        'La gráfica es la cuota mundial de StatCounter en noviembre de 2026: '
        'Chrome domina con diferencia, pero el alumnado puede usar Safari, Edge '
        'o Firefox. Por eso conviene probar el recurso en más de uno.\n'
        'En la enseñanza: un navegador actualizado, zoom y lector de pantalla '
        'resuelven buena parte de la accesibilidad; el modo privado sirve para '
        'probar sin sesiones abiertas.')

# ---------- 12 · ESQUEMA GENERAL ----------
s = Slide(d, 'Esquema')
y = head(s, 'ESQUEMA GENERAL', 'Cómo encaja todo cuando navegas',
         'Seis pasos: de la URL a la IP, petición HTTPS y página pintada.')
animar_cabecera(s)
PASOS = [
    ('1', 'url', 'Indigo', 'URL', 'Escribes https://www.cefi.es/cursos/'),
    ('2', 'ip', 'Amber', 'DNS e IP', 'El nombre se traduce en la IP del servidor.'),
    ('3', 'http', 'Teal', 'HTTP / HTTPS', 'El navegador pide el recurso con GET cifrado.'),
    ('4', 'servidor', 'Sky', 'Servidor web', 'Busca el archivo o lo genera con datos.'),
    ('5', 'html', 'Violet', 'HTML + CSS + JS', 'El servidor devuelve la página y sus recursos.'),
    ('6', 'navegador', 'Magenta', 'Navegador y WWW', 'Pinta la página; los enlaces llevan a otra.'),
]
mk = s.mark()
for i, (n, ic, col, ti, clue) in enumerate(PASOS):
    cx = 2.0 + (i % 3) * 10.05
    cy = y + (i // 3) * 3.25
    soft_box(s, cx, cy, 9.65, 2.9, col)
    dot(s, cx + 0.62, cy + 0.62, 0.42, col, n)
    iconimg(s, cx + 8.35, cy + 0.24, 1.05, ic)
    s.text(cx + 1.25, cy + 0.34, 6.9, 0.55,
           [{'s': 'MiniTitle', 'r': [(ti, None)]}])
    s.text(cx + 0.35, cy + 1.3, 9.0, 1.4,
           [{'s': 'MiniLbl', 'r': [(clue, None)]}])
s.animate_since(mk, 'fade-up', 360, 420, step=25)

mc = s.mark()
callout(s, y + 6.85, 'warn',
        [{'s': 'BodySG', 'r': [('Cuándo falla: ', 'NoG'),
                               ('DNS caído, 404 (no existe), 500 (error del '
                                'servidor) o certificado caducado (HTTPS).',
                                None)]}])
s.animate_since(mc, 'fade', 950, 500, step=55)
s.footer(PIE, '12')
s.notes('Qué decir: esta lámina es el resumen de todo el bloque. Cuando '
        'escribes una dirección pasan seis cosas: se usa una URL, el DNS la '
        'traduce a una IP, el navegador pide el recurso con HTTP o HTTPS, el '
        'servidor busca o genera el contenido, devuelve HTML, CSS y JavaScript '
        'y el navegador pinta la página que se enlaza con el resto de la WWW.\n'
        'Si algo falla, el error lo dice: 404 es que no existe; 500, error del '
        'servidor; un certificado caducado es un problema de HTTPS.')

# ---------- 13 · USO DIDÁCTICO Y CIERRE ----------
s = Slide(d, 'Cierre')
pastel_bg(s, PASTEL_CIERRE)
y = head(s, 'USO DIDÁCTICO · CIERRE', 'Del concepto al aula',
         'Antes de llevar la web al aula: comprobar, curar y citar.')
animar_cabecera(s)
FASES = [
    ('1', 'Teal', 'Antes', 'Comprueba HTTPS, autoría, licencia y accesibilidad.'),
    ('2', 'Indigo', 'Durante', 'Convierte el contenido en tarea: caza del tesoro o cuestionario.'),
    ('3', 'Magenta', 'Después', 'Recoge evidencia, cita con TASL y revisa los enlaces.'),
]
mk = s.mark()
for i, (n, col, ti, clue) in enumerate(FASES):
    cx = 2.0 + i * 10.05
    soft_box(s, cx, y, 9.65, 2.9, col)
    dot(s, cx + 0.62, cy := y + 0.62, 0.42, col, n)
    s.text(cx + 1.25, y + 0.36, 8.0, 0.55,
           [{'s': 'MiniTitle', 'r': [(ti, None)]}])
    s.text(cx + 0.35, y + 1.25, 9.0, 1.45,
           [{'s': 'MiniLbl', 'r': [(clue, None)]}])
s.animate_since(mk, 'fade-up', 350, 420, step=25)

mc = s.mark()
b2 = callout(s, y + 3.2, 'ok',
             [{'s': 'BodySG', 'r': [('Actividad: ', 'TealSpanG'),
                                    ('en grupos de 2–3, elegid un concepto, '
                                     'completad su ficha (significado · uso · '
                                     'esquema · aplicación en el aula) y '
                                     'presentadla en dos minutos.', None)]}])
s.animate_since(mc, 'fade', 800, 450, step=50)

mkl = s.mark()
rows = [
    [('MDN (español): ', None), ('HTTP', 'LinkG', U_MDN + 'Web/HTTP'),
     (' · ', None), ('URL', 'LinkG', U_URL),
     (' · ', None), ('HTML', 'LinkG', U_MDN + 'Web/HTML'),
     (' · ', None), ('CSS', 'LinkG', U_MDN + 'Web/CSS'),
     (' · ', None), ('JavaScript', 'LinkG', U_MDN + 'Web/JavaScript')],
    [('MDN (español): ', None), ('Internet', 'LinkG', U_INT),
     (' · ', None), ('servidor web', 'LinkG', U_SRV),
     (' · ', None), ('dominio y DNS', 'LinkG', U_DOM),
     (' · ', None), ('navegador', 'LinkG', U_NAV)],
    [('RFC 9110 · HTTP Semantics', 'LinkInk', U_RFC), ('  ·  ', None),
     ('StatCounter: cuota de navegadores (nov. 2026)', 'LinkInk', U_STAT)],
]
linklist(s, b2 + 0.25, rows)
s.animate_since(mkl, 'fade', 1100, 450, step=45)
s.footer(PIE, '13')
s.notes('Qué decir: el cierre convierte los nueve conceptos en método de '
        'trabajo. Antes de llevar un recurso web al aula hay que comprobar '
        'HTTPS, autoría, licencia y accesibilidad; durante, convertirlo en '
        'tarea; después, recoger evidencia, citar con TASL y revisar enlaces.\n'
        'La actividad es breve: cada grupo elige un concepto, completa su ficha '
        'y la presenta en dos minutos con un ejemplo real de aula.\n'
        'Las fuentes están enlazadas: MDN Web Docs en español, el RFC 9110 de '
        'HTTP y StatCounter para la cuota de navegadores.')

# ---------- 14 · EL PROCESO DE ENSEÑANZA-APRENDIZAJE ----------
s = Slide(d, 'Proceso')
y = head(s, 'EL PROCESO DE ENSEÑANZA-APRENDIZAJE',
         'Internet en el aula: ventajas y límites',
         'Qué aporta cada concepto al proceso y qué conviene vigilar.')
animar_cabecera(s)

mk = s.mark()
panel(s, 2.0, y, 17.6, 7.2, 'Ventajas para aprender', 'Teal')
VENTAJAS = [
    ('lupa', 'Indigo', 'Acceso inmediato',
     'Información y recursos variados al instante.'),
    ('bombilla', 'Amber', 'Motivación',
     'Multimedia, interactividad y feedback rápido.'),
    ('aula', 'Violet', 'Atención a la diversidad',
     'Distintos formatos, ritmos y niveles (DUA).'),
    ('red', 'Teal', 'Colaboración',
     'Wikis, foros y documentos compartidos.'),
    ('grafica', 'Sky', 'Actualización',
     'Fuentes al día y conexión con el entorno real.'),
    ('check', 'Magenta', 'Ubicuidad',
     'En cualquier momento y lugar; menos papel.'),
]
for i, (ic, col, ti, bo) in enumerate(VENTAJAS):
    cx = 2.4 + (i % 2) * 8.6
    cy = y + 1.05 + (i // 2) * 2.05
    soft_box(s, cx, cy, 8.25, 1.85, col)
    iconimg(s, cx + 0.2, cy + 0.45, 0.95, ic)
    s.text(cx + 1.28, cy + 0.2, 6.8, 0.55,
           [{'s': 'MiniTitle', 'r': [(ti, None)]}])
    s.text(cx + 1.28, cy + 0.78, 6.8, 1.0,
           [{'s': 'MiniBody', 'r': [(bo, None)]}])
panel(s, 20.0, y, 11.8, 7.2, 'Límites y cómo controlarlos', 'Amber')
LIMITES = [
    ('Brecha digital', 'Plan B sin conexión: materiales descargados.'),
    ('Infoxicación y bulos', 'Curar fuentes fiables, verificar y citar (TASL).'),
    ('Distracción y sobrecarga', 'Una tarea por recurso, tiempo acotado y guion.'),
    ('Privacidad y licencias', 'HTTPS, permisos, datos mínimos y licencias.'),
]
for i, (ti, bo) in enumerate(LIMITES):
    cy = y + 1.05 + i * 1.47
    soft_box(s, 20.3, cy, 11.2, 1.35, 'Amber')
    s.text(20.55, cy + 0.16, 10.7, 0.55,
           [{'s': 'MiniTitle', 'r': [(ti, None)]}])
    s.text(20.55, cy + 0.72, 10.7, 0.5,
           [{'s': 'MiniCardB', 'r': [(bo, None)]}])
s.animate_since(mk, 'fade-up', 360, 420, step=20)

mc = s.mark()
callout(s, y + 7.45, 'info',
        [{'s': 'BodySG', 'r': [('En el proceso: ', 'AccentSpanG'),
                               ('planificar (elegir y diseñar) → aplicar '
                                '(fuente, medio y entorno) → evaluar '
                                '(cuestionarios, evidencias y feedback).',
                                None)]}])
s.animate_since(mc, 'fade', 950, 500, step=55)
s.footer(PIE, '14')
s.notes('Qué decir: esta lámina relaciona todos los conceptos con el proceso '
        'de enseñanza-aprendizaje. Las ventajas son seis: acceso inmediato, '
        'motivación, atención a la diversidad, colaboración, actualización y '
        'ubicuidad.\n'
        'Pero la web no es neutra: hay brecha digital, infoxicación y bulos, '
        'distracción y sobrecarga, y riesgos de privacidad y licencias. Cada '
        'límite tiene su medida: plan B sin conexión, curación de fuentes, una '
        'tarea por recurso con tiempo acotado, HTTPS, permisos y TASL.\n'
        'En el proceso se usa para planificar (elegir y diseñar), aplicar '
        '(como fuente, medio y entorno) y evaluar (cuestionarios, evidencias y '
        'feedback inmediato).')

# ---------- 15 · GRACIAS ----------
s = Slide(d, 'Gracias')
pastel_bg(s, PASTEL_CIERRE)
mk = s.mark()
s.text(2.3, 3.1, 29.3, 1.9,
       [{'s': 'TitleXL2', 'r': [('Gracias', None)]}], name='titulo')
s.animate_since(mk, 'fade-up', 120, 650)
mk = s.mark()
s.text(2.3, 5.15, 29.3, 1.3,
       [{'s': 'TitleG', 'r': [('Antonio Jesús y Jacob', None)]}],
       name='subtitulo')
s.animate_since(mk, 'fade-up', 300, 550)
mk = s.mark()
s.text(2.3, 6.55, 18.4, 2.7,
       [{'s': 'SubG', 'r': [('Actividad de la UD 4 · MF1443_3 · Utilización de '
                             'la web como recurso didáctico: investigar, '
                             'comprobar y compartir.', None)]}])
s.animate_since(mk, 'fade-up', 480, 500)
mk = s.mark()
chips(s, 2.3, 9.85, [('MF1443_3', 'BtnIndigo'), ('UD 4 · INTERNET', 'BtnTeal'),
                    ('SSCE0110', 'BtnMagenta'), ('GRACIAS', 'BtnAmber')])
s.animate_since(mk, 'fade-up', 660, 450, step=55)
mk = s.mark()
ICONOS_GRACIAS = [('www', 'WWW', 21.7, 6.5), ('http', 'HTTP', 24.7, 6.5),
                  ('url', 'URL', 27.7, 6.5), ('html', 'HTML', 21.7, 9.0),
                  ('css', 'CSS', 24.7, 9.0), ('javascript', 'JS', 27.7, 9.0),
                  ('servidor', 'SERVIDOR', 21.7, 11.5), ('ip', 'IP', 24.7, 11.5),
                  ('navegador', 'NAVEGADOR', 27.7, 11.5)]
for clave, etiqueta, gx, gy in ICONOS_GRACIAS:
    blob(s, 'PastelMint' if clave in ('www', 'html', 'servidor') else
         ('PastelRose' if clave in ('http', 'css', 'ip') else 'PastelSun'),
         gx + 0.72, gy + 0.72, 1.05, 1.05)
    icon_label(s, gx, gy, 1.45, clave, etiqueta, label_w=3.4)
s.animate_since(mk, 'fade-up', 820, 420, step=45)
mk = s.mark()
s.text(2.3, 11.15, 17.6, 3.4,
       [{'s': 'BodyG', 'r': [('Gracias por vuestra atención.', 'BlueSpanG')]},
        {'s': 'SubG', 'r': [('Ahora toca llevarlo al aula: elegir un concepto, '
                             'comprobarlo, convertirlo en tarea y citar bien '
                             'la fuente.', None)]}])
s.animate_since(mk, 'fade-up', 1000, 500, step=50)
s.footer(PIE, '15')
s.notes('Qué decir: cerramos la actividad de la UD 4 dando las gracias al '
        'grupo. Recordad que la web es un recurso, no un fin: antes de llevarla '
        'al aula hay que comprobar, curar y citar.\n'
        'Autores de la presentación: Antonio Jesús y Jacob.')

d.save(os.path.join(BASE, 'presentacion_MF1443_3_UD4.fodp'))
d.save_alt(os.path.join(BASE, 'presentacion_MF1443_3_UD4.alt.json'))
d.save_anim(os.path.join(BASE, 'presentacion_MF1443_3_UD4.anim.json'))
print('OK · %d láminas · fodp + alt + anim en %s' % (Slide.n, BASE))












