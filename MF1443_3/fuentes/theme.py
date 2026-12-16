"""Estilos, colores y componentes compartidos por los generadores de diapositivas.

Copia para el MF1443_3 del tema del MF1442_3: misma rejilla (barra de color a la izquierda,
antetítulo, título grande y contenido en tarjetas o tablas) y misma paleta que el sitio HTML,
para que la presentación y la teoría publicada se reconozcan como la misma familia.

Las formas decorativas se declaran con `desc=''` (texto alternativo vacío = decorativa); así
`check_deck.py` puede distinguirlas de las que necesitan descripción.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from deck import Deck, INK, GREY, LINE, CARDBG  # noqa: F401  (se reexportan)

INDIGO, TEAL, MAGENTA, AMBER = '#3B34C7', '#00958C', '#D6218C', '#F2A20C'
PAPER = '#FBFAFF'


def build():
    """Devuelve un `Deck` con todos los estilos del módulo ya declarados."""
    d = Deck()
    d.ensure_frames()

    # --- párrafos ---
    d.para('Kicker', 10, TEAL, bold=True, after=0.2)
    d.para('Title', 26, INK, bold=True, after=0.15, line=105)
    d.para('TitleBig', 33, '#FFFFFF', bold=True, after=0.2, line=105)
    d.para('Subtitle', 12.5, GREY, after=0.1)
    d.para('SubLight', 12.5, '#C9C7DE', after=0.1)
    d.para('H2', 15, INK, bold=True, after=0.12)
    d.para('Body', 12, INK, after=0.14, line=125)
    d.para('BodyS', 11, INK, after=0.12, line=125)
    d.para('Small', 10, GREY, after=0.1, line=120)
    d.para('Tiny', 9, GREY, after=0.05)
    d.para('Footer', 9, GREY, after=0)
    d.para('CardTitle', 12, INK, bold=True, after=0.05)
    d.para('CardBody', 10.5, GREY, after=0.1, line=125)
    d.para('BigNum', 26, INDIGO, bold=True, after=0)
    d.para('BigNumS', 23, INDIGO, bold=True, after=0)
    d.para('KpiLabel', 10, GREY, bold=False, after=0)
    d.para('PillText', 9.5, '#FFFFFF', bold=True, after=0)
    d.para('CellText', 10, INK, after=0, line=110)
    d.para('CellTextB', 10, INK, bold=True, after=0, line=110)
    d.para('CellHeadText', 9.5, '#FFFFFF', bold=True, after=0)
    d.para('CellSm', 9.5, INK, after=0, line=105)
    d.para('CellSmHead', 9.5, '#FFFFFF', bold=True, after=0)

    # --- spans ---
    d.tstyle('AccentSpan', 11, INDIGO, bold=True)
    d.tstyle('TealSpan', 11, TEAL, bold=True)
    d.tstyle('WhiteSpan', 12, '#FFFFFF', bold=True)
    d.tstyle('BigWhite', 33, '#FFFFFF', bold=True)
    d.tstyle('ArrowSpan', 18, INDIGO, bold=True)
    # Enlaces: el tamaño casa con el párrafo donde van (Small 10 pt, CardBody 10.5 pt).
    d.tstyle('LinkSm', 10, INDIGO, bold=True, underline=True)
    d.tstyle('LinkCard', 10.5, INDIGO, bold=True, underline=True)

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
    """Barra lateral, antetítulo, título y (opcional) subtítulo de una diapositiva."""
    s.rect('Accent', 0, 0, 0.45, 19.05, name='barra-lateral', desc='')
    s.text(2.0, 1.7, 29.0, 0.9, [{'s': 'Kicker', 'r': [(kicker, None)]}])
    s.text(2.0, 2.3, 29.6, 2.9, [{'s': 'Title', 'r': [(title, None)]}])
    if subtitle:
        s.text(2.0, 4.9, 28.0, 1.0, [{'s': 'Subtitle', 'r': [(subtitle, None)]}])


def card(s, x, y, w, h, title, body, pill='PillIndigo'):
    """Tarjeta blanca con barra de color, título y cuerpo (lista o párrafos)."""
    s.rect('CardW', x, y, w, h, desc='')
    s.rect(pill, x, y, 0.14, h, desc='')
    s.text(x + 0.45, y + 0.3, w - 0.9, 0.8, [{'s': 'CardTitle', 'r': [(title, None)]}])
    s.text(x + 0.45, y + 1.15, w - 0.95, h - 1.35, body)


def kpi(s, x, y, w, num, label, color='BigNum'):
    """Cifra grande con etiqueta, para portadas de datos y cierres."""
    s.rect('CardW', x, y, w, 2.9, desc='')
    s.text(x + 0.4, y + 0.35, w - 0.8, 1.4, [{'s': color, 'r': [(num, None)]}])
    s.text(x + 0.4, y + 1.85, w - 0.8, 0.8, [{'s': 'KpiLabel', 'r': [(label, None)]}])
