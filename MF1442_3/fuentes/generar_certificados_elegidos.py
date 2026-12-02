"""Genera la entrega «Dos certificados de profesionalidad» del MF1442_3.

Escribe un .fodt (documento plano de LibreOffice) que después se convierte a
.pdf y .docx con soffice. Usa docgen.py, el mismo generador que la plantilla de
maquetación del módulo, y añade tres piezas que aquélla no necesitaba:
tarjetas con fondo pastel, filas de indicadores y un pie de página con
«Página X de Y».

Uso:
    cd MF1442_3/fuentes
    python3 generar_certificados_elegidos.py
    soffice --headless --convert-to pdf --outdir .. certificados_profesionalidad_elegidos.fodt

Los datos de los certificados (denominación, nivel, RD, UC, MF, UF y horas)
están tomados de las fichas oficiales de
/home/vik/Desarrollo/Certificados_profesionalidad_informatica/ y no se
inventan: si cambias una cifra, cámbiala también en el texto justificativo.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docgen import Doc, INK, GREY, INDIGO, TEAL, el, q  # noqa: E402

# ---------- paleta (la misma del portfolio, en versión clara) ----------
PAPER = '#FBF7F0'
INK2 = '#3F4A5E'
INK3 = '#6E7789'
LINE = '#E6DCCB'
TINT_INDIGO = '#EDECFB'
TINT_TEAL = '#E1F4F2'
TINT_AMBER = '#FDF1DC'
TINT_MAGENTA = '#FCE9F4'
TINT_GREY = '#F4F1EA'
AMBER = '#8A5A00'
MAGENTA = '#9C1364'
GREEN = '#2F8F4E'
RED = '#C42B37'


# ---------- utilidades de maquetación ----------
def cell_style(d, name, bg=None, border='0.5pt solid %s' % LINE, pad='0.28cm'):
    s = el(d.auto, 'style', 'style', style__name=name, style__family='table-cell')
    props = el(s, 'style', 'table-cell-properties', fo__padding=pad,
               fo__vertical_align='top')
    if bg:
        props.set(q('fo', 'background-color'), bg)
    if border:
        props.set(q('fo', 'border'), border)
    return name


def _table(d, widths):
    d.n += 1
    t = el(d.text_el, 'table', 'table', table__name='T%d' % d.n,
           table__style_name='Table1')
    for i, w in enumerate(widths):
        cn = 'co%d_%d' % (d.n, i)
        d.colstyle(cn, w)
        el(t, 'table', 'table-column', table__style_name=cn)
    return t


def columns(d, specs, widths=None):
    """Fila de tarjetas: (estilo_de_celda, [(estilo_de_párrafo, texto), ...])."""
    if widths is None:
        widths = [round(17.0 / len(specs), 3)] * len(specs)
    t = _table(d, widths)
    tr = el(t, 'table', 'table-row', table__style_name='RowKeep')
    for st, paras in specs:
        tc = el(tr, 'table', 'table-cell', table__style_name=st,
                office__value_type='string')
        for style, text in paras:
            p = el(tc, 'text', 'p', text__style_name=style)
            d._runs(p, text)


def md_table(rows, widths, head=True, cell='TableCellP', headcell='TableHeadP',
             row_styles=None):
    """Tabla con filas que no se parten entre páginas.

    row_styles: dict {índice_de_fila: estilo_de_celda} para resaltar filas.
    """
    t = _table(d, widths)
    for ri, row in enumerate(rows):
        tr = el(t, 'table', 'table-row', table__style_name='RowKeep')
        ishead = head and ri == 0
        st = 'CellHead' if ishead else (row_styles or {}).get(ri, 'Cell')
        for c in row:
            tc = el(tr, 'table', 'table-cell', table__style_name=st,
                    office__value_type='string')
            p = el(tc, 'text', 'p',
                   text__style_name=headcell if ishead else cell)
            d._runs(p, c)


def row_style(d, name='RowKeep'):
    s = el(d.styles, 'style', 'style', style__name=name, style__family='table-row')
    el(s, 'style', 'table-row-properties', fo__keep_together='always')
    return name


def tight_pages(d, top='1.65cm', bottom='1.6cm', side='1.9cm'):
    for pl in d.auto.iter(q('style', 'page-layout-properties')):
        pl.set(q('fo', 'margin-top'), top)
        pl.set(q('fo', 'margin-bottom'), bottom)
        pl.set(q('fo', 'margin-left'), side)
        pl.set(q('fo', 'margin-right'), side)


def set_pad(d, name, pad):
    """Cambia el relleno de un estilo de celda ya registrado."""
    for s in d.auto.iter(q('style', 'style')):
        if s.get(q('style', 'name')) == name:
            for pr in s.iter(q('style', 'table-cell-properties')):
                pr.set(q('fo', 'padding'), pad)



def strip(d, style='StripIndigo', height='0.22cm'):
    """Filete horizontal de color (separador)."""
    t = _table(d, [17.0])
    tr = el(t, 'table', 'table-row', style__row_height=height)
    el(tr, 'table', 'table-cell', table__style_name=style)


def add_footer(d, left, right='Página '):
    """Pie de página con filete superior y «Página X de Y»."""
    s = el(d.styles, 'style', 'style', style__name='Footer', style__family='paragraph')
    pp = el(s, 'style', 'paragraph-properties',
            fo__border_top='0.5pt solid %s' % LINE,
            fo__padding_top='0.12cm', fo__margin_top='0.35cm')
    tabs = el(pp, 'style', 'tab-stops')
    el(tabs, 'style', 'tab-stop', style__position='17cm', style__type='right')
    el(s, 'style', 'text-properties', style__font_name='Liberation Sans',
       fo__font_size='7.6pt', fo__color=INK3)

    mp = d.root.find(q('office', 'master-styles'))[0]
    ft = el(mp, 'style', 'footer')
    p = el(ft, 'text', 'p', text__style_name='Footer')
    p.text = left
    el(p, 'text', 'tab')
    p[-1].tail = right
    pn = el(p, 'text', 'page-number')
    pn.set(q('text', 'select-page'), 'current')
    pn.text = '1'
    pn.tail = ' de '
    pc = el(p, 'text', 'page-count')
    pc.text = '9'


# ---------- documento ----------
d = Doc()
d.setup()

d.para('Kicker', 7.7, TEAL, bold=True, after=0.2, line=116)
d.para('Kicker2', 7.7, TEAL, bold=True, before=0.8, after=0.2, line=116)
d.para('H1', 17.5, INK, bold=True, after=0.18, line=108)
d.para('CoverTitle', 20.5, INK, bold=True, after=0.2, line=105)
d.para('CoverSub', 10.0, INK2, after=0.2, line=130)
d.para('H2', 11.4, INDIGO, bold=True, before=0.44, after=0.18,
       border_bottom='0.05cm solid #3B34C7')
d.para('H3', 9.9, INK, bold=True, before=0.2, after=0.08)
d.para('Sub', 9.2, GREY, after=0.2, line=126)
d.para('Body', 9.7, INK, after=0.12, line=134)
d.para('BodyTight', 9.7, INK, after=0.06, line=122)
d.para('Small', 8.1, GREY, after=0.1, line=122)
d.para('SmallTight', 7.7, GREY, after=0.06, line=118)
d.para('MiniHead', 9.1, INDIGO, bold=True, before=0.2, after=0.06)
d.para('CardTitle', 9.9, INK, bold=True, after=0.08, line=114)
d.para('CardBody', 8.6, INK2, after=0.06, line=122)
d.para('CardCode', 7.5, INK3, after=0.06, line=112)
d.para('CardBig', 13.8, INDIGO, bold=True, after=0.03, line=108)
d.para('KpiNum', 15.2, INDIGO, bold=True, after=0, line=106)
d.para('KpiLbl', 7.0, INK3, after=0, line=114)
d.para('Note', 8.35, '#4A4860', after=0.28, line=126, bg='#F6F5FB',
       border_left='0.12cm solid #3B34C7')
d.para('NoteAmber', 8.35, '#5B3D00', after=0.26, line=126, bg=TINT_AMBER,
       border_left='0.12cm solid #F2A20C')
d.para('Quote', 9.1, INDIGO, italic=True, after=0.14, line=124)
d.para('TableHeadP', 7.9, '#FFFFFF', bold=True, after=0, line=110)
d.para('TableCellP', 8.1, INK, after=0, line=112)
d.para('TableBodyP', 8.1, INK2, after=0, line=112)
d.para('PB', 9, INK, after=0, brk=True)

d.tstyle('PhSpan', None, '#7C7A96')
d.cellstyle('Cell', '#FFFFFF')
d.cellstyle('CellHead', '#16152B', border='0.02cm solid #16152B')
d.cellstyle('CellSoft', TINT_GREY)

cell_style(d, 'StripIndigo', INDIGO, border=None, pad='0cm')
cell_style(d, 'StripTeal', TEAL, border=None, pad='0cm')
cell_style(d, 'CardIndigo', TINT_INDIGO, border='0.6pt solid #C9C6F2', pad='0.34cm')
cell_style(d, 'CardTeal', TINT_TEAL, border='0.6pt solid #A9DCD7', pad='0.34cm')
cell_style(d, 'CardAmber', TINT_AMBER, border='0.6pt solid #EBD3A3', pad='0.34cm')
cell_style(d, 'CardMagenta', TINT_MAGENTA, border='0.6pt solid #F2C0DC', pad='0.34cm')
cell_style(d, 'CardGrey', TINT_GREY, border='0.6pt solid #E3DCCB', pad='0.34cm')
cell_style(d, 'CardFlush', PAPER, border=None, pad='0.34cm')
cell_style(d, 'Gap', '#FFFFFF', border=None, pad='0cm')
cell_style(d, 'Kpi', TINT_INDIGO, border='0.6pt solid #DCD9F7', pad='0.24cm')
cell_style(d, 'KpiTeal', TINT_TEAL, border='0.6pt solid #C3E6E2', pad='0.24cm')
cell_style(d, 'OkCell', '#E7F5E9', border='0.6pt solid #BFE3C6', pad='0.18cm')
cell_style(d, 'NoCell', '#FCE9EA', border='0.6pt solid #F3C7CB', pad='0.18cm')
cell_style(d, 'OkRow', '#F1FAF2', border='0.5pt solid %s' % LINE, pad='0.09cm 0.14cm')

row_style(d)
tight_pages(d)
set_pad(d, 'Cell', '0.09cm 0.14cm')
set_pad(d, 'CellHead', '0.09cm 0.14cm')


add_footer(d, 'SSCE0110 · MF1442_3 · Dos certificados de profesionalidad · '
              'A.j. Fuentes · 01/12/2026')

# ============================================================
# PÁGINA 1 · PORTADA
# ============================================================
d.p('SSCE0110 · MF1442_3 · UC1442_3 · ENTREGA DE CERTIFICADOS', 'Kicker')
columns(d, [('CardIndigo', [
    ('CardCode', 'ELECCIÓN JUSTIFICADA · 01/12/2026'),
    ('CoverTitle', 'Dos certificados de profesionalidad\npara mi perfil'),
    ('CoverSub', 'Cuáles elijo como referente formativo, por qué estos dos y no otros, '
                 'qué unidad de competencia respalda cada uno y con qué evidencias pienso '
                 'defenderlo ante el centro.'),
])], widths=[17.0])

d.p('La elección, en tres cifras', 'H3')
columns(d, [
    ('Kpi', [('KpiNum', '2'), ('KpiLbl', 'CERTIFICADOS · LOS DOS DE NIVEL 3')]),
    ('Gap', [('KpiLbl', '')]),
    ('KpiTeal', [('KpiNum', '1.090'), ('KpiLbl', 'HORAS EN CONJUNTO')]),
    ('Gap', [('KpiLbl', '')]),
    ('Kpi', [('KpiNum', '8'), ('KpiLbl', 'UC DE NIVEL 3 IMPLICADAS')]),
], widths=[5.2, 0.5, 5.2, 0.5, 5.2])

columns(d, [
    ('CardTeal', [
        ('CardCode', 'CERTIFICADO 1 · PERFIL LABORAL · 590 H'),
        ('CardBig', 'IFCD0210'),
        ('CardTitle', 'Desarrollo de aplicaciones con\ntecnologías web'),
        ('CardBody', 'Nivel 3 · Real Decreto 1531/2011 · Familia Informática y '
                     'Comunicaciones (área IFCD). Es lo que hago cada día: cliente, '
                     'servidor e implantación.'),
    ]),
    ('Gap', [('CardBody', '')]),
    ('CardAmber', [
        ('CardCode', 'CERTIFICADO 2 · PERFIL FORMATIVO · 500 H'),
        ('CardBig', 'IFCT0109'),
        ('CardTitle', 'Seguridad informática'),
        ('CardBody', 'Nivel 3 · Real Decreto 686/2011 · Familia Informática y '
                     'Comunicaciones (área IFCT). Lo tengo acreditado completo: '
                     'cinco unidades de competencia.'),
    ]),
], widths=[8.25, 0.5, 8.25])

md_table([
    ['Dato', 'Contenido'],
    ['Autor', 'A.j. Fuentes'],
    ['Centro', 'CEFI Formación S.L. · Pol. Ind. Los Taranjales II, 58 · Almonte (Huelva)'],
    ['Módulo y fechas', 'MF1442_3 · Programación didáctica de acciones formativas para el empleo · 60 h · 24/11/2026 → 04/12/2026'],
    ['Entrega', 'Este documento + las dos fichas oficiales en PDF (carpeta MF1442_3/certificados/)'],
    ['Formato', 'A4 · PDF con texto seleccionable · original editable en .fodt y .docx'],
], [3.6, 13.4])

d.p('Cómo leer este documento', 'H3')
d.bullets([
    'Los apartados 1 y 2 describen el punto de partida y el baremo con el que decido; los apartados 4 y 5 son las dos fichas.',
    'Los apartados 6 y 7 explican por qué los dos funcionan juntos y por qué descarto los demás candidatos.',
    'Las horas, códigos y reales decretos están copiados de las fichas oficiales de la carpeta Certificados_profesionalidad_informatica; la página 9 trae la tabla con los 23 certificados.',
], 'BodyTight')



# ============================================================
# PÁGINA 2 · 1. PUNTO DE PARTIDA
# ============================================================
d.pagebreak()
d.p('01 · PUNTO DE PARTIDA', 'Kicker')
d.h2('Mi perfil, en las dos mitades que pide la tarea')

d.p('La tarea pide dos certificados «según el perfil formativo y el perfil laboral». No son lo mismo: el perfil '
    'formativo es lo que puedo demostrar con un título o un certificado; el perfil laboral es lo que puedo demostrar '
    'con trabajo real. El cruce de los dos decide qué puedo impartir mañana sin depender de nadie.', 'Body')

d.p('1.1 · Perfil formativo: lo que ya puedo acreditar', 'H3')
md_table([
    ['Acreditación', 'Nivel', 'Cualificación de referencia', 'Qué acredita', 'Estado'],
    ['SSCE0110 · Docencia de la formación profesional para el empleo', '3',
     'SSCE0110 (RD 1697/2011, anexo IV actualizado por RD 625/2013)',
     'Competencia docente para impartir formación para el empleo',
     'En curso · hasta 12/03/2027'],
    ['IFCT0109 · Seguridad informática', '3', 'IFC153_3 Seguridad informática',
     'Asegurar equipos, auditar redes y sistemas, responder a incidentes y proteger las comunicaciones',
     'Acreditado · completo'],
    ['IFCT0209 · Sistemas microinformáticos', '2', 'IFC078_2 Sistemas microinformáticos',
     'Instalar el software base, la red local y las aplicaciones, y dar soporte al usuario',
     'Acreditado · completo'],
], [4.2, 1.0, 3.9, 5.6, 2.3])

d.p('1.2 · Perfil laboral: lo que sé hacer y con qué lo demuestro', 'H3')
md_table([
    ['Ámbito', 'Qué hago', 'Con qué se demuestra', 'UC que respalda'],
    ['Desarrollo fullstack', 'Front con HTML, CSS y JavaScript; back con APIs y bases de datos; despliegue y puesta en producción',
     'Repositorios, proyectos entregados, contratos y facturas', 'UC0491_3 · UC0492_3 · UC0493_3'],
    ['Apps Android y Kotlin', 'Apps nativas, consumo de APIs, publicación y mantenimiento',
     'Apps publicadas, código y encargos de cliente', 'UC0227_3 (POO) y UC0491_3 (cliente)'],
    ['Ciberseguridad', 'Endurecimiento de equipos, auditoría, respuesta a incidentes y cifrado de comunicaciones',
     'IFCT0109 completo + informes y proyectos', 'UC0486_3 · UC0487_3 · UC0488_3 · UC0489_3'],
    ['Sistemas y soporte', 'Instalación, redes locales y atención a usuarios',
     'IFCT0209 completo + trabajo diario', 'UC0219_2 · UC0220_2 · UC0221_2 · UC0222_2'],
], [3.2, 5.8, 4.4, 3.6])

d.p('1.3 · La lectura que hago de mi propio perfil', 'H3')
d.p('Mi perfil tiene dos mitades que casi nunca vienen juntas: construyo software —web y móvil— y sé asegurarlo. La '
    'unidad de competencia que mejor defiendo no es una teoría: es el ciclo completo, desde el código del cliente hasta '
    'la respuesta a un incidente. La elección sale de ahí, no de una lista de títulos.', 'Body')
d.p('Lo que no tengo: no hay en mi carpeta ningún certificado específico de desarrollo móvil, porque la familia '
    'Informática y Comunicaciones no lo oferta; lo más cercano es IFCD0112 (objetos y bases de datos relacionales). '
    'Condiciona la elección del apartado 7.', 'NoteAmber')

# ============================================================
# PÁGINA 3 · 2. CRITERIOS + 3. ELECCIÓN
# ============================================================
d.pagebreak()
d.p('02 · CRITERIOS DE SELECCIÓN', 'Kicker')
d.h2('Con qué baremo elijo, antes de mirar los candidatos')

d.p('Seis criterios y un peso. El baremo está escrito antes de mirar la lista para que la elección no se adapte a la '
    'respuesta que me gusta: si un certificado no cumple el criterio, se cae, aunque el título suene bien.', 'Body')
md_table([
    ['#', 'Criterio', 'Qué mide', 'Peso'],
    ['1', 'Nivel y coherencia con el SSCE0110', 'Que el certificado sea de nivel 3, igual que la docencia que estoy certificando', '20 %'],
    ['2', 'Experiencia demostrable en cada módulo', 'Que pueda acreditar al menos un año en el ámbito de cada UC, no solo en una', '25 %'],
    ['3', 'Documentación disponible', 'Que las evidencias existan hoy: certificado, contratos, nóminas o proyectos', '15 %'],
    ['4', 'Demanda y empleabilidad', 'Que el sector pida ese perfil y el centro pueda llenar el grupo', '15 %'],
    ['5', 'Duración programable', 'Que quepa en una acción formativa real de FPE, no en un curso de dos años', '15 %'],
    ['6', 'Sinergia entre los dos', 'Que juntos formen un itinerario y no dos cajones sueltos', '10 %'],
], [0.8, 5.0, 9.4, 1.8])

d.p('03 · LA ELECCIÓN', 'Kicker2')
d.h2('IFCD0210 + IFCT0109: construir y asegurar')

md_table([
    ['', 'IFCD0210 · Desarrollo de aplicaciones con tecnologías web', 'IFCT0109 · Seguridad informática'],
    ['Nivel', '3', '3'],
    ['Norma', 'RD 1531/2011, de 31 de octubre (modificado por RD 628/2013)', 'RD 686/2011, de 13 de mayo (modificado por RD 628/2013)'],
    ['Cualificación', 'IFC154_3 Desarrollo de aplicaciones con tecnologías web', 'IFC153_3 Seguridad informática'],
    ['Horas', '510 h de módulos + 80 h de prácticas = 590 h', '420 h de módulos + 80 h de prácticas = 500 h'],
    ['Unidades de competencia', '3', '5'],
    ['Papel en mi itinerario', 'El oficio: lo que enseño a hacer', 'La garantía: lo que enseño a proteger'],
], [3.2, 7.0, 6.8])

d.p('Por qué estos dos y no otros, en tres frases', 'H3')
d.bullets([
    'Porque son los dos de nivel 3 en los que puedo cubrir todas sus UC con experiencia demostrable, no solo una parte.',
    'Porque uno cubre mi perfil laboral (fullstack) y el otro mi perfil formativo (seguridad ya certificada): la tarea pide las dos cosas y estos dos las cubren sin solaparse.',
    'Porque juntos suman 1.090 h y 8 UC en la misma familia, lo que permite un itinerario coherente en lugar de dos cursos inconexos.',
], 'BodyTight')
d.p('¿Por qué elijo un certificado que ya tengo? Porque la prescripción de formadores no premia tener títulos, premia '
    'demostrar experiencia en la unidad de competencia. Con IFCT0109 el riesgo documental es cero: tengo las cinco UC.',
    'Note')

# ============================================================
# PÁGINA 4 · 4. FICHA IFCD0210
# ============================================================
d.pagebreak()
d.p('04 · FICHA DEL CERTIFICADO 1', 'Kicker')
d.h2('IFCD0210 · Desarrollo de aplicaciones con tecnologías web')

columns(d, [('CardTeal', [
    ('CardCode', 'COMPETENCIA GENERAL · TEXTO DE LA FICHA OFICIAL'),
    ('CardBody', 'Desarrollar documentos y componentes software que constituyan aplicaciones informáticas en entornos '
                 'distribuidos utilizando tecnologías web, partiendo de un diseño técnico ya elaborado, realizando, '
                 'además, la verificación, documentación e implantación de los mismos.'),
])], widths=[17.0])

d.p('Datos del certificado', 'H3')
md_table([
    ['Dato', 'Contenido'],
    ['Nivel', '3 · Familia profesional Informática y Comunicaciones · Área IFCD'],
    ['Norma', 'RD 1531/2011, de 31 de octubre, modificado por el RD 628/2013, de 2 de agosto'],
    ['Cualificación de referencia', 'IFC154_3 Desarrollo de aplicaciones con tecnologías web (RD 1087/2005, de 16 de septiembre)'],
    ['Duración', '510 h de módulos formativos + 80 h de prácticas profesionales no laborales = 590 h'],
], [4.2, 12.8])

d.p('Unidades de competencia y evidencia que puedo presentar', 'H3')
md_table([
    ['UC', 'Denominación', 'Qué evidencia tengo hoy'],
    ['UC0491_3', 'Desarrollar elementos software en el entorno cliente',
     'Interfaces y aplicaciones web en producción; apps Android que consumen APIs'],
    ['UC0492_3', 'Desarrollar elementos software en el entorno servidor',
     'APIs, lógica de negocio y acceso a datos en proyectos entregados'],
    ['UC0493_3', 'Implementar, verificar y documentar aplicaciones web en entornos Internet, intranet y extranet',
     'Despliegues, entornos de prueba, documentación técnica y manuales de entrega'],
], [1.8, 8.0, 7.2])

d.p('Módulos formativos y unidades formativas', 'H3')
md_table([
    ['Módulo', 'Horas', 'Unidades formativas'],
    ['MF0491_3 · Programación web en el entorno cliente', '180',
     'UF1841 lenguajes de marcas (60) · UF1842 componentes y multimedia con lenguajes de guión (90) · UF1843 usabilidad y accesibilidad (30)'],
    ['MF0492_3 · Programación web en el entorno servidor', '240',
     'UF1844 aplicaciones web en servidor (90) · UF1845 acceso a datos (90) · UF1846 aplicaciones distribuidas (60)'],
    ['MF0493_3 · Implantación de aplicaciones web', '90', 'Módulo completo, sin unidades formativas'],
    ['MP0391 · Prácticas profesionales no laborales', '80', 'Módulo de prácticas'],
], [6.0, 1.2, 9.8])

d.p('Por qué lo elijo', 'H3')
d.bullets([
    'Es mi trabajo diario: la competencia general —cliente, servidor, verificación e implantación— describe mi jornada.',
    'Cubre las tres UC con proyectos que ya he entregado: no elijo una parte del certificado, lo cubro entero.',
    'Absorbe mi experiencia en móvil: Kotlin y Android son objetos y consumo de servicios, que encajan en UC0491_3 (y se refuerzan con la UF2404 de IFCD0112).',
    'Duración programable: 590 h frente a las 710 h de IFCD0112, cabe en un curso de FPE sin partirla.',
    'Es el certificado con más salida de la familia y el que más grupos puede llenar en un centro.',
], 'BodyTight')

d.p('Lo que debo reforzar antes de impartirlo', 'H3')
d.bullets([
    'Documentar la experiencia: contratos, nóminas o vida laboral que sitúen los proyectos en el ámbito de cada UC.',
    'Preparar un dosier de evidencias por UC y repasar UF1843 (usabilidad y accesibilidad): es la parte que menos practico.',
], 'BodyTight')

# ============================================================
# PÁGINA 5 · 5. FICHA IFCT0109
# ============================================================
d.pagebreak()
d.p('05 · FICHA DEL CERTIFICADO 2', 'Kicker')
d.h2('IFCT0109 · Seguridad informática')

columns(d, [('CardAmber', [
    ('CardCode', 'COMPETENCIA GENERAL · TEXTO DE LA FICHA OFICIAL'),
    ('CardBody', 'Garantizar la seguridad de los accesos y usos de la información registrada en equipos informáticos, '
                 'así como del propio sistema, protegiéndose de los posibles ataques, identificando vulnerabilidades y '
                 'aplicando sistemas de cifrado a las comunicaciones que se realicen hacia el exterior y en el interior '
                 'de la organización.'),
])], widths=[17.0])

d.p('Datos del certificado', 'H3')
md_table([
    ['Dato', 'Contenido'],
    ['Nivel', '3 · Familia profesional Informática y Comunicaciones · Área IFCT'],
    ['Norma', 'RD 686/2011, de 13 de mayo, modificado por el RD 628/2013, de 2 de agosto'],
    ['Cualificación de referencia', 'IFC153_3 Seguridad informática (RD 1087/2005, de 16 de septiembre)'],
    ['Duración', '420 h de módulos formativos + 80 h de prácticas profesionales no laborales = 500 h'],
], [4.2, 12.8])

d.p('Unidades de competencia y evidencia que puedo presentar', 'H3')
md_table([
    ['UC', 'Denominación', 'Qué evidencia tengo hoy'],
    ['UC0486_3', 'Asegurar equipos informáticos',
     'Endurecimiento, contraseñas, copias y antivirus en producción'],
    ['UC0487_3', 'Auditar redes de comunicación y sistemas informáticos',
     'Análisis de vulnerabilidades e informes de auditoría'],
    ['UC0488_3', 'Detectar y responder ante incidentes de seguridad',
     'Análisis de eventos, contención y registro de incidentes'],
    ['UC0489_3', 'Diseñar e implementar sistemas seguros de acceso y transmisión de datos',
     'TLS, VPN y control de accesos en web y móvil'],
    ['UC0490_3', 'Gestionar servicios en el sistema informático',
     'Servicios, monitorización y altas de usuarios'],
], [1.7, 8.3, 7.0])

d.p('Módulos formativos', 'H3')
md_table([
    ['Módulo', 'Horas', 'Qué se trabaja'],
    ['MF0486_3 · Seguridad en equipos informáticos', '90', 'Protección del equipo y del software base'],
    ['MF0487_3 · Auditoría de seguridad informática', '90', 'Riesgos, auditoría técnica y normativa'],
    ['MF0488_3 · Gestión de incidentes de seguridad informática', '90', 'Detección, respuesta y registro'],
    ['MF0489_3 · Sistemas seguros de acceso y transmisión de datos', '60', 'Cifrado, autenticación y comunicaciones seguras'],
    ['MF0490_3 · Gestión de servicios en el sistema informático', '90', 'Servicios, monitorización y administración'],
    ['MP0175 · Prácticas profesionales no laborales', '80', 'Módulo de prácticas'],
], [9.2, 1.2, 6.6])

d.p('Por qué lo elijo', 'H3')
d.bullets([
    'Lo tengo certificado completo: las cinco UC están acreditadas, sin depender de cómo se interprete mi experiencia.',
    'Es el perfil que más se demanda y aporta UC compartidas (UC0490_3 y UC0486_3 también en IFCT0409, IFCT0509, IFCT0510 y IFCT0609).',
    'Se puede dividir en cursos cortos: sus cinco módulos son independientes, lo que permite acciones de 60 a 90 h con grado A.',
    'Conecta con el desarrollo: es el complemento natural de IFCD0210 (mismo grupo, misma familia, mismo lenguaje técnico).',
], 'BodyTight')

d.p('Lo que debo reforzar antes de impartirlo', 'H3')
d.bullets([
    'Actualizar el marco normativo (ENS y RGPD) y montar laboratorio de incidentes.',
    'Coordinar con IFCT0510, que comparte UC0486_3, si el centro oferta los dos certificados.',
], 'BodyTight')

# ============================================================
# PÁGINA 6 · 6. ITINERARIO CONJUNTO
# ============================================================
d.pagebreak()
d.p('06 · LOS DOS JUNTOS', 'Kicker')
d.h2('Un itinerario, no dos cursos en cajones separados')

d.p('Elegir dos certificados de la misma familia permite algo que la tarea valora sin decirlo: que el alumnado pueda '
    'acumular acreditaciones. Los dos comparten el lenguaje técnico —aplicaciones, servicios, datos— y la misma puerta '
    'de entrada al empleo digital, así que se pueden encadenar por bloques sin matricularse dos veces de lo mismo.', 'Body')

md_table([
    ['Fase', 'Qué se imparte', 'Horas', 'Producto del alumnado'],
    ['A · Base segura', 'MF0486_3 Seguridad en equipos informáticos + MF0489_3 Sistemas seguros de acceso y transmisión de datos (IFCT0109)', '150',
     'Un puesto de trabajo endurecido y una aplicación con acceso y tráfico cifrados'],
    ['B · Oficio', 'Los tres módulos de IFCD0210: MF0491_3, MF0492_3 y MF0493_3', '510',
     'Una aplicación web completa, verificada, documentada y desplegada'],
    ['C · Auditoría y respuesta', 'MF0487_3 Auditoría de seguridad informática + MF0488_3 Gestión de incidentes + MP0175 prácticas', '260',
     'Un informe de auditoría y un protocolo de respuesta aplicado a la aplicación del bloque B'],
], [3.0, 8.2, 1.4, 4.4])

d.p('Dos formas de usarlo en el centro', 'H3')
columns(d, [
    ('CardGrey', [
        ('CardTitle', 'Itinerario completo'),
        ('CardBody', '1.090 h · los dos certificados enteros. Permite obtener el grado C en cada uno y una '
                     'especialización real: desarrollo web seguro. Es el itinerario que defendería ante una '
                     'empresa que busca perfil mixto.'),
    ]),
    ('Gap', [('CardBody', '')]),
    ('CardIndigo', [
        ('CardTitle', 'Acción corta de 150 h'),
        ('CardBody', 'Solo el bloque A · grado A (acreditación parcial) en dos módulos de IFCT0109. Sirve para '
                     'formación continua de quien ya desarrolla y solo necesita la parte de seguridad, sin '
                     'hacer 500 h más.'),
    ]),
], widths=[8.25, 0.5, 8.25])

d.p('Unidades de competencia compartidas (lo que abre puertas)', 'H3')
md_table([
    ['UC', 'Denominación', 'Aparece en', 'Para qué me sirve'],
    ['UC0490_3', 'Gestionar servicios en el sistema informático', 'IFCT0109 · IFCT0409 · IFCT0509 · IFCT0510 · IFCT0609',
     'Una sola evidencia vale para varios certificados'],
    ['UC0486_3', 'Asegurar equipos informáticos', 'IFCT0109 · IFCT0510',
     'Permite coordinar dos programaciones sin repetir contenidos'],
    ['UC0223_3', 'Configurar y explotar sistemas informáticos', 'IFCD0111 · IFCD0112 · IFCT0310',
     'Puente natural si algún día amplío hacia bases de datos u objetos'],
], [1.8, 5.2, 5.4, 4.6])
d.p('Esto es lo que la normativa llama acreditación parcial acumulable: cada módulo superado se acredita con un grado A '
    'y se suma después hasta el certificado completo (grado C). Un itinerario bien elegido no es el que más horas suma, '
    'sino el que menos evidencia desperdicia.', 'Note')

# ============================================================
# PÁGINA 7 · 7. ALTERNATIVAS DESCARTADAS
# ============================================================
d.pagebreak()
d.p('07 · LO QUE DESCARTO', 'Kicker')
d.h2('Los otros candidatos y el motivo de cada descarte')

d.p('Una elección se justifica tanto por lo que se elige como por lo que se deja fuera. Estos son los certificados de '
    'la familia Informática y Comunicaciones que he considerado uno a uno, con la razón concreta del descarte. Ninguno '
    'se descarta por ser malo: se descarta por no encajar con mi perfil o con el nivel exigido.', 'Body')

md_table([
    ['Certificado', 'Nivel · horas', 'Motivo del descarte'],
    ['IFCD0112 · Programación con lenguajes orientados a objetos y bases de datos relacionales', '3 · 710',
     'Es el más largo (630 h + 80 de prácticas) y de sus tres módulos solo uno —programación orientada a objetos— es mi terreno fuerte. Además repite sistemas (UC0223_3) y bases de datos (UC0226_3), que ya cubro con IFCT0209 e IFCT0109. Queda como segundo paso, no como referente inicial.'],
    ['IFCD0111 · Programación en lenguajes estructurados de aplicaciones de gestión', '3 · 700',
     'Su competencia se apoya en lenguajes estructurados y aplicaciones de gestión: ni representa el desarrollo web actual ni Kotlin, y pide 700 h para un contenido que no es el que practico.'],
    ['IFCD0110 · Confección y publicación de páginas web', '2 · 560',
     'Es nivel 2 y su competencia —maquetar y publicar páginas— es un subconjunto de IFCD0210. Elegirlo sería quedarme un escalón por debajo de mi perfil y del nivel 3 del SSCE0110.'],
    ['IFCT0609 · Programación de sistemas informáticos', '3 · 590',
     'Programa componentes para el sistema operativo, no aplicaciones web o móviles. Su UC0490_3 ya la aporta IFCT0109, así que no añade cobertura nueva.'],
    ['IFCT0510 · Gestión de sistemas informáticos', '3 · 500',
     'Es administración de sistemas (hardware y software base) y sus UC0484_3 y UC0485_3 no las puedo demostrar con la fuerza con que demuestro desarrollo y seguridad. Comparte UC0486_3 con IFCT0109, que ya cubro.'],
    ['IFCT0610 · Administración y programación en sistemas ERP-CRM', '3 · 650',
     'Muy específico de sistemas de planificación de recursos empresariales: no tengo experiencia real en ese tipo de implantaciones, y sin experiencia no hay prescripción que valga.'],
    ['IFCT0209 · Sistemas microinformáticos', '2 · 600',
     'Lo tengo certificado, pero es nivel 2: sirve como complemento y como evidencia de soporte, no como referente de una acción de nivel 3.'],
], [6.4, 1.8, 8.8])

d.p('Los tres errores que he evitado', 'H3')
d.bullets([
    'Elegir por lo que suena bien y no por lo que puedo demostrar: un certificado de 700 h sin experiencia acreditada no se puede impartir.',
    'Elegir dos certificados que se pisan: si comparten módulos, el alumnado paga dos veces el mismo contenido y el centro duplica trabajo.',
    'Elegir solo formación nueva: el perfil formativo también cuenta, y lo que ya está certificado es la parte más sólida de la candidatura.',
], 'BodyTight')

# ============================================================
# PÁGINA 8 · 8. RIESGOS + 9. CONCLUSIÓN
# ============================================================
d.pagebreak()
d.p('08 · RIESGOS Y EVIDENCIAS', 'Kicker')
d.h2('Lo que puede fallar y cómo lo cubro')

d.p('Una elección sin plan de evidencias es una opinión. Estos son los riesgos reales de defender estos dos '
    'certificados y la medida concreta que aplico a cada uno.', 'Body')
md_table([
    ['Riesgo', 'Consecuencia', 'Medida prevista', 'Cuándo'],
    ['No poder documentar un año en alguna UC de IFCD0210', 'El centro no puede proponerme para ese módulo',
     'Dosier por UC: contratos, nóminas, repositorios y despliegues fechados', 'Antes de la entrevista'],
    ['Cambio normativo o nuevo certificado equivalente', 'La programación nace obsoleta',
     'Revisar el BOE y la ficha del centro al inicio de cada acción formativa', 'Cada curso'],
    ['Grupo sin base de programación', 'Abandono en las primeras sesiones',
     'Prueba inicial y UF1841 como nivelación; itinerario B para quien ya programa', 'Sesión 1'],
    ['Sin laboratorio para las prácticas de seguridad', 'El bloque A se queda en teoría',
     'Máquinas virtuales, guion de incidentes y herramientas libres de auditoría', 'Antes del bloque A'],
    ['Solapamiento con IFCT0510 al ofertar los dos', 'Contenidos repetidos y horas infladas',
     'Tabla de UC compartidas y coordinación con el centro antes de programar', 'Al programar'],
], [5.0, 3.8, 6.2, 2.0])

d.p('09 · CONCLUSIÓN', 'Kicker2')
d.h2('Dos certificados, una candidatura coherente')

d.p('Elijo IFCD0210 porque es exactamente lo que hago: desarrollo aplicaciones web completas y las pongo en producción. '
    'Elijo IFCT0109 porque es exactamente lo que soy: tengo las cinco unidades de competencia certificadas en seguridad '
    'informática. Los dos son de nivel 3, de la misma familia profesional y suman 1.090 h y 8 UC que puedo defender con '
    'papeles, no con adjetivos.', 'Body')
d.p('Si tuviera que quedarme con una frase para la defensa oral: no he elegido los certificados que más me gustan, he '
    'elegido los dos en los que puedo señalar la unidad de competencia, la evidencia y el módulo que impartiría la '
    'semana que viene.', 'Quote')
d.p('Lo que entrego: este documento, las dos fichas oficiales en PDF y un plan de evidencias que puedo ejecutar antes de '
    'que el centro me proponga para el primer grupo.', 'Body')
d.p('Nota sobre el alcance: la comprobación final de titulación, experiencia y prescripción de formadores la hace el '
    'centro con el anexo del real decreto de cada certificado. Aquí se justifica el encaje del perfil; no se sustituye '
    'ese trámite.', 'Note')

d.p('Checklist de la entrega', 'H3')
md_table([
    ['Hecho', 'Entregable', 'Dónde está'],
    ['✓', 'Justificación de los dos certificados', 'Este documento (páginas 1 a 8)'],
    ['✓', 'Ficha oficial de IFCD0210', 'MF1442_3/certificados/IFCD0210_desarrollo_aplicaciones_web.pdf'],
    ['✓', 'Ficha oficial de IFCT0109', 'MF1442_3/certificados/IFCT0109_seguridad_informatica.pdf'],
    ['—', 'Dosier de evidencias por unidad de competencia', 'Pendiente · contratos, nóminas y repositorios'],
], [1.3, 6.9, 8.8])

# ============================================================
# PÁGINA 9 · 10. FUENTES + ANEXO
# ============================================================
d.pagebreak()
d.p('10 · FUENTES Y ANEXO', 'Kicker')
d.h2('De dónde sale cada dato')

d.bullets([
    'Fichas oficiales de los certificados (Subdirección General de Ordenación de la Formación Profesional): IFCD0210.pdf, IFCT0109.pdf, IFCT0209.pdf y el resto de la familia IFC en la carpeta Certificados_profesionalidad_informatica. De ahí salen códigos, cualificaciones, UC, MF, UF, horas y la competencia general citada.',
    'Real Decreto 1531/2011, de 31 de octubre (modificado por el RD 628/2013, de 2 de agosto): norma de IFCD0210 e IFCD0110.',
    'Real Decreto 686/2011, de 13 de mayo (modificado por el RD 628/2013, de 2 de agosto): norma de IFCT0109, IFCT0209, IFCT0309, IFCT0509 y IFCT0609.',
    'Real Decreto 1697/2011, de 18 de noviembre, anexo IV actualizado por el RD 625/2013, de 2 de agosto: certificado SSCE0110 y prescripción de sus formadores.',
    'Orden ESS/1897/2013, de 10 de octubre: modelo de programación didáctica de los certificados de profesionalidad.',
    'Ley Orgánica 3/2022 y Real Decreto 659/2023: ordenación vigente del Sistema de Formación Profesional.',
], 'Small')

d.p('Anexo · Los 23 certificados considerados', 'H3')
rows = [
    ['Código', 'Denominación', 'Niv.', 'Horas', 'Elegido'],
    ['IFCD0110', 'Confección y publicación de páginas web', '2', '560', '—'],
    ['IFCD0111', 'Programación en lenguajes estructurados de aplicaciones de gestión', '3', '700', '—'],
    ['IFCD0112', 'Programación con lenguajes orientados a objetos y bases de datos relacionales', '3', '710', '—'],
    ['IFCD0210', 'Desarrollo de aplicaciones con tecnologías web', '3', '590', 'Sí'],
    ['IFCD0211', 'Sistemas de gestión de información', '3', '590', '—'],
    ['IFCM0110', 'Operación en sistemas de comunicaciones de voz y datos', '2', '550', '—'],
    ['IFCM0111', 'Mantenimiento de segundo nivel en sistemas de radiocomunicaciones', '3', '680', '—'],
    ['IFCM0210', 'Mantenimiento de primer nivel en sistemas de radiocomunicaciones', '2', '580', '—'],
    ['IFCM0310', 'Gestión de redes de voz y datos', '3', '610', '—'],
    ['IFCM0410', 'Gestión y supervisión de alarmas en redes de comunicaciones', '3', '680', '—'],
    ['IFCT0108', 'Operaciones auxiliares de montaje y mantenimiento de sistemas microinformáticos', '1', '370', '—'],
    ['IFCT0109', 'Seguridad informática', '3', '500', 'Sí'],
    ['IFCT0110', 'Operación de redes departamentales', '2', '530', '—'],
    ['IFCT0209', 'Sistemas microinformáticos', '2', '600', 'Ya (n2)'],
    ['IFCT0210', 'Operación de sistemas informáticos', '2', '600', '—'],
    ['IFCT0309', 'Montaje y reparación de sistemas microinformáticos', '2', '510', '—'],
    ['IFCT0310', 'Administración de bases de datos', '3', '650', '—'],
    ['IFCT0409', 'Elementos informáticos en sistemas domóticos, de control de accesos y videovigilancia', '3', '540', '—'],
    ['IFCT0410', 'Administración y diseño de redes departamentales', '3', '610', '—'],
    ['IFCT0509', 'Administración de servicios de internet', '3', '590', '—'],
    ['IFCT0510', 'Gestión de sistemas informáticos', '3', '500', '—'],
    ['IFCT0609', 'Programación de sistemas informáticos', '3', '590', '—'],
    ['IFCT0610', 'Administración y programación en sistemas ERP-CRM', '3', '650', '—'],
]
md_table(rows, [1.7, 10.9, 1.1, 1.5, 1.8],
         row_styles={4: 'OkRow', 12: 'OkRow', 14: 'OkRow'})
d.p('Horas totales del certificado (módulos formativos + prácticas profesionales no laborales), tal y como figuran '
    'en cada ficha oficial. Los dos elegidos suman 1.090 h; el certificado más largo de la familia es IFCD0112, con 710 h.', 'SmallTight')

d.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    'certificados_profesionalidad_elegidos.fodt'))
print('ok')
