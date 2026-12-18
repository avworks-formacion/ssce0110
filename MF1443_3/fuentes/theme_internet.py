"""Tema pastel «happy friendly» para la actividad de la UD 4 (MF1443_3).

Extiende `theme_ejercicio.py` / `theme_canva.py` con la paleta pastel de la
presentación «Internet: conceptos asociados»: fondos crema, tarjetas blancas
redondeadas con barra de color, iconos PNG propios (`iconos_internet.py`),
barras suaves y cajas para esquemas. Mantiene la escala del deck-guía
(título 40 pt, cuerpo 20 pt) y los mismos nombres de estilo para no romper
las piezas heredadas.

Paleta (un color = un concepto):
    azul   (Indigo)  → WWW / red
    verde  (Teal)    → correcto / servidor
    rosa   (Magenta) → URL / navegador
    ámbar  (Amber)   → HTML / atención
    violeta(Violet)  → CSS / JavaScript
    cielo  (Sky)     → HTTP / IP

Uso:
    from theme_internet import build, head, iconimg, icon_card, callout
"""
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

import theme_ejercicio as ej  # noqa: E402
from deck import q  # noqa: E402
from theme_aula import check_space, PAD_LIMIT, _width  # noqa: E402
from theme_canva import (  # noqa: E402
    block_h, WHITE, TITLE_INSET, BODY_INSET, head, card, cards, numcards,
    callout, chip, chips, tile, linklist, footer_dark,
)
from theme_ejercicio import (  # noqa: E402  (se reexportan para el generador)
    barchart, stackbar, keycaps, ok_item, bad_item, pro_item, con_item,
    checkcard, color_key,
)
from iconos_internet import ruta as icono_ruta, ALT as ICONO_ALT  # noqa: E402

# ---------- paleta pastel ----------
INK = '#2A2350'
GREY = '#5C5677'
LINE = '#E9E1F4'
PAPER = '#FFFBF6'

AZUL = '#3B6FD6'     # blanco encima: 4,7:1
VERDE = '#0F7A64'    # blanco encima: 5,3:1
ROSA = '#C23B6E'     # blanco encima: 5,1:1
AMBAR = '#A46400'    # blanco encima: 4,8:1
VIOLETA = '#5B45B8'  # blanco encima: 7,0:1
CIELO = '#2170B8'    # blanco encima: 5,1:1

FUERTE = {'Indigo': AZUL, 'Teal': VERDE, 'Magenta': ROSA, 'Amber': AMBAR,
          'Violet': VIOLETA, 'Sky': CIELO}
SOFT = {'Indigo': '#E4F1FD', 'Teal': '#E1F6EE', 'Magenta': '#FFE6EE',
        'Amber': '#FFF3D2', 'Violet': '#EDE8FC', 'Sky': '#E2F4FA'}
PASTEL = {'Sun': '#FFE2AA', 'Rose': '#FFD9E9', 'Mint': '#D8F3EC',
          'SkyB': '#D6ECFF', 'Lav': '#E7E0FF', 'Peach': '#FFDCCB'}

# partes de una URL: color + nombre legible
URL_PARTES = ('Indigo', 'Teal', 'Amber', 'Magenta')


def build():
    """Devuelve un `Deck` con la paleta pastel y los estilos de la UD 4."""
    d = ej.build()

    # --- repintar la paleta heredada ---
    for key, col in FUERTE.items():
        for prefix in ('Btn', 'Bar', 'Pill'):
            name = prefix + key
            if name in d.graphic_styles:
                ej._paint(d, name, col)
        if 'Call' + key in d.graphic_styles:
            ej._paint(d, 'Call' + key, SOFT[key])
    # estilos que no traía el tema anterior: violeta y cielo completos
    for key in ('Violet', 'Sky'):
        d.graphic('Btn' + key, fill=FUERTE[key], radius='0.4cm')
        d.graphic('Bar' + key, fill=FUERTE[key])
        d.graphic('Pill' + key, fill=FUERTE[key])
        d.graphic('Call' + key, fill=SOFT[key], radius='0.35cm')
    # gráfica compacta: valores y etiquetas más pequeños para que la barra se vea
    for nombre, tam in (('ChartVal', 13), ('ChartLbl', 12)):
        tp = d.para_styles[nombre].find(q('style', 'text-properties'))
        tp.set(q('fo', 'font-size'), '%dpt' % tam)
    ej._paint(d, 'Dark', INK)
    ej._paint(d, 'Accent', AZUL)
    ej._paint(d, 'Accent2', VERDE)
    ej._paint(d, 'CellBgHead', INK)
    ej._paint(d, 'CellBgAlt', '#FBF7FF')
    ej._paint(d, 'CardBg', '#FBF7FF')
    ej._paint(d, 'Track', '#E7DFF2')
    ej._paint(d, 'MarkLine', AMBAR)
    for name in ('RoundW', 'CardW', 'CellBgW'):
        if name in d.graphic_styles:
            ej._edge(d, name, LINE)
    if 'Panel' in d.graphic_styles:
        ej._paint(d, 'Panel', '#FBF7FF')
        ej._edge(d, 'Panel', LINE)

    for name in ('SubG', 'CardBodyG', 'SmallG', 'FooterG', 'ChartLbl',
                 'KeyLbl', 'MenuG', 'IconLbl', 'MiniLbl'):
        if name in d.para_styles:
            ej._ink(d, name, GREY)
    for name in ('CardTitleG', 'BodyG', 'BodySG', 'TitleP', 'ChartVal',
                 'Legend', 'PillMini', 'TitleG'):
        if name in d.para_styles:
            ej._ink(d, name, INK)
    for name, col in (('AccentSpanG', AZUL), ('TealSpanG', VERDE),
                      ('LinkG', AZUL), ('OkG', VERDE), ('NoG', ROSA),
                      ('ArrG', AZUL), ('ChipTextD', INK)):
        if name in d.text_styles:
            ej._ink(d, name, col)

    # --- formas propias: círculos, cajas suaves y manchas pastel ---
    for key, col in FUERTE.items():
        d.graphic('Dot' + key, fill=col)
        d.graphic('DotSoft' + key, fill=SOFT[key])
    for name, col in PASTEL.items():
        d.graphic('Pastel' + name, fill=col)
    if 'CodeBg' in d.graphic_styles:
        ej._paint(d, 'CodeBg', INK)
    else:
        d.graphic('CodeBg', fill=INK, radius='0.4cm')
    d.graphic('WhiteFlat', fill='#FFFFFF', radius='0.35cm')

    # --- párrafos propios ---
    d.para('TitleXL', 46, INK, bold=True, after=0.05, line=100)
    d.para('TitleXL2', 46, AZUL, bold=True, after=0.05, line=100)
    d.para('IconLbl', 13, INK, bold=True, after=0, align='center')
    d.para('MiniLbl', 14, GREY, after=0.05, line=112)
    d.para('TagSm', 15, INK, bold=True, after=0, align='center')
    d.para('TagWh', 15, WHITE, bold=True, after=0, align='center')
    d.para('BigNumI', 30, INK, bold=True, after=0, align='center')
    d.para('StepNum', 22, WHITE, bold=True, after=0, align='center')
    d.para('Arrow', 26, VERDE, bold=True, after=0, align='center')
    d.para('ArrowDown', 24, VERDE, bold=True, after=0, align='center')
    d.para('UrlPart', 18, WHITE, bold=True, after=0, align='center')
    d.para('UrlCode', 22, WHITE, bold=True, after=0, align='center')
    d.para('CodeSm', 15, '#EFEAFF', after=0.06, line=118)
    d.para('CodeT', 15, WHITE, bold=True, after=0.08)
    d.para('MiniTitle', 16, INK, bold=True, after=0.02, line=108)
    d.para('MiniCardT', 11, INK, bold=True, after=0.02, line=105)
    d.para('MiniCardB', 10.5, GREY, after=0, line=105)
    d.para('PanelTitle', 19, INK, bold=True, after=0, line=105)
    d.para('MiniBody', 13.5, GREY, after=0, line=108)
    d.para('MiniC', 14, GREY, after=0.02, align='center', line=112)
    d.para('MiniCB', 14, INK, bold=True, after=0.02, align='center', line=112)
    d.para('NoteT', 13, GREY, after=0, italic=True)
    d.para('QuoteX', 24, INK, bold=True, after=0, align='center', line=112)
    d.para('CardTitleS', 22, INK, bold=True, after=0.05, line=110)
    d.para('CardBodyS', 18, GREY, after=0.08, line=115)
    d.tstyle('LinkInk', 18, AZUL, bold=True, underline=True)
    d.tstyle('BoldInk', 20, INK, bold=True)
    d.tstyle('BoldInkSm', 18, INK, bold=True)
    d.tstyle('BlueSpanG', 20, AZUL, bold=True)
    d.tstyle('VioletSpanG', 20, VIOLETA, bold=True)
    return d


# ---------- fondos pastel ----------
PASTEL_PORTADA = (
    ('PastelSun', 29.4, 1.0, 7.6, 3.2, 'mancha-sol'),
    ('PastelRose', 25.6, 17.9, 6.8, 3.5, 'mancha-rosa'),
    ('PastelMint', 1.0, 17.4, 6.0, 3.7, 'mancha-menta'),
    ('PastelSkyB', 16.8, 1.3, 4.0, 2.0, 'mancha-cielo'),
)
PASTEL_CIERRE = (
    ('PastelLav', 30.2, 15.8, 5.2, 3.2, 'mancha-lavanda'),
    ('PastelSun', 27.4, 1.9, 3.2, 2.0, 'mancha-sol'),
    ('PastelMint', 2.0, 2.2, 3.4, 2.2, 'mancha-menta'),
)


def blob(s, style, cx, cy, rx, ry=None, name=None):
    """Mancha pastel decorativa (elipse) centrada en (cx, cy) cm."""
    ry = rx if ry is None else ry
    return s.ellipse(style, cx - rx, cy - ry, 2 * rx, 2 * ry,
                     name=name, desc='')


def pastel_bg(s, spec=PASTEL_PORTADA):
    """Fondo claro de portada/cierre: manchas pastel + barra superior."""
    for style, cx, cy, rx, ry, name in spec:
        blob(s, style, cx, cy, rx, ry, name=name)
    s.rect('BarIndigo', 0, 0, 33.867, 0.3, name='barra-superior', desc='')


# ---------- iconos ----------
def iconimg(s, x, y, size, clave, desc=None, name=None):
    """Icono PNG pastel con su texto alternativo (o `desc=''` si es decorativo)."""
    alt = ICONO_ALT[clave] if desc is None else desc
    return s.image(icono_ruta(clave), x, y, size, size, name=name, desc=alt)


def icon_label(s, x, y, size, clave, label, label_w=None):
    """Icono con su nombre debajo, centrado bajo el icono."""
    iconimg(s, x, y, size, clave)
    w = label_w or (size + 1.0)
    s.text(x + size / 2.0 - w / 2.0, y + size + 0.1, w, 0.65,
           [{'s': 'IconLbl', 'r': [(label, None)]}])


# ---------- piezas de esquema ----------
def soft_box(s, x, y, w, h, color='Indigo', style=None):
    return s.rect(style or ('Call' + color), x, y, w, h, desc='')


def dot(s, cx, cy, r, color='Indigo', glyph=None, glyph_style='StepNum'):
    s.ellipse('Dot' + color, cx - r, cy - r, 2 * r, 2 * r, desc='')
    if glyph:
        s.text(cx - r, cy - r, 2 * r, 2 * r,
               [{'s': glyph_style, 'r': [(glyph, None)]}], anchor='frMid')


def arrow(s, x, y, w=1.2, h=0.9, glyph='→', glyph_style='Arrow'):
    return s.text(x, y, w, h, [{'s': glyph_style, 'r': [(glyph, None)]}],
                  anchor='frMid')


# ---------- tarjetas con icono ----------
def icon_card(s, x, y, w, title, body, icono, color='Indigo', h=None,
              body_style='CardBodyG', title_style='CardTitleG'):
    """Tarjeta blanca con su icono arriba, título y cuerpo medido."""
    isz = 1.35
    th = block_h(s, [{'s': title_style, 'r': [(title, None)]}], w - TITLE_INSET)
    bh = block_h(s, body, w - BODY_INSET)
    need = 0.26 + isz + 0.18 + th + 0.1 + bh + 0.28
    h = max(h or 0, need)
    s.rect('RoundW', x, y, w, h, desc='')
    s.rect('Pill' + color, x, y, 0.16, h, desc='')
    iconimg(s, x + 0.45, y + 0.26, isz, icono)
    ty = y + 0.26 + isz + 0.18
    s.text(x + 0.5, ty, w - 0.95, th + 0.12,
           [{'s': title_style, 'r': [(title, None)]}])
    s.text(x + 0.5, ty + th + 0.1, w - 1.0, h - (ty - y) - th - 0.34, body)
    return y + h


def _icon_need(s, w, ti, bo):
    isz = 1.35
    th = block_h(s, [{'s': 'CardTitleG', 'r': [(ti, None)]}], w - TITLE_INSET)
    bh = block_h(s, bo, w - BODY_INSET)
    return 0.26 + isz + 0.18 + th + 0.1 + bh + 0.28


def icon_cards(s, y, specs, x0=2.0, w=9.6, gap=0.5, h=None, limit=PAD_LIMIT):
    """Fila de tarjetas con icono; `specs` = (icono, color, título, cuerpo)."""
    h = max([h or 0] + [_icon_need(s, w, sp[2], sp[3]) for sp in specs])
    x = x0
    for ic, col, ti, bo in specs:
        icon_card(s, x, y, w, ti, bo, ic, col, h=h)
        x += w + gap
    return check_space(y + h, 'fila de iconos', limit)


def code_panel(s, x, y, w, lines, h=None, title=None, desc=None):
    """Panel oscuro con líneas de código; devuelve su borde inferior."""
    items = [{'s': 'CodeSm', 'r': [(ln, None)]} for ln in lines]
    need = block_h(s, items, w - 0.9) + 0.55
    if title:
        need += 0.5
    h = max(h or 0, need)
    s.rect('CodeBg', x, y, w, h, name='code-bg',
           desc='' if desc is None else desc)
    ty = y + 0.26
    if title:
        s.text(x + 0.45, ty, w - 0.9, 0.5,
               [{'s': 'CodeT', 'r': [(title, None)]}])
        ty += 0.5
    s.text(x + 0.45, ty, w - 0.9, h - (ty - y) - 0.2, items)
    return y + h

