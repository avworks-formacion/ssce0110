"""Iconos pastel de la actividad «Internet: conceptos asociados» (UD 4 · MF1443_3).

Dibuja con Pillow, sin depender de fuentes de iconos ni de internet, un PNG de
512 × 512 por concepto: cuadrado redondeado pastel con el pictograma en tinta
violeta oscura. Se dibuja a 3× y se reduce con LANCZOS para que los bordes
queden suaves en proyección.

Cada icono se usa en el deck (`theme_internet.iconimg`) y su versión SVG vive
en el HTML, con la misma silueta y los mismos colores.

Uso:
    python3 iconos_internet.py              # regenera la carpeta de iconos
    from iconos_internet import generar, ruta, ALT
"""
import os
import sys

from PIL import Image, ImageDraw

BASE = os.path.dirname(os.path.abspath(__file__))
DESTINO = os.path.join(BASE, 'presentacion_MF1443_3_UD4_iconos')
LADO = 512
ESCALA = 3
TINTA = '#2A2350'

# color pastel del cuadro · texto alternativo para el .alt.json
ICONOS = {
    'www':       ('#BFE0FF', 'Icono de WWW: un globo terráqueo'),
    'http':      ('#B8EEDD', 'Icono de HTTP y HTTPS: un candado'),
    'url':       ('#FFCDDF', 'Icono de URL: dos eslabones de cadena'),
    'html':      ('#FFE2A8', 'Icono de HTML: las etiquetas de apertura y cierre'),
    'css':       ('#DAD0FF', 'Icono de CSS: una paleta de pintor'),
    'javascript': ('#FFE7A6', 'Icono de JavaScript: un rayo'),
    'servidor':  ('#C4EAFB', 'Icono de servidores web: dos cajas apiladas'),
    'ip':        ('#FFD2C4', 'Icono de IP: una red de nodos conectados'),
    'navegador': ('#E0D4FF', 'Icono de navegador: una ventana con su barra'),
    'lupa':      ('#D8F0FF', 'Icono de investigación: una lupa'),
    'aula':      ('#D6F0E2', 'Icono de aula: un libro abierto'),
    'mapa':      ('#FFE6C7', 'Icono de esquema: un mapa con su ruta'),
    'bombilla':  ('#FFF0B8', 'Icono de idea: una bombilla'),
    'check':     ('#CDEFD9', 'Icono de comprobación: un visto bueno'),
    'grafica':   ('#D9E4FF', 'Icono de gráfica: tres barras'),
    'red':       ('#D8EFFA', 'Icono de red: un nodo central con cuatro conexiones'),
    'datos':     ('#E6E0FF', 'Icono de base de datos: un cilindro apilado'),
}


def _p(v):
    return int(round(v * ESCALA))


def _lienzo(color):
    img = Image.new('RGBA', (LADO * ESCALA, LADO * ESCALA), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([_p(6), _p(6), _p(LADO - 6), _p(LADO - 6)],
                        radius=_p(118), fill=color)
    return img, d


def _linea(d, puntos, w=26):
    pts = [(_p(x), _p(y)) for x, y in puntos]
    d.line(pts, fill=TINTA, width=_p(w), joint='curve')
    r = w / 2.0
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x - _p(r), y - _p(r), x + _p(r), y + _p(r)], fill=TINTA)


def _circulo(d, cx, cy, r, w=24, relleno=False):
    caja = [_p(cx - r), _p(cy - r), _p(cx + r), _p(cy + r)]
    if relleno:
        d.ellipse(caja, fill=TINTA)
    else:
        d.ellipse(caja, outline=TINTA, width=_p(w))


def _rect_redondo(d, x0, y0, x1, y1, r=30, w=24, relleno=False):
    caja = [_p(x0), _p(y0), _p(x1), _p(y1)]
    if relleno:
        d.rounded_rectangle(caja, radius=_p(r), fill=TINTA)
    else:
        d.rounded_rectangle(caja, radius=_p(r), outline=TINTA, width=_p(w))


def _giro(layer, angulo):
    return layer.rotate(angulo, resample=Image.BICUBIC, center=(_p(256), _p(256)))


def _www(d, img):
    _circulo(d, 256, 256, 156, 24)
    d.ellipse([_p(256 - 72), _p(100), _p(256 + 72), _p(412)], outline=TINTA,
              width=_p(22))
    _linea(d, [(100, 256), (412, 256)], 20)
    _linea(d, [(126, 190), (386, 190)], 18)
    _linea(d, [(126, 322), (386, 322)], 18)


def _http(d, img):
    _rect_redondo(d, 136, 224, 376, 420, 42, 26)
    d.arc([_p(178), _p(92), _p(334), _p(272)], 180, 360, fill=TINTA,
          width=_p(26))
    _linea(d, [(178, 178), (178, 248)], 26)
    _linea(d, [(334, 178), (334, 248)], 26)
    _circulo(d, 256, 310, 20, relleno=True)
    _linea(d, [(256, 322), (256, 370)], 20)


def _url(d, img):
    for dx, dy in ((-58, 58), (58, -58)):
        capa = Image.new('RGBA', img.size, (0, 0, 0, 0))
        dd = ImageDraw.Draw(capa)
        dd.rounded_rectangle([_p(256 - 108 + dx), _p(256 - 52 + dy),
                              _p(256 + 108 + dx), _p(256 + 52 + dy)],
                             radius=_p(52), outline=TINTA, width=_p(24))
        img.alpha_composite(_giro(capa, 45))


def _html(d, img):
    _linea(d, [(206, 146), (96, 256), (206, 366)], 28)
    _linea(d, [(306, 146), (416, 256), (306, 366)], 28)
    _linea(d, [(292, 122), (220, 390)], 24)


def _css(d, img):
    d.ellipse([_p(92), _p(112), _p(420), _p(400)], outline=TINTA, width=_p(24))
    d.ellipse([_p(176), _p(270), _p(246), _p(340)], outline=TINTA,
              width=_p(22))
    _circulo(d, 186, 206, 18, relleno=True)
    _circulo(d, 262, 172, 18, relleno=True)
    _circulo(d, 336, 208, 18, relleno=True)


def _javascript(d, img):
    d.polygon([(_p(300), _p(74)), (_p(158), _p(292)), (_p(246), _p(292)),
               (_p(212), _p(440)), (_p(362), _p(214)), (_p(272), _p(214))],
              fill=TINTA)


def _servidor(d, img):
    _rect_redondo(d, 124, 118, 388, 232, 30, 24)
    _rect_redondo(d, 124, 280, 388, 394, 30, 24)
    for y in (175, 337):
        _circulo(d, 176, y, 12, relleno=True)
        _circulo(d, 218, y, 12, relleno=True)
        _linea(d, [(300, y), (348, y)], 18)


def _ip(d, img):
    _circulo(d, 256, 256, 44, 24)
    for x, y in ((150, 150), (362, 150), (362, 362), (150, 362)):
        _linea(d, [(256, 256), (x, y)], 18)
        _circulo(d, x, y, 24, relleno=True)


def _navegador(d, img):
    _rect_redondo(d, 78, 106, 434, 406, 36, 24)
    _linea(d, [(82, 182), (430, 182)], 20)
    for x in (130, 168, 206):
        _circulo(d, x, 146, 11, relleno=True)
    _rect_redondo(d, 240, 132, 396, 164, 16, 14)
    _linea(d, [(130, 248), (382, 248)], 20)
    _linea(d, [(130, 304), (330, 304)], 20)
    _rect_redondo(d, 130, 334, 198, 366, 12, 12)


def _lupa(d, img):
    _circulo(d, 224, 224, 118, 26)
    _linea(d, [(314, 314), (418, 418)], 38)


def _aula(d, img):
    _linea(d, [(256, 152), (104, 184), (104, 392), (256, 360), (256, 152)], 22)
    _linea(d, [(256, 152), (408, 184), (408, 392), (256, 360)], 22)
    _linea(d, [(152, 236), (226, 220)], 16)
    _linea(d, [(286, 220), (360, 236)], 16)


def _mapa(d, img):
    _linea(d, [(126, 372), (230, 268), (300, 316), (394, 148)], 20)
    _circulo(d, 126, 372, 22, relleno=True)
    _circulo(d, 394, 148, 22, relleno=True)
    _circulo(d, 256, 294, 16, relleno=True)


def _bombilla(d, img):
    _circulo(d, 256, 208, 98, 24)
    _rect_redondo(d, 210, 300, 302, 356, 16, 22)
    _linea(d, [(232, 386), (280, 386)], 20)
    _linea(d, [(242, 414), (270, 414)], 18)
    for x0, y0, x1, y1 in ((256, 56, 256, 86), (126, 104, 150, 128),
                           (386, 104, 362, 128), (96, 218, 126, 218),
                           (416, 218, 386, 218)):
        _linea(d, [(x0, y0), (x1, y1)], 18)


def _check(d, img):
    _circulo(d, 256, 256, 162, 26)
    _linea(d, [(160, 262), (230, 332), (356, 186)], 32)


def _grafica(d, img):
    _linea(d, [(104, 398), (408, 398)], 22)
    for x0, x1, y0 in ((132, 192, 280), (222, 282, 208), (312, 372, 132)):
        _rect_redondo(d, x0, y0, x1, 398, 14, relleno=True)


def _red(d, img):
    for x, y in ((256, 116), (396, 256), (256, 396), (116, 256)):
        _linea(d, [(256, 256), (x, y)], 18)
    _circulo(d, 256, 256, 36, relleno=True)
    for x, y in ((256, 116), (396, 256), (256, 396), (116, 256)):
        _circulo(d, x, y, 30, 22)


def _datos(d, img):
    d.ellipse([_p(132), _p(106), _p(380), _p(210)], outline=TINTA,
              width=_p(24))
    _linea(d, [(132, 158), (132, 340)], 24)
    _linea(d, [(380, 158), (380, 340)], 24)
    d.arc([_p(132), _p(224), _p(380), _p(330)], 0, 180, fill=TINTA,
          width=_p(22))
    d.arc([_p(132), _p(300), _p(380), _p(406)], 0, 180, fill=TINTA,
          width=_p(22))


DIBUJOS = {
    'www': _www, 'http': _http, 'url': _url, 'html': _html, 'css': _css,
    'javascript': _javascript, 'servidor': _servidor, 'ip': _ip,
    'navegador': _navegador, 'lupa': _lupa, 'aula': _aula, 'mapa': _mapa,
    'bombilla': _bombilla, 'check': _check, 'grafica': _grafica, 'red': _red,
    'datos': _datos,
}


def generar(destino=DESTINO):
    """Dibuja todos los iconos en `destino` y devuelve el número creado."""
    os.makedirs(destino, exist_ok=True)
    for clave in ICONOS:
        color = ICONOS[clave][0]
        img, d = _lienzo(color)
        DIBUJOS[clave](d, img)
        final = img.resize((LADO, LADO), Image.LANCZOS)
        final.save(os.path.join(destino, clave + '.png'))
    return len(ICONOS)


def ruta(clave, destino=DESTINO):
    return os.path.join(destino, clave + '.png')


ALT = {clave: datos[1] for clave, datos in ICONOS.items()}

if __name__ == '__main__':
    destino = sys.argv[1] if len(sys.argv) > 1 else DESTINO
    print('iconos generados:', generar(destino), '→', destino)

