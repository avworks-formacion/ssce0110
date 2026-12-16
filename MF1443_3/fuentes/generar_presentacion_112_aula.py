#!/usr/bin/env python3
"""Genera el deck de proyección del epígrafe 1.2.2 (el párrafo): 13 láminas.

Es la pareja de `generar_presentacion_112.py`: mismo contenido y mismas notas, pero
con la escala de proyección del 3.2.5 de la UD 3 (cuerpo a 24–28 pt, seis líneas
por lámina). El deck de estudio se queda como material de lectura; este se proyecta
en clase y es el que se sube a Drive para abrirlo con Google Slides.

Uso:
    python3 generar_presentacion_112_aula.py
    soffice --headless --convert-to pptx --outdir .. presentacion_MF1443_3_1.2.2_parrafo_aula.fodp
    soffice --headless --convert-to pdf  --outdir .. presentacion_MF1443_3_1.2.2_parrafo_aula.fodp
    python3 postprocess_pptx.py ../presentacion_MF1443_3_1.2.2_parrafo_aula.pptx \\
            --alt presentacion_MF1443_3_1.2.2_parrafo_aula.alt.json
    python3 check_deck.py ../presentacion_MF1443_3_1.2.2_parrafo_aula.pptx --strict
"""
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

from deck import Slide                                  # noqa: E402
from theme_aula import build, head, card, cards, band   # noqa: E402

SRC = os.path.join(BASE, 'presentacion_MF1443_3_1.2.2_parrafo_aula')
AUTOR = 'Aj Fonts · CEFI Formación (Almonte)'
PIE = 'MF1443_3 · 1.2.2 · El párrafo · aula'

d = build()
d.meta(
    title='El párrafo · deck de proyección · MF1443_3 · 1.2.2',
    author=AUTOR,
    subject='SSCE0110 · MF1443_3 · Unidad 1 · epígrafe 1.2.2 · proyección en aula',
    description=('Trece láminas para proyectar en clase: párrafo, propiedades, anatomía, '
                 'doce tipos por intención, longitud y oraciones, alineación, sangrado, '
                 'líneas y formas. Cuerpo de 24–28 pt; el material de lectura está en el '
                 'deck de estudio de 23 láminas.'),
    keywords='SSCE0110, MF1443_3, 1.2.2, párrafo, aula, proyección, tipología, sangría',
)

# ---------- 1 · PORTADA ----------
s = Slide(d, 'Portada')
s.rect('Dark', 0, 0, 33.867, 19.05, name='fondo', desc='')
s.rect('Accent', 0, 0, 0.55, 19.05, desc='')
s.rect('Accent2', 0.55, 0, 0.18, 19.05, desc='')
s.rect('PillTeal', 23.4, 1.7, 8.6, 1.35, desc='')
s.text(23.95, 1.98, 7.6, 0.9, [{'s': 'PillText', 'r': [('13 LÁMINAS · 1.2.2', None)]}])
s.text(2.3, 3.2, 22.0, 1.1, [{'s': 'Kicker', 'r': [('MF1443_3 · UNIDAD 1 · EPÍGRAFE 1.2.2', None)]}])
s.text(2.3, 3.95, 28.6, 3.6, [{'s': 'TitleBig', 'r': [('El párrafo', None)]}])
s.text(2.3, 7.6, 27.4, 2.4,
       [{'s': 'SubLight', 'r': [('Tipología, estructura y composición', None)]}])
s.text(2.3, 10.6, 27.0, 1.3,
       [{'s': 'SubLight', 'r': [('Diseño y elaboración de material didáctico impreso', None)]}])
s.text(2.3, 16.1, 28.0, 1.1,
       [{'s': 'Small', 'r': [('SSCE0110 · Aj Fonts · CEFI Formación (Almonte)', None)]}])
s.notes('Qué decir: esta sesión desarrolla el epígrafe 1.2.2 completo en trece láminas.\n'
        'No es una lista de nombres: es aprender a decidir cómo se compone un párrafo y a justificarlo por quien lee.\n'
        'El detalle y el test de diez preguntas están en el deck de estudio, que se comparte como material.')

# ---------- 2 · DEFINICIÓN ----------
s = Slide(d, 'Definicion')
head(s, 'BLOQUE 1 · DEFINICIÓN', 'Un párrafo es una idea',
     'Lo delimita el punto y aparte; lo define la unidad de sentido.')
b = cards(s, 7.0, [
    ('Lo delimita', [{'s': 'CardBody', 'r': [('El punto y aparte.', None)]}]),
    ('Lo define', [{'s': 'CardBody', 'r': [('Una sola idea. Si dentro caben dos, hay dos párrafos.', None)]}],
     'PillTeal'),
    ('Se compone', [{'s': 'CardBody', 'r': [('Alineación, sangría, longitud e interlineado.', None)]}],
     'PillMagenta'),
])
band(s, b + 0.5, None,
     [{'s': 'BodyS', 'r': [('Cuatro a seis líneas y 60–80 palabras es la referencia. ', None),
                           ('Doce líneas es un párrafo que aún no se ha dividido.', 'AccentSpan')]}])
s.footer(PIE, '2')
s.notes('Qué decir: la definición no menciona líneas. Pide que alguien lea un párrafo del manual y lo resuma en cinco palabras: '
        'si necesita dos frases, había dos párrafos.\n'
        'La tarjeta de la derecha sirve para enlazar con la parte de diseño: el párrafo también es una pieza que se compone.')

# ---------- 3 · PROPIEDADES ----------
s = Slide(d, 'Propiedades')
head(s, 'BLOQUE 1 · PROPIEDADES', 'Cinco propiedades',
     'Si falla una, el párrafo se lee pero no se entiende.')
s.grid(2.0, 7.0, [8.6, 21.2], [
    [('Propiedad', 'CellHeadText'), ('Qué exige', 'CellHeadText')],
    [('Unidad', 'CellBig'), ('Una idea principal; el resto la explica o la cierra.', 'CellSm')],
    [('Coherencia', 'CellBig'), ('Orden lógico y sin contradicciones.', 'CellSm')],
    [('Cohesión', 'CellBig'), ('Conectores y pronombres que cosen las frases.', 'CellSm')],
    [('Progresión', 'CellBig'), ('Cada oración añade información nueva.', 'CellSm')],
    [('Adecuación', 'CellBig'), ('Registro y nivel técnico ajustados al lector.', 'CellSm')],
], row_h=1.72, head_h=1.3, name='propiedades')
s.footer(PIE, '3')
s.notes('Qué decir: recorre la tabla en veinte segundos y detente en la cohesión, que es la que más se olvida.\n'
        'Pon un ejemplo de cohesión rota: dos frases correctas que no se cosen y obligan a releer.')
# ---------- 4 · ANATOMÍA ----------
s = Slide(d, 'Anatomia')
head(s, 'BLOQUE 1 · ANATOMÍA', 'Tres piezas dentro del párrafo',
     'Frase temática, desarrollo y cierre: en ese orden.')
b = cards(s, 7.0, [
    ('Abre', [{'s': 'CardBody', 'r': [('Frase temática: anuncia la idea. En un manual, va al principio.', None)]}]),
    ('Explica', [{'s': 'CardBody', 'r': [('Desarrollo: ejemplifica, cuantifica, compara o justifica.', None)]}],
     'PillTeal'),
    ('Remata', [{'s': 'CardBody', 'r': [('Cierre: sintetiza o deja una tarea al lector.', None)]}], 'PillMagenta'),
])
band(s, b + 0.5, None,
     [{'s': 'BodyS', 'r': [('Si quien lee abandona a mitad, se queda con la idea anunciada: ', None),
                           ('por eso la idea va primero.', 'AccentSpan')]}])
s.footer(PIE, '4')
s.notes('Qué decir: lee un párrafo del manual señalando las tres piezas: frase temática, dos frases de desarrollo con '
        'dato y cierre con consecuencia.\nEse mismo esquema sirve para cualquier epígrafe del módulo.')

# ---------- 5 · LOS DOCE TIPOS ----------
s = Slide(d, 'DoceTipos')
head(s, 'BLOQUE 2 · TIPOLOGÍA', 'Doce tipos de párrafo',
     'La pregunta no es cómo es, sino qué pretende el autor con él.')
TIPOS = [('Expositivo', 'Explicativo', 'Descriptivo', 'Narrativo'),
         ('Comparativo', 'Causa-efecto', 'Cronológico', 'Argumentativo'),
         ('Deductivo', 'Inductivo', 'De conclusión', 'De cierre')]
b = s.grid(2.0, 7.0, [7.45] * 4, [[(t, 'CellBig') for t in fila] for fila in TIPOS],
           row_h=2.3, head=False, name='tipos')
band(s, b + 0.5, None,
     [{'s': 'BodyS', 'r': [('Se mezclan tres criterios: qué relación predomina, cómo se razona y en qué lugar del texto está.',
                            None)]}])
s.footer(PIE, '5')
s.notes('Qué decir: no leas las doce casillas en voz alta: agrupa. Cuatro presentan, cuatro hacen comprender, tres razonan y dos cierran.\n'
        'Avisa de la trampa: la lista mezcla criterios y lo que se evalúa es la señal lingüística dominante.')

# ---------- 6 · LOS CUATRO GRUPOS ----------
s = Slide(d, 'Grupos')
head(s, 'BLOQUE 2 · EN GRUPOS', 'Cuatro familias',
     'Presentan, hacen comprender, razonan y cierran.')
b = cards(s, 7.0, [
    ('Presentan', [{'s': 'CardBody', 'r': [('Expositivo · descriptivo · narrativo', None)]}]),
    ('Hacen comprender', [{'s': 'CardBody', 'r': [('Explicativo · comparativo · causa-efecto · cronológico', None)]}],
     'PillTeal'),
], w=14.3, gap=1.2)
cards(s, b + 0.5, [
    ('Razonan', [{'s': 'CardBody', 'r': [('Argumentativo · deductivo · inductivo', None)]}], 'PillMagenta'),
    ('Cierran', [{'s': 'CardBody', 'r': [('De conclusión · de cierre', None)]}], 'PillAmber'),
], w=14.3, gap=1.2)
s.footer(PIE, '6')
s.notes('Qué decir: esta lámina es el mapa del bloque 2; úsala como repaso antes del test.\n'
        'Pregunta al grupo en qué familia pondrían un párrafo que empieza por «en resumen»: es de cierre, y muchas veces se contesta cronológico.')

# ---------- 7 · LONGITUD ----------
s = Slide(d, 'Longitud')
head(s, 'BLOQUE 3 · LONGITUD', 'Corto, medio y largo',
     'La extensión se elige por el lector y el soporte.')
b = cards(s, 7.0, [
    ('Corto', [{'s': 'CardBody', 'r': [('1–3 líneas · hasta 35 palabras. Transiciones y pies.', None)]}]),
    ('Medio', [{'s': 'CardBody', 'r': [('4–6 líneas · 60–80 palabras. El cuerpo del manual.', None)]}], 'PillTeal'),
    ('Largo', [{'s': 'CardBody', 'r': [('7–12 líneas · 120–200 palabras. Informes y argumentación.', None)]}],
     'PillMagenta'),
])
band(s, b + 0.5, None,
     [{'s': 'BodyS', 'r': [('Una línea bien compuesta tiene 60–75 caracteres: ', None),
                           ('12–14 palabras. Seis líneas son 72 palabras.', 'AccentSpan')]}])
s.footer(PIE, '7')
s.notes('Qué decir: haz la cuenta en voz alta: 60 caracteres por línea, 12 palabras, seis líneas, 72 palabras.\n'
        'Después pide que cuenten líneas en tres párrafos de un manual al azar: casi siempre sale uno de más de diez.')

# ---------- 8 · ORACIONES ----------
s = Slide(d, 'Oraciones')
head(s, 'BLOQUE 4 · ORACIONES', 'Simple y complejo',
     'La complejidad está en la frase, no en el número de líneas.')
b = cards(s, 7.0, [
    ('Simple', [{'s': 'CardBody', 'r': [('Una principal por frase. Hasta 25 palabras. Se memoriza y se '
                                        'traslada a guion o diapositiva.', None)]}]),
    ('Complejo', [{'s': 'CardBody', 'r': [('Subordinadas en cadena. Con más de 30 palabras o dos condiciones, '
                                           'se parte.', None)]}], 'PillMagenta'),
], w=14.3, gap=1.2)
b = band(s, b + 0.5, None,
         [{'s': 'BodyS', 'r': [('Una idea por párrafo y ', None), ('una condición por frase', 'AccentSpan'),
                               ('.', None)]}])
band(s, b + 0.45, None,
     [{'s': 'BodyS', 'r': [('Con dos condiciones encadenadas, el alumno cumplirá una y olvidará la otra.', None)]}])
s.footer(PIE, '8')
s.notes('Qué decir: lee una frase larga de un tirón y luego su versión en cuatro frases; pregunta qué requisito se perdió al escuchar la primera.\n'
        'Cierra con las operaciones de oficio: partir, sacar el inciso, poner el sujeto delante y quitar la pasiva.')

# ---------- 9 · ALINEACIÓN ----------
s = Slide(d, 'Alineacion')
head(s, 'BLOQUE 5 · ALINEACIÓN', 'Cinco alineaciones',
     'Mismo texto, cinco opciones; solo dos sirven al cuerpo de texto.')
b = s.grid(2.0, 7.4, [5.94] * 5, [
    [('Izquierda', 'CellBig'), ('Justificada', 'CellBig'), ('Centrada', 'CellBig'),
     ('Derecha', 'CellBig'), ('En curva', 'CellBig')],
    [('cuerpo de texto', 'CellSm'), ('columnas anchas', 'CellSm'), ('títulos', 'CellSm'),
     ('firmas y cifras', 'CellSm'), ('portadas', 'CellSm')],
], row_h=2.6, head=False, name='alineaciones')
band(s, b + 0.5, None,
     [{'s': 'BodyS', 'r': [('La justificada sin partir palabras deja calles. ', None),
                           ('Si se lee en pantalla o con alumnado diverso, izquierda sin justificar (WCAG 2.2).',
                            'AccentSpan')]}])
s.footer(PIE, '9')
s.notes('Qué decir: proyecta la izquierda y la justificada con el mismo texto y pide que lean cada una en voz alta: la justificada '
        'se lee más despacio porque el hueco cambia en cada línea.\nAclara que centrar y alinear a la derecha son recursos de composición, no de lectura.')

# ---------- 10 · SANGRADO ----------
s = Slide(d, 'Sangrado')
head(s, 'BLOQUE 6 · SANGRADO', 'Dos sangrías, dos funciones',
     'La sangría señala dónde empieza el párrafo sin gastar una línea en blanco.')
b = cards(s, 7.0, [
    ('Primera línea · 5–8 mm',
     [{'s': 'CardBody', 'r': [('Entra la primera línea y el resto se apoya en el margen. Libro impreso.', None)]}]),
    ('Francesa',
     [{'s': 'CardBody', 'r': [('La primera línea al margen y el resto sangrado. Listas, glosario, '
                               'bibliografía.', None)]}], 'PillTeal'),
], w=14.3, gap=1.2)
b = band(s, b + 0.5, None,
         [{'s': 'BodyS', 'r': [('Una sola señal: ', None), ('sangría o espacio, nunca las dos', 'AccentSpan'),
                               ('.', None)]}])
band(s, b + 0.45, None,
     [{'s': 'BodyS', 'r': [('La sangría se aplica al estilo de párrafo, nunca con tabulador.', None)]}])
s.footer(PIE, '10')
s.notes('Qué decir: «francesa» no alude al idioma: es tradición tipográfica de diccionarios y bibliografías.\n'
        'Muestra la diferencia entre aplicar la sangría al estilo y hacerlo con el tabulador: cambia el cuerpo de letra y la hecha a mano se rompe.')

# ---------- 11 · LAS SIETE LÍNEAS ----------
s = Slide(d, 'Lineas')
head(s, 'BLOQUE 7 · LAS LÍNEAS', 'Siete tipos de línea',
     'Dos son estructurales y cinco son defectos que hay que cazar.')
LINEAS = [('Llena', 'Corta', 'Sangrada', 'Ladrona'),
          ('Viuda', 'Huérfana', 'Perdida', '')]
b = s.grid(2.0, 7.0, [7.45] * 4, [[(t, 'CellBig') for t in fila] for fila in LINEAS],
           row_h=2.4, head=False, name='lineas')
b = band(s, b + 0.5, None,
         [{'s': 'BodyS', 'r': [('La huérfana se queda sin su párrafo al pie; ', None),
                               ('la viuda llega sola a la página nueva', 'AccentSpan'), ('.', None)]}])
band(s, b + 0.45, None,
     [{'s': 'BodyS', 'r': [('La corta solo es defecto si baja de un cuarto del ancho.', None)]}])
s.footer(PIE, '11')
s.notes('Qué decir: regala la memoria rápida: la huérfana se queda al pie y la viuda sube sola a la página nueva.\n'
        'Avisa de que algunos manuales invierten los nombres: si en la convocatoria usan la otra convención, mantén la que te pidan y explica el caso concreto.')

# ---------- 12 · FORMAS DEL PÁRRAFO ----------
s = Slide(d, 'Formas')
head(s, 'BLOQUE 8 · FORMA', 'Ordinario, alemán y francés',
     'Solo hay dos recursos —sangría y espacio— y de ahí salen las formas.')
b = cards(s, 7.0, [
    ('Ordinario', [{'s': 'CardBody', 'r': [('Sangría de primera línea y sin espacio. Español en la práctica. '
                                            'Libro impreso.', None)]}]),
    ('Alemán', [{'s': 'CardBody', 'r': [('Sin sangría y con espacio posterior. El documento digital.', None)]}],
     'PillTeal'),
    ('Francés', [{'s': 'CardBody', 'r': [('Sangría francesa. Bibliografía, glosario, listas e índices.', None)]}],
     'PillMagenta'),
])
b = band(s, b + 0.5, None,
         [{'s': 'BodyS', 'r': [('Lo que se evalúa es reconocer ', None),
                               ('sangría, espacio y sangría francesa', 'AccentSpan'), ('.', None)]}])
band(s, b + 0.45, None,
     [{'s': 'BodyS', 'r': [('La forma se elige en la plantilla y no se cambia a mitad del documento.', None)]}])
s.footer(PIE, '12')
s.notes('Qué decir: la demo de las tres formas con el mismo texto es lo que hace entender el apartado.\n'
        'Aprovecha para advertir del error de la doble señal: sangría más espacio es la suma de español y alemán, y es la que más se cuela en las entregas.')

# ---------- 13 · CIERRE ----------
s = Slide(d, 'Cierre')
head(s, 'CIERRE', 'Tres decisiones, una justificación',
     'Componer un párrafo es decidir y poder justificarlo.')
b = band(s, 7.0, None,
         [{'s': 'BodyS', 'r': [('Todo lo demás es vocabulario: ', None),
                               ('lo que se evalúa es la decisión, no la etiqueta.', 'AccentSpan')]}])
b = cards(s, b + 0.7, [
    ('Cuánto dice', [{'s': 'CardBody', 'r': [('Longitud y oraciones.', None)]}]),
    ('Cómo lo dice', [{'s': 'CardBody', 'r': [('Tipología y forma.', None)]}], 'PillTeal'),
    ('Cómo se ve', [{'s': 'CardBody', 'r': [('Alineación, sangrado y líneas.', None)]}], 'PillMagenta'),
])
s.text(2.3, b + 0.9, 29.2, 1.5,
       [{'s': 'Small', 'r': [('El test de diez preguntas con clave está en el deck de estudio (23 láminas).', None)]}])
s.footer(PIE, '13')
s.notes('Cierre: repasa las tres decisiones y remite al deck de estudio para el test de diez preguntas.\n'
        'Pide a cada persona que elija un párrafo propio y justifique una sola decisión: con eso se cierra el epígrafe.')

d.save(SRC + '.fodp')
d.save_alt(SRC + '.alt.json')
print('Generado %s.fodp (%d láminas) y %s.alt.json' % (SRC, Slide.n, SRC))



