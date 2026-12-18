"""Generador de presentaciones en OpenDocument plano (.fodp).

Versión del MF1443_3 del generador que ya usa el MF1442_3. La API de formas,
texto, tablas y rejillas es idéntica; añade tres cosas que hacen falta para
entregar un .pptx defendible:

1. Metadatos (`Deck.meta`): título, autoría, materia, descripción y palabras
   clave. LibreOffice los traslada a `docProps/core.xml` al exportar.
2. Notas del orador (`Slide.notes`): se convierten en notas reales de
   PowerPoint (`ppt/notesSlides/`) al pasar por `soffice`.
3. Texto alternativo (`desc=`): LibreOffice NO lo exporta al .pptx, así que se
guarda en un `.alt.json` gemelo que `postprocess_pptx.py` inyecta después.
4. Animaciones de entrada (`Slide.animate` / `Slide.animate_since`): se guardan
   en un `.anim.json` gemelo que `postprocess_pptx.py --animate` convierte en
   el `p:timing` nativo de PowerPoint (fade, wipes y fade-up).

Uso mínimo:

    from deck import Slide
    from theme import build, head
    d = build()
    d.meta(title='…', author='…', subject='…')
    s = Slide(d, 'Portada')
    head(s, '00 · UNIDAD', 'Título', 'Subtítulo')
    s.notes('Lo que dirías en voz alta.')
    d.save('presentacion.fodp')
    d.save_alt('presentacion.alt.json')
"""
import base64
import json

from lxml import etree

NS = {
    'office': 'urn:oasis:names:tc:opendocument:xmlns:office:1.0',
    'style': 'urn:oasis:names:tc:opendocument:xmlns:style:1.0',
    'text': 'urn:oasis:names:tc:opendocument:xmlns:text:1.0',
    'draw': 'urn:oasis:names:tc:opendocument:xmlns:drawing:1.0',
    'presentation': 'urn:oasis:names:tc:opendocument:xmlns:presentation:1.0',
    'svg': 'urn:oasis:names:tc:opendocument:xmlns:svg-compatible:1.0',
    'fo': 'urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0',
    'table': 'urn:oasis:names:tc:opendocument:xmlns:table:1.0',
    'xlink': 'http://www.w3.org/1999/xlink',
    'dc': 'http://purl.org/dc/elements/1.1/',
    'meta': 'urn:oasis:names:tc:opendocument:xmlns:meta:1.0',
}
FONT = 'Liberation Sans'
INK = '#16152B'
GREY = '#5A5872'
LINE = '#E3E1F0'
CARDBG = '#F6F5FB'

W, H = 33.867, 19.05  # cm, 16:9


def q(pre, tag):
    return '{%s}%s' % (NS[pre], tag)


def el(parent, pre, tag, **attrs):
    e = etree.SubElement(parent, q(pre, tag))
    for k, v in attrs.items():
        p, n = k.split('__')
        e.set(q(p, n.replace('_', '-')), str(v))
    return e


class Deck:
    def __init__(self, list_sizes=(13, 12)):
        """`list_sizes` es el cuerpo de la viñeta de nivel 1 y 2.

        Los 13/12 pt por defecto son los del tema de estudio. El tema de
        proyección (`theme_aula.py`) sube la viñeta a la escala del cuerpo para
        que no quede un punto diminuto al lado de un texto de 24 pt.
        """
        self.root = etree.Element(q('office', 'document'), nsmap=NS)
        self.root.set(q('office', 'version'), '1.2')
        self.root.set(q('office', 'mimetype'), 'application/vnd.oasis.opendocument.presentation')
        # El orden de hijos que exige ODF: meta, font-face-decls, styles…
        self.meta_el = el(self.root, 'office', 'meta')
        self.alt = {}
        self.anim = {}
        ff = el(self.root, 'office', 'font-face-decls')
        for name in (FONT,):
            el(ff, 'style', 'font-face', style__name=name,
               svg__font_family="'%s'" % name, style__font_family_generic='swiss',
               style__font_pitch='variable')
        self.common = el(self.root, 'office', 'styles')
        self.auto = el(self.root, 'office', 'automatic-styles')
        pl = el(self.auto, 'style', 'page-layout', style__name='pm1')
        el(pl, 'style', 'page-layout-properties',
           fo__page_width='%scm' % W, fo__page_height='%scm' % H,
           style__print_orientation='landscape',
           fo__margin_top='0cm', fo__margin_bottom='0cm',
           fo__margin_left='0cm', fo__margin_right='0cm')
        el(pl, 'style', 'drawing-page-properties', draw__fill='solid',
           draw__fill_color='#FFFFFF')
        self.para_styles = {}
        self.text_styles = {}
        self.graphic_styles = {}
        self.cell_styles = {}
        ls = el(self.auto, 'text', 'list-style', style__name='LB')
        for lvl in (1, 2):
            b = el(ls, 'text', 'list-level-style-bullet', text__level=str(lvl),
                   text__bullet_char='•' if lvl == 1 else '–')
            el(b, 'style', 'list-level-properties',
               text__space_before='%scm' % (0.55 if lvl == 1 else 1.1),
               text__min_label_width='0.5cm',
               fo__text_align='left')
            el(b, 'style', 'text-properties', fo__font_size='%spt' % list_sizes[lvl - 1],
               fo__color='#3B34C7')
        body = el(self.root, 'office', 'body')
        ms = etree.Element(q('office', 'master-styles'))
        self.root.insert(list(self.root).index(body), ms)
        el(ms, 'style', 'master-page', style__name='Default', style__page_layout_name='pm1')
        self.pres = el(body, 'office', 'presentation')

    # ---------- metadatos ----------
    def meta(self, title='', author='', subject='', description='', keywords=''):
        """Metadatos que LibreOffice exporta a docProps/core.xml."""
        for pre, tag, value in (
                ('dc', 'title', title),
                ('dc', 'creator', author),
                ('meta', 'initial-creator', author),
                ('dc', 'subject', subject),
                ('dc', 'description', description),
                ('meta', 'keyword', keywords)):
            if value:
                el(self.meta_el, pre, tag).text = value
        return self

    # ---------- estilos ----------
    def para(self, name, size=13, color=INK, bold=False, italic=False,
             align='start', before=0, after=0.1, line=None):
        s = el(self.auto, 'style', 'style', style__name=name, style__family='paragraph')
        el(s, 'style', 'paragraph-properties', fo__text_align=align,
           fo__margin_top='%scm' % before, fo__margin_bottom='%scm' % after,
           fo__line_height='%s%%' % (line or 120))
        el(s, 'style', 'text-properties', style__font_name=FONT,
           fo__font_size='%spt' % size, fo__color=color,
           fo__font_weight='bold' if bold else 'normal',
           fo__font_style='italic' if italic else 'normal')
        self.para_styles[name] = s
        return name

    def graphic(self, name, fill=None, stroke=None, radius=None):
        s = el(self.common, 'style', 'style', style__name=name, style__family='graphic')
        props = el(s, 'style', 'graphic-properties',
                  draw__fill='solid' if fill else 'none',
                  draw__fill_color=fill or '#FFFFFF',
                  draw__stroke='solid' if stroke else 'none',
                  draw__stroke_color=stroke or '#000000',
                  draw__shadow='none')
        if stroke:
            props.set(q('draw', 'stroke-width'), '0.03cm')
        if radius:
            props.set(q('draw', 'corner-radius'), radius)
        self.graphic_styles[name] = s
        return name

    def tstyle(self, name, size=None, color=None, bold=False, italic=False,
               underline=False):
        s = el(self.auto, 'style', 'style', style__name=name, style__family='text')
        props = el(s, 'style', 'text-properties',
                   style__font_name=FONT,
                   fo__font_size='%spt' % size if size else '12pt',
                   fo__color=color or INK,
                   fo__font_weight='bold' if bold else 'normal',
                   fo__font_style='italic' if italic else 'normal')
        if underline:
            props.set(q('style', 'text-underline-style'), 'solid')
            props.set(q('style', 'text-underline-width'), 'auto')
            props.set(q('style', 'text-underline-color'), 'font-color')
        self.text_styles[name] = s
        return name

    def cell(self, name, bg=None, border=LINE, bold=False, size=10.5, color=INK, align='start'):
        s = el(self.common, 'style', 'style', style__name=name, style__family='table-cell')
        props = el(s, 'style', 'table-cell-properties',
                   fo__background_color=bg or '#FFFFFF',
                   fo__padding='0.14cm')
        if border:
            props.set(q('fo', 'border'), '0.02cm solid %s' % border)
        self.cell_styles[name] = s
        return name

    # ---------- estilos de marco ----------
    def ensure_frames(self):
        for name, anchor in (('frTop', 'top'), ('frMid', 'middle'), ('frBot', 'bottom')):
            s = el(self.common, 'style', 'style', style__name=name, style__family='graphic')
            el(s, 'style', 'graphic-properties', draw__fill='none', draw__stroke='none',
               draw__textarea_vertical_align=anchor)
        return self

    def column(self, name, width):
        s = el(self.auto, 'style', 'style', style__name=name, style__family='table-column')
        el(s, 'style', 'table-column-properties', style__column_width='%scm' % width)
        return name

    # ---------- guardado ----------
    def save(self, path):
        data = etree.tostring(self.root, xml_declaration=True, encoding='UTF-8', pretty_print=True)
        with open(path, 'wb') as f:
            f.write(data)
        return path

    def save_alt(self, path):
        """Escribe el mapa de texto alternativo que consume postprocess_pptx.py."""
        data = {'slides': [self.alt[k] for k in sorted(self.alt)]}
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
        return path

    def save_anim(self, path):
        """Escribe el mapa de animaciones de entrada que consume postprocess_pptx.py."""
        slides = []
        for k in sorted(self.anim):
            if self.anim[k]['effects']:
                slides.append({'slide': k, 'name': self.anim[k]['name'],
                               'effects': self.anim[k]['effects']})
        with open(path, 'w', encoding='utf-8') as f:
            json.dump({'slides': slides}, f, ensure_ascii=False, indent=1)
        return path


class Slide:
    n = 0

    def __init__(self, deck, name=None):
        Slide.n += 1
        self.deck = deck
        self.name = name or 'S%d' % Slide.n
        self.page = el(deck.pres, 'draw', 'page', draw__name=self.name,
                       draw__master_page_name='Default')
        self.n = Slide.n
        self._k = 0
        # LibreOffice no exporta el nombre de la diapositiva al .pptx: el mapa
        # de texto alternativo se indexa por número de diapositiva.
        self.alt = deck.alt.setdefault(self.n, {'name': self.name, 'shapes': {}})
        self.anim = deck.anim.setdefault(self.n, {'name': self.name, 'effects': []})
        self.created = []

    # ---------- utilidades internas ----------
    def _name(self, prefix, name):
        self._k += 1
        out = name or '%s%d' % (prefix, self._k)
        self.created.append(out)
        return out

    def _alt(self, name, desc):
        if desc is not None:
            self.alt['shapes'][name] = desc

    # ---------- animaciones de entrada ----------
    def mark(self):
        """Marca de posición: `animate_since` anima lo creado a partir de aquí."""
        return len(self.created)

    def animate(self, name, effect='fade', delay=0, dur=500):
        """Declara una animación de entrada para una forma (o lista de formas).

        `effect`: `fade`, `fade-up`, `wipe-up`, `wipe-down`, `wipe-left`,
        `wipe-right`. `delay` y `dur` en milisegundos. Se aplica en
        `postprocess_pptx.py --animate` sobre el `.anim.json` gemelo.
        """
        names = [name] if isinstance(name, str) else list(name)
        for n in names:
            self.anim['effects'].append({'name': n, 'effect': effect,
                                         'delay': int(delay), 'dur': int(dur)})
        return self

    def animate_since(self, mark, effect='fade', delay=0, dur=500, step=0):
        """Anima todas las formas creadas después de `mark()`.

        `step` añade milisegundos extra a cada forma, para escalonar un grupo.
        """
        for i, name in enumerate(self.created[mark:]):
            self.animate(name, effect, delay + i * step, dur)
        return self

    # ---------- formas ----------
    def rect(self, style, x, y, w, h, name=None, desc=None):
        """Rectángulo. `desc=''` lo declara decorativo; `desc='…'` le pone alt."""
        name = self._name('r', name)
        el(self.page, 'draw', 'rect', draw__style_name=style, draw__name=name,
           svg__x='%scm' % x, svg__y='%scm' % y,
           svg__width='%scm' % w, svg__height='%scm' % h)
        self._alt(name, desc)
        return name

    def ellipse(self, style, x, y, w, h, name=None, desc=None):
        """Elipse (un círculo si `w` y `h` coinciden), para manchas pastel.

        Se exporta como forma de Office igual que `rect`, así que `desc=''` la
        declara decorativa y `desc='…'` le pone texto alternativo.
        """
        name = self._name('e', name)
        el(self.page, 'draw', 'ellipse', draw__style_name=style, draw__name=name,
           svg__x='%scm' % x, svg__y='%scm' % y,
           svg__width='%scm' % w, svg__height='%scm' % h)
        self._alt(name, desc)
        return name

    def text(self, x, y, w, h, items, anchor='frTop', name=None, desc=None):
        name = self._name('t', name)
        fr = el(self.page, 'draw', 'frame', draw__style_name=anchor,
                draw__name=name, svg__x='%scm' % x, svg__y='%scm' % y,
                svg__width='%scm' % w, svg__height='%scm' % h)
        box = el(fr, 'draw', 'text-box')
        self._fill(box, items)
        self._alt(name, desc)
        return name

    def _fill(self, parent, items):
        for it in items:
            if it.get('t') == 'ul':
                lst = el(parent, 'text', 'list', text__style_name='LB')
                for sub in it['items']:
                    li = el(lst, 'text', 'list-item')
                    p = el(li, 'text', 'p', text__style_name=sub.get('s', 'Body'))
                    self._spans(p, sub['r'])
            else:
                p = el(parent, 'text', 'p', text__style_name=it.get('s', 'Body'))
                self._spans(p, it['r'])

    @staticmethod
    def _spans(p, runs):
        for run in runs:
            text, sty = run[0], run[1]
            href = run[2] if len(run) > 2 else None
            if href:
                # Tercer elemento = URL: el tramo se convierte en enlace. En
                # .fodp es `text:a`; soffice lo exporta como hipervínculo real.
                # Ojo: soffice ignora el estilo puesto en `text:a` y pierde el
                # enlace si `text:a` solo contiene un `text:span`. Por eso el
                # enlace va dentro del span, con el texto directamente en `text:a`.
                holder = p
                if sty:
                    holder = el(p, 'text', 'span', text__style_name=sty)
                a = el(holder, 'text', 'a', xlink__type='simple', xlink__href=href)
                a.text = text
            elif sty:
                sp = el(p, 'text', 'span', text__style_name=sty)
                sp.text = text
            else:
                # Sin span: el texto va al parrafo si aun no hay hijos, o al
                # ultimo span como cola. Con dos tramos sin estilo seguidos el
                # parrafo no tiene hijos pero si texto, y hay que concatenar.
                if len(p) == 0:
                    p.text = (p.text or '') + text
                else:
                    p[-1].tail = (p[-1].tail or '') + text

    # ---------- imágenes ----------
    def image(self, path, x, y, w, h, name=None, desc=None):
        """Imagen incrustada en el .fodp (PNG, JPEG o GIF animado).

        `soffice` la exporta a `ppt/media/` al convertir a .pptx, así que no
        depende de que el archivo original siga estando en la misma ruta.
        `desc=''` la declara decorativa; `desc='…'` le pone texto alternativo.
        """
        name = self._name('img', name)
        fr = el(self.page, 'draw', 'frame', draw__style_name='frTop',
                draw__name=name, svg__x='%scm' % x, svg__y='%scm' % y,
                svg__width='%scm' % w, svg__height='%scm' % h)
        img = el(fr, 'draw', 'image', xlink__type='simple',
                 xlink__show='embed', xlink__actuate='onLoad', xlink__href='')
        with open(path, 'rb') as fh:
            data = base64.b64encode(fh.read()).decode('ascii')
        bd = el(img, 'office', 'binary-data')
        bd.text = data
        self._alt(name, desc)
        return name

    # ---------- notas del orador ----------
    def notes(self, text):
        """Notas que `soffice` convierte en ppt/notesSlides/notesSlideN.xml."""
        notes = el(self.page, 'presentation', 'notes')
        frame = el(notes, 'draw', 'frame', presentation__class='notes',
                   presentation__placeholder='true', draw__layer='layout',
                   svg__x='2cm', svg__y='1.5cm', svg__width='29cm', svg__height='16cm')
        box = el(frame, 'draw', 'text-box')
        for line in text.strip().splitlines():
            p = el(box, 'text', 'p', text__style_name='Body')
            p.text = line.strip()
        return self

    # ---------- tablas y rejillas ----------
    def table(self, x, y, w, rows, col_w, head=True, name=None, row_h=None, desc=None):
        name = self._name('tab', name)
        fr = el(self.page, 'draw', 'frame', draw__style_name='frTop',
                draw__name=name, svg__x='%scm' % x, svg__y='%scm' % y,
                svg__width='%scm' % w,
                svg__height='%scm' % ((row_h or 1.0) * len(rows)))
        t = el(fr, 'table', 'table', table__name='T%d' % self.n)
        for i, cw in enumerate(col_w):
            cn = 'c%d_%d' % (self.n, i)
            self.deck.column(cn, cw)
            el(t, 'table', 'table-column', table__style_name=cn)
        for row in rows:
            tr = el(t, 'table', 'table-row')
            for cell in row:
                text, cstyle = cell[0], cell[1]
                pstyle = cell[2] if len(cell) > 2 else 'CellText'
                tc = el(tr, 'table', 'table-cell', table__style_name=cstyle)
                p = el(tc, 'text', 'p', text__style_name=pstyle)
                p.text = text
        self._alt(name, desc)
        return name

    def grid(self, x, y, col_w, rows, row_h=0.92, head=True, name='g',
             head_bg='CellBgHead', body_bgs=('CellBgW', 'CellBgAlt'), pad=0.16,
             head_h=None):
        yy = y
        for ri, row in enumerate(rows):
            xx = x
            h = head_h if (head and ri == 0 and head_h) else row_h
            bg = head_bg if (head and ri == 0) else body_bgs[(ri - 1) % len(body_bgs)]
            for ci, cell in enumerate(row):
                text, pstyle = cell[0], cell[1] if len(cell) > 1 else 'CellText'
                w = col_w[ci]
                self.rect(bg, xx, yy, w, h, name='%s-c%d-%d' % (name, ri, ci), desc='')
                # Una casilla sin texto es decorativa: se declara para que la
                # auditoría no la cuente como forma sin texto alternativo.
                self.text(xx + pad, yy + 0.13, w - 2 * pad, h - 0.2,
                          [{'s': pstyle, 'r': [(text, None)]}],
                          name='%s-t%d-%d' % (name, ri, ci),
                          desc='' if not text else None)
                xx += w
            yy += h
        return yy

    def footer(self, left, right):
        self.text(2.0, 17.55, 22.0, 0.9, [{'s': 'Footer', 'r': [(left, None)]}],
                  name='pie-izq')
        self.text(26.0, 17.55, 6.0, 0.9, [{'s': 'Footer', 'r': [(right, None)]}],
                  name='pie-der')
        return self
