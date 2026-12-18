"""Tema «de revista» para el deck-guía del formador (epígrafe 1.2.2).

Mismo motor (`deck.py`) y misma paleta que `theme_aula.py`, pero otra composición:
bloques a sangre, cifras gigantes, tarjetas redondeadas con número, llamadas de
color y pastillas. Está pensado para leerse en pantalla o en PDF, no para proyectar
desde la última fila: el título va a 40 pt y el cuerpo a 20 pt.

Uso:
    from theme_canva import build, head, cards, numcards, callout, chip
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from theme_aula import (  # noqa: E402
    check_space, _width, _line_count, _metrics, PAD_LIMIT,
    INDIGO, TEAL, MAGENTA, AMBER, PAPER, INK, GREY, LINE, CARDBG,
)

PT2CM = 2.54 / 72.0
WHITE = '#FFFFFF'
SOFT_INDIGO, SOFT_TEAL = '#EEF0FF', '#E6F6F3'
SOFT_AMBER, SOFT_MAGENTA = '#FFF4E0', '#FCE8F4'

# Manchas pastel de portada y cierre (`pastel_bg`). Son los mismos tonos que las
# llamadas de color del cuerpo, un punto más saturados para que se vean sobre
# blanco: el deck abre y cierra claro, como el resto de láminas.
PASTEL_SUN, PASTEL_ROSE, PASTEL_MINT = '#FFE2AA', '#FFD9E9', '#D8F3EC'

# Impress compone la línea sobre la caja natural de la fuente (≈1,115 em) y
# aplica después el porcentaje del estilo: 20 pt al 115 % ocupan 25,65 pt y no
# 23. Medido sobre el PDF (pdftotext -bbox, lámina 17). Sin este factor, las
# tarjetas quedan cortas por una línea.
LO_LINE = 1.115

BAR = {'info': 'PillIndigo', 'ok': 'PillTeal', 'warn': 'PillAmber'}
BG = {'info': 'CallIndigo', 'ok': 'CallTeal', 'warn': 'CallAmber'}

# El marco de texto que dibujan `card()` y `numcard()` es 0,95 cm más estrecho que
# la tarjeta (título) y 1,00 cm (cuerpo). Se mide 5 mm por debajo de eso para
# absorber el redondeo: medir a `w - 1,15` como antes daba una palabra de más y
# una línea falsa —«Se guarda solo» mide 6,07 cm en una caja de 6,20 y salía en
# dos líneas—, y cada línea falsa alargaba la tarjeta casi 1 cm.
TITLE_INSET = 1.00   # caja del título = w - 0.95  →  se mide a w - 1.00
BODY_INSET = 1.05    # caja del cuerpo  = w - 1.00  →  se mide a w - 1.05

# Pastillas pastel: con tinta encima cada una pasa de 11:1, así que sirven igual
# sobre blanco (portada y cierre claros) que sobre un impacto oscuro.
CHIP_LIGHT = {'Indigo': '#C2CDFF', 'Teal': '#9EE7D4',
              'Magenta': '#FFB4D0', 'Amber': '#FFD68C'}


def block_h(s, items, width):
    """Alto en cm de una lista de párrafos de `s.text`, con el interlineado real."""
    d = s.deck
    total = 0.0
    for it in items:
        size, bold, line, after = _metrics(d, it.get('s', 'Body'))
        runs = []
        for run in it['r']:
            run_bold = bold
            if run[1]:
                s2, b2, _, _ = _metrics(d, run[1])
                size = max(size, s2)
                run_bold = bold or b2
            runs.append((run[0], run_bold))
        n = _line_count(runs, size, bold, width)
        total += n * size * line * LO_LINE * PT2CM + after
    return total


def build():
    """Devuelve un `Deck` con la escala del deck-guía (título 40, cuerpo 20)."""
    from theme_aula import build as _build
    d = _build()

    # --- párrafos propios (los de theme_aula a 24–26 pt se quedan sin tocar) ---
    d.para('KickerDark', 17, '#4FE0D0', bold=True, after=0.1)
    d.para('TitleG', 40, INK, bold=True, after=0.05, line=100)
    d.para('TitleD', 62, WHITE, bold=True, after=0.15, line=100)
    d.para('TitleP', 56, INK, bold=True, after=0.1, line=100)
    d.para('SubG', 22, GREY, after=0.08, line=115)
    d.para('SubLD', 24, '#C9C7DE', after=0.1, line=115)
    d.para('CardTitleG', 24, INK, bold=True, after=0.05, line=110)
    d.para('CardBodyG', 20, GREY, after=0.1, line=115)
    d.para('BodyG', 20, INK, after=0.12, line=118)
    d.para('BodySG', 19, INK, after=0.1, line=115)
    d.para('BodySLight', 19, '#C9C7DE', after=0.1, line=115)
    d.para('SmallG', 17, GREY, after=0.08, line=112)
    d.para('SmallDark', 17, '#A7A4C4', after=0.08, line=112)
    d.para('FooterG', 12, GREY, after=0)
    d.para('FooterDark', 12, '#8F8CB0', after=0)
    d.para('ChipText', 15, WHITE, bold=True, after=0, align='center')
    d.para('ChipTextD', 15, INK, bold=True, after=0, align='center')
    d.para('Badge', 28, WHITE, bold=True, after=0, align='center')
    d.para('Mega', 190, WHITE, bold=True, after=0, line=100)
    d.para('MegaLabel', 32, WHITE, bold=True, after=0.05, line=105)
    d.para('CellBigG', 20, INK, bold=True, line=110)
    d.para('CellSmG', 19, INK, line=108)
    d.para('CellHeadG', 19, WHITE, bold=True, line=108)
    d.para('CodeG', 16, '#E6EDF7', after=0.04, line=128)

    # --- tramos ---
    d.tstyle('AccentSpanG', 20, INDIGO, bold=True)
    d.tstyle('TealSpanG', 20, TEAL, bold=True)
    d.tstyle('WhiteSpanG', 20, WHITE, bold=True)
    d.tstyle('LinkG', 18, INDIGO, bold=True, underline=True)
    d.tstyle('LinkDarkG', 18, WHITE, bold=True, underline=True)

    # --- formas: redondeadas, pastillas y llamadas ---
    d.graphic('RoundW', fill=WHITE, stroke=LINE, radius='0.45cm')
    d.graphic('RoundDark', fill=INK, stroke='#2A2946', radius='0.45cm')
    d.graphic('CodeBg', fill='#101426', radius='0.4cm')
    for name, col in (('Indigo', INDIGO), ('Teal', TEAL),
                      ('Magenta', MAGENTA), ('Amber', AMBER)):
        d.graphic('Btn' + name, fill=col, radius='0.4cm')
        d.graphic('Bar' + name, fill=col)
        d.graphic('ChipL' + name, fill=CHIP_LIGHT[name], radius='0.4cm')
    d.graphic('CallIndigo', fill=SOFT_INDIGO, radius='0.35cm')
    d.graphic('CallTeal', fill=SOFT_TEAL, radius='0.35cm')
    d.graphic('CallAmber', fill=SOFT_AMBER, radius='0.35cm')
    d.graphic('CallMagenta', fill=SOFT_MAGENTA, radius='0.35cm')
    # Manchas pastel sin trazo: se dibujan como elipses (`blob`).
    d.graphic('PastelSun', fill=PASTEL_SUN)
    d.graphic('PastelRose', fill=PASTEL_ROSE)
    d.graphic('PastelMint', fill=PASTEL_MINT)
    return d


# ---------- piezas de composición ----------
def dark_bg(s):
    """Fondo a sangre para portada, impactos y cierre."""
    s.rect('Dark', 0, 0, 33.867, 19.05, name='fondo', desc='')
    s.rect('Accent', 0, 0, 0.55, 19.05, desc='')
    s.rect('Accent2', 0.55, 0, 0.18, 19.05, desc='')


def blob(s, style, cx, cy, rx, ry=None, name=None):
    """Mancha pastel: elipse centrada en (cx, cy) cm, de radios rx y ry.

    Va siempre con `desc=''`: es decoración, la auditoría no debe pedirle
    texto alternativo.
    """
    ry = rx if ry is None else ry
    return s.ellipse(style, cx - rx, cy - ry, 2 * rx, 2 * ry,
                     name=name, desc='')


# Manchas de la portada: el sol arriba a la derecha (por encima del GIF, que
# empieza en y = 3,1 y no admite nada detrás) y la rosa abajo a la izquierda,
# bajo la línea de autoría. La menta es un punto pequeño junto a la barra.
PASTEL_BLOBS = (
    ('PastelSun', 28.6, 0.4, 7.2, 2.6, 'mancha-sol'),
    ('PastelRose', 1.0, 20.3, 6.2, 4.0, 'mancha-rosa'),
    ('PastelMint', 17.6, 1.9, 1.5, 1.5, 'mancha-menta'),
)

# Manchas del cierre: no hay imagen, así que el trío ocupa la mitad derecha,
# por debajo del título (que llega hasta y = 7,3) y por encima del pie.
PASTEL_BLOBS_CIERRE = (
    ('PastelSun', 31.0, 10.2, 4.0, 4.0, 'mancha-sol'),
    ('PastelRose', 26.2, 15.2, 2.4, 2.4, 'mancha-rosa'),
    ('PastelMint', 30.3, 14.6, 1.6, 1.6, 'mancha-menta'),
)


def pastel_bg(s, blobs=PASTEL_BLOBS):
    """Fondo claro de portada y cierre, hermano de `dark_bg`.

    Mismo esqueleto que una lámina de cuerpo —fondo blanco y barra de color
    arriba, como `head()`— con las manchas pastel debajo. Las manchas van
    primero y la barra encima, para que ninguna la corte.
    """
    for style, cx, cy, rx, ry, name in blobs:
        blob(s, style, cx, cy, rx, ry, name=name)
    s.rect('BarIndigo', 0, 0, 33.867, 0.3, name='barra-superior', desc='')


def footer_dark(s, left, right):
    s.text(2.0, 17.55, 26.0, 0.9, [{'s': 'FooterDark', 'r': [(left, None)]}],
           name='pie-izq')
    s.text(30.2, 17.55, 1.8, 0.9, [{'s': 'FooterDark', 'r': [(right, None)]}],
           name='pie-der')


def chip(s, x, y, text, pill='BtnIndigo', style='ChipText'):
    """Pastilla redondeada con texto centrado. Devuelve su ancho en cm."""
    w = _width(text, True, 15) + 0.9
    s.rect(pill, x, y, w, 0.95, desc='')
    s.text(x + 0.2, y + 0.22, w - 0.4, 0.62, [{'s': style, 'r': [(text, None)]}])
    return w


def chips(s, x, y, specs, gap=0.35, style='ChipText'):
    """Fila de pastillas; `specs` = (texto, forma). Devuelve la x final.

    Con fondo oscuro se usan las formas `ChipL*` y `style='ChipTextD'`.
    """
    for text, pill in specs:
        x += chip(s, x, y, text, pill, style) + gap
    return x


def head(s, kicker, title, subtitle=None, color='Indigo'):
    """Barra de color, antetítulo en pastilla, título y subtítulo.

    Devuelve la coordenada y donde empieza el contenido.
    """
    s.rect('Bar' + color, 0, 0, 33.867, 0.3, name='barra-superior', desc='')
    w = _width(kicker, True, 15) + 0.9
    s.rect('Btn' + color, 2.0, 1.3, w, 0.95, name='antetitulo-fondo', desc='')
    s.text(2.0 + 0.2, 1.52, w - 0.4, 0.62,
           [{'s': 'ChipText', 'r': [(kicker, None)]}], name='antetitulo')
    y = 2.62
    th = block_h(s, [{'s': 'TitleG', 'r': [(title, None)]}], 29.6)
    s.text(2.0, y, 29.8, th + 0.25, [{'s': 'TitleG', 'r': [(title, None)]}],
           name='titulo')
    y += th + 0.18
    if subtitle:
        sh = block_h(s, [{'s': 'SubG', 'r': [(subtitle, None)]}], 29.2)
        s.text(2.0, y, 29.2, sh + 0.2,
               [{'s': 'SubG', 'r': [(subtitle, None)]}], name='subtitulo')
        y += sh + 0.3
    return y + 0.2


def _card_need(s, w, title, body):
    # Se mide sobre la caja que de verdad se dibuja, 5 mm por debajo (ver
    # TITLE_INSET/BODY_INSET): el marco de texto de Impress no añade margen
    # interno, así que medir «de más» solo alarga la tarjeta con líneas falsas.
    th = block_h(s, [{'s': 'CardTitleG', 'r': [(title, None)]}], w - TITLE_INSET)
    return 0.26 + th + 0.16 + block_h(s, body, w - BODY_INSET) + 0.30


def card(s, x, y, w, h, title, body, pill='PillIndigo'):
    """Tarjeta blanca redondeada con barra de color, título y cuerpo medido."""
    h = max(h or 0, _card_need(s, w, title, body))
    th = block_h(s, [{'s': 'CardTitleG', 'r': [(title, None)]}], w - TITLE_INSET)
    s.rect('RoundW', x, y, w, h, desc='')
    s.rect(pill, x, y, 0.16, h, desc='')
    s.text(x + 0.5, y + 0.26, w - 0.95, th + 0.12,
           [{'s': 'CardTitleG', 'r': [(title, None)]}])
    s.text(x + 0.5, y + 0.26 + th + 0.16, w - 1.0, h - 0.26 - th - 0.3, body)
    return y + h


def cards(s, y, specs, w=9.6, gap=0.5, x0=2.0, limit=PAD_LIMIT):
    """Fila de tarjetas de la misma altura; `specs` = (título, cuerpo[, píldora])."""
    h = max(_card_need(s, w, sp[0], sp[1]) for sp in specs)
    x = x0
    for sp in specs:
        pill = sp[2] if len(sp) > 2 else 'PillIndigo'
        card(s, x, y, w, h, sp[0], sp[1], pill)
        x += w + gap
    return check_space(y + h, 'fila de tarjetas', limit)


def _num_need(s, w, title, body):
    th = block_h(s, [{'s': 'CardTitleG', 'r': [(title, None)]}], w - TITLE_INSET)
    return 0.28 + 1.45 + 0.24 + th + 0.12 + block_h(s, body, w - BODY_INSET) + 0.30


def numcard(s, x, y, w, h, num, title, body, pill='BtnIndigo'):
    """Tarjeta con número en cuadro de color, título y cuerpo."""
    h = max(h or 0, _num_need(s, w, title, body))
    th = block_h(s, [{'s': 'CardTitleG', 'r': [(title, None)]}], w - TITLE_INSET)
    s.rect('RoundW', x, y, w, h, desc='')
    s.rect(pill, x + 0.45, y + 0.28, 1.45, 1.45, desc='')
    s.text(x + 0.45, y + 0.28, 1.45, 1.45, [{'s': 'Badge', 'r': [(num, None)]}],
           anchor='frMid')
    ty = y + 0.28 + 1.45 + 0.24
    s.text(x + 0.5, ty, w - 0.95, th + 0.12,
           [{'s': 'CardTitleG', 'r': [(title, None)]}])
    s.text(x + 0.5, ty + th + 0.12, w - 1.0, h - 0.28 - 1.45 - 0.24 - th - 0.24,
           body)
    return y + h


def numcards(s, y, specs, w, gap=0.45, x0=2.0, limit=PAD_LIMIT):
    """Fila de tarjetas numeradas; `specs` = (número, título, cuerpo[, forma])."""
    h = max(_num_need(s, w, sp[1], sp[2]) for sp in specs)
    x = x0
    for sp in specs:
        pill = sp[3] if len(sp) > 3 else 'BtnIndigo'
        numcard(s, x, y, w, h, sp[0], sp[1], sp[2], pill)
        x += w + gap
    return check_space(y + h, 'fila numerada', limit)


def callout(s, y, kind, items, x=2.0, w=29.8, limit=PAD_LIMIT):
    """Llamada de color: `kind` = info (indigo) · ok (teal) · warn (ámbar)."""
    need = block_h(s, items, w - 1.3) + 0.55
    s.rect(BG[kind], x, y, w, need, desc='')
    s.rect(BAR[kind], x, y, 0.18, need, desc='')
    s.text(x + 0.65, y + 0.27, w - 1.1, need - 0.4, items)
    return check_space(y + need, 'llamada', limit)


def tile(s, x, y, w, text, style='BodyG'):
    """Tarjeta blanca de una sola frase, sin título. Devuelve el borde inferior."""
    need = block_h(s, [{'s': style, 'r': [(text, None)]}], w - 1.1) + 0.55
    s.rect('RoundW', x, y, w, need, desc='')
    s.text(x + 0.55, y + 0.27, w - 1.1, need - 0.4,
           [{'s': style, 'r': [(text, None)]}])
    return y + need


def _mixed_lines(runs, avail):
    """Líneas de un párrafo con tramos de cuerpo distinto: [(texto, negrita, pt)]."""
    words = []
    for text, bold, size in runs:
        for tok in str(text).split():
            words.append((tok, bold, size))
    if not words:
        return 1
    lines, cur, prev_sp = 1, 0.0, 0.0
    for tok, bold, size in words:
        w = _width(tok, bold, size)
        sp = _width(' ', bold, size)
        add = w if cur == 0 else prev_sp + w
        if cur > 0 and cur + add > avail:
            lines += 1
            cur = w
        else:
            cur += add
        prev_sp = sp
    return lines


def _mixed_h(s, items, width):
    """Alto de párrafos que mezclan estilos: cada tramo se mide a su cuerpo.

    `block_h` mide el párrafo entero al cuerpo mayor y en negrita si un tramo
    lo es; con la lista de enlaces eso sobrestimaba dos líneas de más.
    """
    d = s.deck
    total = 0.0
    for it in items:
        base, base_bold, line, after = _metrics(d, it['s'])
        runs, maxsize = [], base
        for r in it['r']:
            size, bold = base, base_bold
            if r[1]:
                s2, b2, _, _ = _metrics(d, r[1])
                size, bold = s2, base_bold or b2
            maxsize = max(maxsize, size)
            runs.append((r[0], bold, size))
        total += _mixed_lines(runs, width) * maxsize * line * LO_LINE * PT2CM + after
    return total


def linklist(s, y, rows, x=2.0, w=29.8, limit=PAD_LIMIT):
    """Tarjeta con una lista de párrafos (tramos con enlace, sin viñeta)."""
    items = [{'s': 'BodySG', 'r': r} for r in rows]
    need = _mixed_h(s, items, w - 1.3) + 0.6
    s.rect('RoundW', x, y, w, need, desc='')
    s.rect('PillIndigo', x, y, 0.16, need, desc='')
    s.text(x + 0.65, y + 0.3, w - 1.2, need - 0.4, items)
    return check_space(y + need, 'lista de enlaces', limit)
