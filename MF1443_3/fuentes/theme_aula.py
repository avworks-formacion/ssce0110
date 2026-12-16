"""Escala de proyección del tema del módulo, para el deck que se expone en clase.

Mismo motor (`deck.py`), misma paleta y los mismos componentes que `theme.py`, pero
con la escala que pide el epígrafe 3.2.5 de la UD 3: cuerpo de 24–28 pt y seis
líneas por lámina como máximo. El deck de estudio (9–12 pt) se queda como material
de lectura y este se proyecta; los dos salen del mismo motor y del mismo contenido.

Uso:
    from theme_aula import build, head, card, band
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from deck import Deck, INK, GREY, LINE, CARDBG, q  # noqa: F401  (se reexportan)

INDIGO, TEAL, MAGENTA, AMBER = '#3B34C7', '#00958C', '#D6218C', '#F2A20C'
PAPER = '#FBFAFF'

# ---------- medida del texto ----------
# A 24 pt una tarjeta admite dos líneas o cuatro según lo que mida el texto: a
# ojo siempre se queda corta o larga. Se mide con Liberation Sans, que es la
# fuente del deck y es métricamente igual a Arial, y la altura se calcula.
_PT2CM = 2.54 / 72.0
_FONTS = {}
_FONT_DIR = '/usr/share/fonts/truetype/liberation'


def _font(bold):
    """Fuente de medida a 100 unidades: el ancho se escala por el cuerpo en pt."""
    key = bool(bold)
    if key not in _FONTS:
        from PIL import ImageFont
        fam = 'LiberationSans-Bold' if bold else 'LiberationSans-Regular'
        _FONTS[key] = ImageFont.truetype(os.path.join(_FONT_DIR, fam + '.ttf'), 100)
    return _FONTS[key]


def _width(text, bold, size):
    """Ancho en cm de `text` compuesto a `size` pt."""
    if not text:
        return 0.0
    return _font(bold).getlength(text) * size / 100.0 * _PT2CM


def _metrics(d, name):
    """(cuerpo, negrita, interlineado, espacio posterior) del estilo `name`."""
    st = d.para_styles.get(name)
    if st is None:
        st = d.text_styles[name]

    def attr(tag, field, default):
        e = st.find(q('style', tag))
        return e.get(q('fo', field), default) if e is not None else default

    size = float(attr('text-properties', 'font-size', '12pt').replace('pt', ''))
    bold = attr('text-properties', 'font-weight', 'normal') == 'bold'
    line = float(attr('paragraph-properties', 'line-height', '120%').replace('%', '')) / 100.0
    after = float(attr('paragraph-properties', 'margin-bottom', '0.1cm').replace('cm', ''))
    return size, bold, line, after


def _line_count(runs, size, bold, avail):
    """Líneas que ocupa un párrafo al partirlo por palabras en `avail` cm."""
    words = []
    for text, run_bold in runs:
        for tok in str(text).split():
            words.append((tok, run_bold))
    if not words:
        return 1
    space = max(_width(' ', False, size), _width(' ', True, size))
    lines, cur = 1, 0.0
    for tok, run_bold in words:
        w = _width(tok, run_bold, size)
        add = w if cur == 0 else space + w
        if cur > 0 and cur + add > avail:
            lines += 1
            cur = w
        else:
            cur += add
    return lines


def block_h(s, items, width):
    """Alto en cm de una lista de párrafos de `s.text` dentro de `width` cm."""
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
        total += n * size * line * _PT2CM + after
    return total


def build():
    """Devuelve un `Deck` con la escala de proyección declarada."""
    # 24/22 pt: la viñeta sigue al cuerpo, no a los 13 pt del tema de estudio.
    d = Deck(list_sizes=(24, 22))
    d.ensure_frames()

    # --- párrafos ---
    d.para('Kicker', 18, TEAL, bold=True, after=0.2)
    d.para('Title', 36, INK, bold=True, after=0.1, line=100)
    d.para('TitleBig', 60, '#FFFFFF', bold=True, after=0.2, line=100)
    d.para('Subtitle', 24, GREY, after=0.1)
    d.para('SubLight', 26, '#C9C7DE', after=0.1)
    d.para('Body', 26, INK, after=0.16, line=118)
    d.para('BodyS', 24, INK, after=0.14, line=118)
    d.para('Small', 22, GREY, after=0.1, line=115)
    d.para('Footer', 12, GREY, after=0)
    d.para('CardTitle', 28, INK, bold=True, after=0.06)
    d.para('CardBody', 24, GREY, after=0.1, line=115)
    d.para('CardNote', 20, GREY, after=0.05, line=112)
    d.para('BigNum', 48, INDIGO, bold=True, after=0)
    d.para('BigNumS', 40, INDIGO, bold=True, after=0)
    d.para('CellBig', 24, INK, bold=True, line=110)
    d.para('CellText', 24, INK, line=110)
    d.para('CellTextB', 24, INK, bold=True, line=110)
    d.para('CellSm', 22, INK, line=108)
    d.para('CellHeadText', 22, '#FFFFFF', bold=True)
    d.para('PillText', 18, '#FFFFFF', bold=True, after=0)

    # --- spans ---
    d.tstyle('AccentSpan', 24, INDIGO, bold=True)
    d.tstyle('TealSpan', 24, TEAL, bold=True)
    d.tstyle('WhiteSpan', 24, '#FFFFFF', bold=True)
    d.tstyle('BigWhite', 60, '#FFFFFF', bold=True)

    # --- formas ---
    d.graphic('Accent', fill=INDIGO)
    d.graphic('Accent2', fill=TEAL)
    d.graphic('Dark', fill=INK)
    d.graphic('Paper', fill=PAPER)
    d.graphic('CardBg', fill=CARDBG, stroke=LINE)
    d.graphic('CardW', fill='#FFFFFF', stroke=LINE)
    d.graphic('CellBgW', fill='#FFFFFF', stroke=LINE)
    d.graphic('CellBgAlt', fill=CARDBG, stroke=LINE)
    d.graphic('CellBgHead', fill=INK, stroke=INK)
    d.graphic('PillIndigo', fill=INDIGO)
    d.graphic('PillTeal', fill=TEAL)
    d.graphic('PillMagenta', fill=MAGENTA)
    d.graphic('PillAmber', fill=AMBER)
    return d


def head(s, kicker, title, subtitle=None):
    """Barra lateral, antetítulo, título y (opcional) subtítulo, en escala de aula."""
    s.rect('Accent', 0, 0, 0.45, 19.05, name='barra-lateral', desc='')
    s.text(2.0, 1.2, 29.0, 1.2, [{'s': 'Kicker', 'r': [(kicker, None)]}])
    s.text(2.0, 2.05, 30.0, 3.5, [{'s': 'Title', 'r': [(title, None)]}])
    if subtitle:
        s.text(2.0, 5.65, 29.4, 1.3, [{'s': 'Subtitle', 'r': [(subtitle, None)]}])


PAD_LIMIT = 17.2  # por debajo del pie (17,55 cm)


def check_space(y, label='', limit=PAD_LIMIT):
    """Aviso si el contenido baja del límite del pie: el corte se ve en clase."""
    if y > limit:
        raise ValueError('%s se sale por abajo: %.2f cm > %.2f cm' % (label or 'bloque', y, limit))
    return y


def _card_need(s, w, title, body):
    """Alto que necesita una tarjeta: relleno, título, hueco y cuerpo."""
    th = block_h(s, [{'s': 'CardTitle', 'r': [(title, None)]}], w - 0.9)
    return 0.24 + th + 0.14 + block_h(s, body, w - 0.95) + 0.28


def card(s, x, y, w, h, title, body, pill='PillIndigo'):
    """Tarjeta blanca con barra de color, título y cuerpo en escala de aula.

    `h=None` (o menor que lo que pide el texto) ajusta la altura al contenido.
    Devuelve el borde inferior para encadenar el bloque siguiente.
    """
    need = _card_need(s, w, title, body)
    h = max(h or 0, need)
    th = block_h(s, [{'s': 'CardTitle', 'r': [(title, None)]}], w - 0.9)
    s.rect('CardW', x, y, w, h, desc='')
    s.rect(pill, x, y, 0.14, h, desc='')
    s.text(x + 0.45, y + 0.24, w - 0.9, th + 0.1, [{'s': 'CardTitle', 'r': [(title, None)]}])
    s.text(x + 0.45, y + 0.24 + th + 0.14, w - 0.95, h - 0.24 - th - 0.3, body)
    return y + h


def cards(s, y, specs, x0=2.0, w=9.6, gap=0.5, limit=PAD_LIMIT):
    """Fila de tarjetas de la misma altura; `specs` = (título, cuerpo[, píldora]).

    Devuelve el borde inferior de la fila.
    """
    h = 0.0
    for sp in specs:
        h = max(h, _card_need(s, w, sp[0], sp[1]))
    x = x0
    for sp in specs:
        pill = sp[2] if len(sp) > 2 else 'PillIndigo'
        card(s, x, y, w, h, sp[0], sp[1], pill)
        x += w + gap
    return check_space(y + h, 'fila de tarjetas', limit)


def band(s, y, h, items, x=2.0, w=29.8, limit=PAD_LIMIT):
    """Banda gris con uno o varios párrafos de runs, en escala de aula.

    La altura se ajusta al texto y se devuelve el borde inferior.
    """
    need = block_h(s, items, w - 0.9) + 0.5
    h = max(h or 0, need)
    s.rect('CardBg', x, y, w, h, desc='')
    s.text(x + 0.45, y + 0.24, w - 0.9, h - 0.36, items)
    return check_space(y + h, 'banda', limit)
