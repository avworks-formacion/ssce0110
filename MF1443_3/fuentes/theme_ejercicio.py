"""Tema del taller-ejercicio de Google Slides (23 láminas).

Extiende `theme_canva.py`: misma escala (título 40, cuerpo 20) y las mismas
piezas, más lo que necesita una lámina didáctica: iconos en cuadro de color,
gráficas de barras hechas con formas, barra de reparto, teclas dibujadas y
listas de visto bueno.

Paleta pensada para alumnado con poca experiencia informática: un color = una
idea, contraste alto (WCAG AA o mejor en todos los pares texto/fondo) y los
mismos nombres de forma que el resto de temas para no romper las piezas.

    azul  (clave Indigo)  → información, pasos y arreglos
    verde (clave Teal)    → hecho, ventaja, visto bueno
    rosa  (clave Magenta) → error, inconveniente
    ámbar (clave Amber)   → atención, «ojo con esto»

Los glifos de icono son los que existen en Liberation Sans (`► ▲ ■ ● → ← ⌂`) o
los que trae DejaVu, que Impress usa como reserva y se ve en negro (`✓ ★ ✎ ☰ ⚑`).
No se usan `▶` ni `⚙`: salen como emoji de color y cambian según el sistema.

Uso:
    from theme_ejercicio import build, iconcards, barchart, keycaps, checkcard
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from deck import q  # noqa: E402
from theme_aula import check_space, PAD_LIMIT, _width  # noqa: E402
from theme_canva import block_h, WHITE, TITLE_INSET, BODY_INSET  # noqa: E402

# ---------- paleta del taller: un color = una idea ----------
AZUL = '#1D4ED8'    # blanco encima: 6,7:1
VERDE = '#0B6E4F'   # blanco encima: 5,9:1
ROSA = '#B3164B'    # blanco encima: 6,3:1
AMBAR = '#9A5B00'   # blanco encima: 5,7:1 (antes #F2A20C daba 2,1:1)
TINTA = '#11162B'
GRIS = '#454A63'
BORDE = '#D7DCEB'
PAPEL = '#F5F7FD'
AZUL_LUZ = '#2F6BFF'    # barras sobre fondo oscuro
VERDE_LUZ = '#1FB574'

SOFT = {'Indigo': '#E8EEFF', 'Teal': '#E3F5EC', 'Magenta': '#FDE7EF',
        'Amber': '#FFF1D6'}
FUERTE = {'Indigo': AZUL, 'Teal': VERDE, 'Magenta': ROSA, 'Amber': AMBAR}


def _paint(d, name, fill):
    """Cambia el relleno de una forma ya declarada (sin duplicar estilos)."""
    gp = d.graphic_styles[name].find(q('style', 'graphic-properties'))
    gp.set(q('draw', 'fill'), 'solid')
    gp.set(q('draw', 'fill-color'), fill)


def _edge(d, name, stroke):
    """Cambia el borde de una forma ya declarada."""
    gp = d.graphic_styles[name].find(q('style', 'graphic-properties'))
    if stroke:
        gp.set(q('draw', 'stroke'), 'solid')
        gp.set(q('draw', 'stroke-color'), stroke)
        gp.set(q('draw', 'stroke-width'), '0.03cm')
    else:
        gp.set(q('draw', 'stroke'), 'none')


def _ink(d, name, color):
    """Cambia el color de un estilo de párrafo o de tramo ya declarado."""
    st = d.para_styles.get(name)
    if st is None:
        st = d.text_styles[name]
    tp = st.find(q('style', 'text-properties'))
    tp.set(q('fo', 'color'), color)


def _reset_palette(d):
    """Repinta las formas y los textos de `theme_canva` con la paleta del taller."""
    for key, col in FUERTE.items():
        for prefix in ('Btn', 'Bar', 'Pill'):
            name = prefix + key
            if name in d.graphic_styles:
                _paint(d, name, col)
        if 'Call' + key in d.graphic_styles:
            _paint(d, 'Call' + key, SOFT[key])
    # fondo oscuro, tablas y bordes
    _paint(d, 'Accent', AZUL_LUZ)
    _paint(d, 'Accent2', VERDE_LUZ)
    _paint(d, 'Dark', TINTA)
    _paint(d, 'CellBgHead', TINTA)
    _paint(d, 'CellBgAlt', PAPEL)
    _paint(d, 'CardBg', PAPEL)
    for name in ('RoundW', 'CardW', 'CellBgW'):
        if name in d.graphic_styles:
            _edge(d, name, BORDE)
    # textos: gris más oscuro para que se lea desde el fondo
    for name in ('SubG', 'CardBodyG', 'SmallG', 'FooterG'):
        _ink(d, name, GRIS)
    for name in ('CardTitleG', 'BodyG', 'BodySG', 'TitleP'):
        _ink(d, name, TINTA)
    _ink(d, 'AccentSpanG', AZUL)
    _ink(d, 'TealSpanG', VERDE)
    _ink(d, 'LinkG', AZUL)
    _ink(d, 'ChipTextD', TINTA)
    # textos sobre fondo oscuro
    _ink(d, 'SubLD', '#C9D4EA')
    _ink(d, 'BodySLight', '#D6DEEE')
    _ink(d, 'SmallDark', '#AFBAD2')
    _ink(d, 'FooterDark', '#9AA6C2')


def build():
    """Devuelve un `Deck` con los estilos del taller."""
    from theme_canva import build as _build
    d = _build()
    _reset_palette(d)

    # --- párrafos propios ---
    d.para('IconG', 30, WHITE, bold=True, after=0, align='center')
    d.para('NumMini', 15, WHITE, bold=True, after=0, align='center')
    d.para('NumGrey', 15, GRIS, bold=True, after=0, align='center')
    d.para('ChartTitleG', 20, AZUL, bold=True, after=0)
    d.para('ChartVal', 17, TINTA, bold=True, after=0, align='center')
    d.para('ChartLbl', 15, GRIS, after=0, align='center')
    d.para('SegG', 16, WHITE, bold=True, after=0, align='center')
    d.para('MarkLbl', 15, AMBAR, bold=True, after=0, align='end')
    d.para('KeyG', 26, WHITE, bold=True, after=0, align='center')
    d.para('KeyLbl', 16, GRIS, after=0, align='center')
    d.para('MenuG', 15, GRIS, after=0)
    d.para('PillMini', 14, TINTA, bold=True, after=0)
    d.para('PillMiniW', 14, WHITE, bold=True, after=0)
    d.para('ArrMid', 26, VERDE, bold=True, after=0, align='center')
    d.para('Legend', 16, TINTA, bold=True, after=0)

    # --- tramos ---
    d.tstyle('OkG', 20, VERDE, bold=True)
    d.tstyle('NoG', 20, ROSA, bold=True)
    d.tstyle('ArrG', 20, AZUL, bold=True)

    # --- formas propias ---
    d.graphic('Panel', fill=PAPEL, stroke=BORDE, radius='0.3cm')
    d.graphic('Track', fill='#D7DCEB')
    d.graphic('MarkLine', fill=AMBAR)
    return d


# ---------- iconos ----------
def icon(s, x, y, size, glyph, color='Indigo'):
    """Cuadro redondeado de color con un glifo blanco centrado."""
    s.rect('Btn' + color, x, y, size, size, desc='')
    s.text(x, y, size, size, [{'s': 'IconG', 'r': [(glyph, None)]}], anchor='frMid')


def _badge(s, x, y, num, size=0.62):
    """Cuadradito con un número: son las llamadas del esquema."""
    s.rect('BtnIndigo', x, y, size, size, desc='')
    s.text(x, y, size, size, [{'s': 'NumMini', 'r': [(str(num), None)]}],
           anchor='frMid')


# ---------- tarjetas con icono ----------
def _icard_need(s, w, title, body):
    th = block_h(s, [{'s': 'CardTitleG', 'r': [(title, None)]}], w - TITLE_INSET)
    return 0.28 + 1.45 + 0.24 + th + 0.12 + block_h(s, body, w - BODY_INSET) + 0.30


def iconcard(s, x, y, w, h, glyph, color, title, body):
    """Tarjeta blanca con icono de color, título y cuerpo medido."""
    h = max(h or 0, _icard_need(s, w, title, body))
    th = block_h(s, [{'s': 'CardTitleG', 'r': [(title, None)]}], w - TITLE_INSET)
    s.rect('RoundW', x, y, w, h, desc='')
    icon(s, x + 0.45, y + 0.28, 1.45, glyph, color)
    ty = y + 0.28 + 1.45 + 0.24
    s.text(x + 0.5, ty, w - 0.95, th + 0.12,
           [{'s': 'CardTitleG', 'r': [(title, None)]}])
    s.text(x + 0.5, ty + th + 0.12, w - 1.0, h - 0.28 - 1.45 - 0.24 - th - 0.24,
           body)
    return y + h


def iconcards(s, y, specs, x0=2.0, w=4.6, gap=0.4, limit=PAD_LIMIT):
    """Fila de tarjetas con icono; `specs` = (glifo, color, título, cuerpo)."""
    h = max(_icard_need(s, w, sp[2], sp[3]) for sp in specs)
    x = x0
    for sp in specs:
        iconcard(s, x, y, w, h, sp[0], sp[1], sp[2], sp[3])
        x += w + gap
    return check_space(y + h, 'fila de iconos', limit)


# ---------- tarjetas anchas con el icono a la izquierda ----------
def _rowcard_need(s, w, title, body, isz=1.3):
    tw = w - 0.4 - isz - 0.35 - 0.45
    th = block_h(s, [{'s': 'CardTitleG', 'r': [(title, None)]}], tw)
    bh = block_h(s, body, tw)
    return max(0.26 + th + 0.1 + bh + 0.3, isz + 0.62)


def rowcards(s, y, specs, x0=2.0, w=9.6, gap=0.5, isz=1.3, limit=PAD_LIMIT):
    """Fila de tarjetas anchas: icono a la izquierda, título y cuerpo a la derecha.

    `specs` = (glifo, color, título, cuerpo). Devuelve el borde inferior.
    """
    h = max(_rowcard_need(s, w, sp[2], sp[3], isz) for sp in specs)
    x = x0
    for gl, col, title, body in specs:
        s.rect('RoundW', x, y, w, h, desc='')
        icon(s, x + 0.4, y + (h - isz) / 2, isz, gl, col)
        tx = x + 0.4 + isz + 0.35
        tw = w - (tx - x) - 0.45
        th = block_h(s, [{'s': 'CardTitleG', 'r': [(title, None)]}], tw)
        s.text(tx, y + 0.26, tw, th + 0.12,
               [{'s': 'CardTitleG', 'r': [(title, None)]}])
        s.text(tx, y + 0.26 + th + 0.12, tw, h - 0.26 - th - 0.12 - 0.28, body)
        x += w + gap
    return check_space(y + h, 'fila de tarjetas', limit)


# ---------- pastillas mini (para el esquema de la pantalla) ----------
def pills(s, x, y, specs, h=0.62, gap=0.25):
    """Fila de pastillas suaves con texto oscuro. Devuelve la x final."""
    for text, key in specs:
        w = _width(text, True, 14) + 1.15
        s.rect('Call' + key, x, y, w, h, desc='')
        s.text(x + 0.3, y + 0.14, w - 0.6, h - 0.2,
               [{'s': 'PillMini', 'r': [(text, None)]}])
        x += w + gap
    return x


# ---------- gráfica de barras hecha con formas ----------
def barchart(s, x, y, w, h, data, vmax=None, fmt=None, mark=None, gap=0.6):
    """Barras verticales con valor encima y categoría debajo.

    `data` = (etiqueta, valor, color) con color en Indigo/Teal/Magenta/Amber.
    `mark` = (valor, texto): línea horizontal de referencia con su etiqueta.
    Devuelve el borde inferior.
    """
    n = len(data)
    vmax = vmax or max(d[1] for d in data)
    bw = (w - gap * (n - 1)) / n
    lbl_h = max(block_h(s, [{'s': 'ChartLbl', 'r': [(d[0], None)]}], bw + 0.3)
                for d in data)
    val_h = block_h(s, [{'s': 'ChartVal', 'r': [('0', None)]}], bw + 0.3) + 0.1
    base = y + h - lbl_h - 0.12          # línea del suelo
    top = y + val_h
    bh = base - top
    for i, (label, value, color) in enumerate(data):
        bx = x + i * (bw + gap)
        hh = max(bh * value / vmax, 0.08)
        s.rect('Bar' + color, bx, base - hh, bw, hh, desc='')
        vtxt = fmt % value if fmt else str(value)
        s.text(bx - 0.3, base - hh - val_h - 0.05, bw + 0.6, val_h,
               [{'s': 'ChartVal', 'r': [(vtxt, None)]}], anchor='frBot')
        s.text(bx - 0.3, base + 0.12, bw + 0.6, lbl_h + 0.1,
               [{'s': 'ChartLbl', 'r': [(label, None)]}])
    s.rect('Track', x, base, w, 0.05, desc='')
    if mark:
        my = base - bh * mark[0] / vmax
        s.rect('MarkLine', x, my, w, 0.05, desc='')
        s.text(x, my - 0.85, w, 0.75, [{'s': 'MarkLbl', 'r': [(mark[1], None)]}],
               name='marca')
    return y + h


# ---------- barra de reparto ----------
def stackbar(s, x, y, w, parts, h=1.3, limit=PAD_LIMIT):
    """Barra horizontal partida en tramos con su porcentaje dentro.

    `parts` = (etiqueta, porcentaje, color). Devuelve el borde inferior.
    """
    lbl_h = max(block_h(s, [{'s': 'ChartLbl', 'r': [(p[0], None)]}],
                         max(w * p[1] / 100.0, 2.0)) for p in parts)
    cx = x
    for label, pct, color in parts:
        sw = w * pct / 100.0
        s.rect('Bar' + color, cx, y, sw, h, desc='')
        s.text(cx, y, sw, h, [{'s': 'SegG', 'r': [('%d %%' % pct, None)]}],
               anchor='frMid')
        s.text(cx, y + h + 0.12, max(sw, 2.0), lbl_h + 0.1,
               [{'s': 'ChartLbl', 'r': [(label, None)]}])
        cx += sw
    return check_space(y + h + 0.12 + lbl_h, 'barra de reparto', limit)


# ---------- teclas dibujadas ----------
def keycaps(s, y, specs, x0=2.0, w=5.4, gap=0.6, key_h=1.35, limit=PAD_LIMIT):
    """Teclas oscuras con su acción debajo; `specs` = (tecla, etiqueta)."""
    lbl_h = max(block_h(s, [{'s': 'KeyLbl', 'r': [(sp[1], None)]}], w - 0.2)
                for sp in specs)
    x = x0
    for key, label in specs:
        s.rect('RoundDark', x, y, w, key_h, desc='')
        s.text(x, y, w, key_h, [{'s': 'KeyG', 'r': [(key, None)]}], anchor='frMid')
        s.text(x, y + key_h + 0.15, w, lbl_h + 0.1,
               [{'s': 'KeyLbl', 'r': [(label, None)]}])
        x += w + gap
    return check_space(y + key_h + 0.15 + lbl_h, 'teclas', limit)


# ---------- listas de visto bueno ----------
def ok_item(lead, rest, style='BodySG'):
    """Párrafo con visto bueno: `✓ Lead · resto`."""
    return {'s': style, 'r': [('✓ ', 'OkG'), (lead, 'AccentSpanG'),
                              (rest, None)]}


def bad_item(bad, fix, style='BodySG'):
    """Dos párrafos: el error con `×` y el arreglo con `→`.

    El texto del arreglo puede venir ya con la flecha: se quita para no repetirla.
    """
    if fix.startswith('→ '):
        fix = fix[2:]
    return [{'s': style, 'r': [('× ', 'NoG'), (bad, None)]},
            {'s': style, 'r': [('→ ', 'ArrG'), (fix, None)]}]


def check_need(s, w, items):
    return block_h(s, items, w - 1.3) + 0.6


def checkcard(s, x, y, w, items, h=None, limit=PAD_LIMIT):
    """Tarjeta blanca con barra verde y una lista (título + vistos buenos)."""
    need = check_need(s, w, items)
    h = max(h or 0, need)
    s.rect('RoundW', x, y, w, h, desc='')
    s.rect('PillTeal', x, y, 0.16, h, desc='')
    s.text(x + 0.65, y + 0.3, w - 1.2, h - 0.4, items)
    return check_space(y + h, 'lista de comprobación', limit)


# ---------- leyenda de colores ----------
def color_key(s, y, specs, x0=2.0, h=0.86, gap=0.32, limit=PAD_LIMIT):
    """Leyenda «qué significa cada color»: cuadro de color, símbolo y texto.

    `specs` = (glifo, clave de color, texto). Devuelve el borde inferior.
    """
    x = x0
    sq = 0.58
    for glyph, color, text in specs:
        tw = _width(text, True, 16)
        w = 0.3 + sq + 0.28 + tw + 0.35
        s.rect('Call' + color, x, y, w, h, desc='')
        s.rect('Btn' + color, x + 0.3, y + (h - sq) / 2, sq, sq, desc='')
        s.text(x + 0.3, y + (h - sq) / 2, sq, sq,
               [{'s': 'NumMini', 'r': [(glyph, None)]}], anchor='frMid')
        s.text(x + 0.3 + sq + 0.28, y, tw + 0.2, h,
               [{'s': 'Legend', 'r': [(text, None)]}], anchor='frMid')
        x += w + gap
    return check_space(y + h, 'leyenda de colores', limit)


# ---------- listas de ventajas e inconvenientes ----------
def pro_item(lead, rest, style='CardBodyG'):
    """Párrafo de ventaja: `✓ Lead rest`, con el visto bueno en verde."""
    return {'s': style, 'r': [('✓ ', 'OkG'), (lead, 'TealSpanG'), (rest, None)]}


def con_item(lead, fix, style='CardBodyG'):
    """Párrafo de inconveniente: `× Lead → arreglo`, en rosa y texto normal."""
    return {'s': style, 'r': [('× ', 'NoG'), (lead, 'NoG'), (' → ' + fix, None)]}
