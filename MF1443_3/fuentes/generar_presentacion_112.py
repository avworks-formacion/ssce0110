#!/usr/bin/env python3
"""Genera la presentación de 23 láminas del epígrafe 1.2.2 (el párrafo).

Es la versión PowerPoint de ../presentacion_MF1443_3_1.2.2_parrafo.html: mismo
recorrido, mismos textos y mismas notas del orador, para proyectar o editar sin
navegador. Usa el motor y el tema del MF1443_3 (deck.py, theme.py).

Uso:
    python3 generar_presentacion_112.py
    soffice --headless --convert-to pptx --outdir .. presentacion_MF1443_3_1.2.2_parrafo.fodp
    soffice --headless --convert-to pdf  --outdir .. presentacion_MF1443_3_1.2.2_parrafo.fodp
    python3 postprocess_pptx.py ../presentacion_MF1443_3_1.2.2_parrafo.pptx \\
            --alt presentacion_MF1443_3_1.2.2_parrafo.alt.json
    python3 check_deck.py ../presentacion_MF1443_3_1.2.2_parrafo.pptx --strict
"""
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

from deck import Slide                      # noqa: E402
from theme import build, head, card, kpi    # noqa: E402

SRC = os.path.join(BASE, 'presentacion_MF1443_3_1.2.2_parrafo')
AUTOR = 'Aj Fonts · CEFI Formación (Almonte)'
PIE = 'MF1443_3 · 1.2.2 · El párrafo'


def band(s, y, h, title, paras, x=2.0, w=29.8):
    """Banda gris con título y uno o varios párrafos de runs."""
    s.rect('CardBg', x, y, w, h, desc='')
    items = [{'s': 'H2', 'r': [(title, None)]}] + paras
    s.text(x + 0.45, y + 0.2, w - 0.9, h - 0.35, items)


def chip(s, x, y, w, h, num, text, pill='PillIndigo'):
    """Casilla con número y texto, para índices y recuentos."""
    s.rect('CardW', x, y, w, h, desc='')
    s.rect(pill, x, y, 0.12, h, desc='')
    s.text(x + 0.35, y + 0.08, 1.35, h - 0.16, [{'s': 'BigNumS', 'r': [(num, None)]}], anchor='frMid')
    s.text(x + 1.7, y + 0.08, w - 2.1, h - 0.16, [{'s': 'CardBody', 'r': [(text, None)]}], anchor='frMid')


def test_block(s, y, n, q, opts, h=2.0):
    """Pregunta de test: enunciado y cuatro opciones en dos columnas."""
    s.rect('CardW', 2.0, y, 29.8, h, desc='')
    s.text(2.35, y + 0.1, 29.1, 0.5, [{'s': 'CellTextB', 'r': [('%d · %s' % (n, q), None)]}])
    for i, o in enumerate(opts):
        x = 2.4 + (i % 2) * 14.6
        yy = y + 0.62 + (i // 2) * 0.6
        s.text(x, yy, 14.0, 0.56, [{'s': 'CellSm', 'r': [('%s) %s' % ('abcd'[i], o), None)]}])


d = build()
d.meta(
    title='El párrafo: tipología, estructura y composición · MF1443_3 · 1.2.2',
    author=AUTOR,
    subject='SSCE0110 · MF1443_3 · Unidad 1 · epígrafe 1.2.2',
    description=('Veintitrés láminas sobre el párrafo: definición y propiedades, doce tipos por '
                 'intención, longitud y oraciones, alineación, sangrado, líneas y formas, párrafo '
                 'modelo, checklist y test de diez preguntas con clave.'),
    keywords='SSCE0110, MF1443_3, 1.2.2, párrafo, tipología, sangría, alineación, líneas, test',
)

# ---------- 1 · PORTADA ----------
s = Slide(d, 'Portada')
s.rect('Dark', 0, 0, 33.867, 19.05, name='fondo', desc='')
s.rect('Accent', 0, 0, 0.55, 19.05, desc='')
s.rect('Accent2', 0.55, 0, 0.18, 19.05, desc='')
s.rect('PillTeal', 24.6, 1.75, 7.4, 1.15, desc='')
s.text(24.95, 1.97, 6.7, 0.8, [{'s': 'PillText', 'r': [('23 LÁMINAS · 1.2.2', None)]}])
s.text(2.3, 3.2, 22.0, 0.9, [{'s': 'Kicker', 'r': [('MF1443_3 · UNIDAD 1 · EPÍGRAFE 1.2.2', None)]}])
s.text(2.3, 3.85, 28.6, 3.4, [{'s': 'TitleBig', 'r': [('El párrafo', None)]}])
s.text(2.3, 7.5, 27.4, 3.4,
       [{'s': 'SubLight', 'r': [('Tipología, estructura y composición: doce tipos según la intención, tres '
                                 'longitudes, cinco alineaciones, siete tipos de línea y cuatro formas de párrafo.', None)]}])
s.text(2.3, 11.6, 27.0, 0.9,
       [{'s': 'SubLight', 'r': [('Diseño y elaboración de material didáctico impreso', None)]}])
s.text(2.3, 15.4, 27.0, 0.9,
       [{'s': 'SubLight', 'r': [('23 láminas · 10 preguntas de test con clave · material de estudio propio', None)]}])
s.text(2.3, 16.3, 28.0, 0.9,
       [{'s': 'Small', 'r': [('SSCE0110 · Aj Fonts · CEFI Formación (Almonte)', None)]}])
s.notes('Qué decir: esta sesión desarrolla el epígrafe 1.2.2 completo.\n'
        'No es una lista de nombres: es aprender a decidir cómo se compone un párrafo y a justificarlo con criterios de lectura.\n'
        'Al final hay diez preguntas tipo test que se corrigen en clase.')

# ---------- 2 · RECORRIDO ----------
s = Slide(d, 'Recorrido')
head(s, 'RECORRIDO', 'Seis bloques, una sola idea: el lector',
     'Cada decisión de composición se justifica por quien lee y por el soporte, no por el gusto de quien maqueta.')
ITEMS = [
    ('1', 'Qué es un párrafo y qué lo delimita'),
    ('2', 'Doce tipos por intención comunicativa'),
    ('3', 'Longitud: corto, medio, largo'),
    ('4', 'Oraciones: simple y complejo'),
    ('5', 'Alineación: las cinco opciones'),
    ('6', 'Sangrado: primera línea y francés'),
    ('7', 'Las siete líneas'),
    ('8', 'Las cuatro formas de párrafo'),
    ('9', 'Un párrafo modelo, comentado'),
    ('10', 'Checklist y errores frecuentes'),
    ('11', 'Test: diez preguntas con clave'),
    ('12', 'Cierre'),
]
for i, (num, txt) in enumerate(ITEMS):
    chip(s, 2.0 + (i % 3) * 10.0, 6.15 + (i // 3) * 1.3, 9.7, 1.15, num, txt)
band(s, 11.95, 2.5, 'Regla que atraviesa toda la sesión',
     [{'s': 'Small', 'r': [('Una idea por párrafo, una condición por frase y una sola señal de separación ', None),
                           ('(sangría o espacio, nunca las dos)', 'AccentSpan'), ('.', None)]}])
s.footer(PIE, '2')
s.notes('Qué decir: sitúa la sesión: primero qué es un párrafo y sus propiedades; después los doce tipos por intención; '
        'luego los dos ejes de estructura; y al final las decisiones de diseño (alineación, sangrado, líneas, forma).\n'
        'Avanza que el test final usa exactamente estos seis bloques.')

# ---------- 3 · DEFINICIÓN ----------
s = Slide(d, 'Definicion')
head(s, 'BLOQUE 1 · DEFINICIÓN', 'Un párrafo es una idea, no un bloque de líneas',
     'Lo delimita el punto y aparte; lo define la unidad de sentido que contiene.')
card(s, 2.0, 6.15, 29.8, 2.9, 'Definición de partida',
     [{'s': 'CardBody', 'r': [('Un párrafo es una división de un escrito delimitada por un punto y aparte. Sus oraciones se '
                               'relacionan para desarrollar una idea o un mismo tema, con el propósito de expresar una idea concreta.', None)]}])
card(s, 2.0, 9.35, 14.3, 4.4, 'Unidad de sentido', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('No lo define el número de líneas: lo define una idea.', None)]},
        {'s': 'CardBody', 'r': [('Si dentro caben dos ideas separables, hay dos párrafos.', None)]},
        {'s': 'CardBody', 'r': [('Prueba del margen: si lo resumes en cinco palabras, tiene una sola idea.', None)]},
    ]}])
card(s, 17.5, 9.35, 14.3, 4.4, 'Unidad de composición', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Se ve: empieza tras un punto y aparte y se separa con sangría o espacio.', None)]},
        {'s': 'CardBody', 'r': [('Se compone: alineación, sangría, longitud e interlineado.', None)]},
        {'s': 'CardBody', 'r': [('Ahí entran las decisiones del diseño gráfico y los defectos de línea.', None)]},
    ]}], 'PillTeal')
band(s, 14.05, 2.05, 'Extensión de referencia, no norma',
     [{'s': 'Small', 'r': [('Cuatro a seis líneas y 60–80 palabras. Un párrafo de doce líneas no es «más completo»: ', None),
                           ('es un párrafo que aún no se ha dividido', 'AccentSpan'), ('.', None)]}])
s.footer(PIE, '3')
s.notes('Qué decir: insiste en que la definición no menciona líneas. Pide a alguien que lea un párrafo de un manual y lo '
        'resuma en cinco palabras: si necesita dos frases, había dos párrafos.\n'
        'La columna derecha sirve para enlazar con la parte de diseño: el párrafo también es una pieza que se compone.')

# ---------- 4 · PROPIEDADES ----------
s = Slide(d, 'Propiedades')
head(s, 'BLOQUE 1 · PROPIEDADES', 'Cinco propiedades y tres piezas internas',
     'Si falla una propiedad, el párrafo se lee pero no se entiende.')
s.grid(2.0, 6.15, [7.6, 11.0], [
    [('Propiedad', 'CellHeadText'), ('Qué exige', 'CellHeadText')],
    [('Unidad', 'CellTextB'), ('Una idea principal; el resto la explica o la cierra.', 'CellSm')],
    [('Coherencia', 'CellTextB'), ('Orden lógico y sin contradicciones.', 'CellSm')],
    [('Cohesión', 'CellTextB'), ('Conectores, pronombres y sinónimos que cosen las frases.', 'CellSm')],
    [('Progresión', 'CellTextB'), ('Cada oración añade información nueva.', 'CellSm')],
    [('Adecuación', 'CellTextB'), ('Registro y nivel técnico ajustados al lector.', 'CellSm')],
], row_h=0.95, head_h=0.75, name='propiedades')
ANAT = [
    ('Temática · abre', 'Anuncia la idea. En material didáctico va al principio: quien abandona a mitad se queda con ella.'),
    ('Desarrollo · explica', 'Ejemplifica, cuantifica, compara o justifica la idea anunciada.'),
    ('Cierre · remata', 'Consecuencia o síntesis que deja al lector con algo que hacer o recordar.'),
]
for i, (t, b) in enumerate(ANAT):
    y = 6.15 + i * 1.92
    s.rect('CardW', 21.2, y, 10.6, 1.75, desc='')
    s.text(21.55, y + 0.13, 9.9, 0.5, [{'s': 'CardTitle', 'r': [(t, None)]}])
    s.text(21.55, y + 0.65, 9.9, 1.0, [{'s': 'CardBody', 'r': [(b, None)]}])
band(s, 12.05, 3.3, 'Anatomía a la vista',
     [{'s': 'BodyS', 'r': [('La revisión por pares mejora la escritura técnica. Quien escribe para otros detecta antes los huecos: el lector '
                            'pregunta justo lo que el autor daba por sabido. En 120 informes de prácticas, los grupos que revisaban en pareja '
                            'necesitaron un 40 % menos de aclaraciones. Revisar en pareja, por tanto, no alarga el trabajo: lo ahorra.', None)]}])
s.footer(PIE, '4')
s.notes('Qué decir: recorre la tabla en veinte segundos y detente en la cohesión, que es la que más se olvida.\n'
        'Después lee el párrafo del ejemplo señalando sus tres piezas: frase temática, dos frases de desarrollo con dato y cierre con consecuencia.\n'
        'Ese mismo esquema sirve para cualquier epígrafe del módulo.')

# ---------- 5 · LOS DOCE TIPOS ----------
s = Slide(d, 'DoceTipos')
head(s, 'BLOQUE 2 · TIPOLOGÍA', 'Doce tipos según la intención comunicativa',
     'La pregunta no es «cómo es» el párrafo, sino «qué pretende el autor con él».')
TIPOS = [
    ('Expositivo', 'presenta y ordena información'),
    ('Explicativo', 'aclara por qué ocurre algo'),
    ('Descriptivo', 'dice cómo es algo'),
    ('Narrativo', 'cuenta una secuencia con acción'),
    ('Comparativo', 'contrasta dos realidades con criterio'),
    ('Causa-efecto', 'encadena motivo y consecuencia'),
    ('Cronológico', 'ordena hechos o pasos en el tiempo'),
    ('Argumentativo', 'defiende una tesis con razones'),
    ('Deductivo', 'de la regla general al caso'),
    ('Inductivo', 'de los casos observados a la regla'),
    ('De conclusión', 'sintetiza lo ya dicho'),
    ('De cierre', 'termina y abre lo siguiente'),
]
for i, (n, dd) in enumerate(TIPOS):
    x = 2.0 + (i % 4) * 7.5
    y = 6.15 + (i // 4) * 1.9
    s.rect('CardW', x, y, 7.3, 1.75, desc='')
    s.rect('PillIndigo' if i % 3 == 0 else ('PillTeal' if i % 3 == 1 else 'PillMagenta'), x, y, 0.12, 1.75, desc='')
    s.text(x + 0.35, y + 0.14, 6.7, 0.5, [{'s': 'CardTitle', 'r': [(n, None)]}])
    s.text(x + 0.35, y + 0.68, 6.7, 1.0, [{'s': 'Tiny', 'r': [(dd, None)]}])
band(s, 12.05, 2.05, 'Tres criterios mezclados',
     [{'s': 'Small', 'r': [('Qué relación predomina (causa-efecto, comparativo), cómo se razona (deductivo, inductivo, '
                            'argumentativo) y en qué lugar del texto está (conclusión, cierre). ', None),
                           ('Un mismo párrafo puede ser deductivo y de cierre.', 'AccentSpan')]}])
band(s, 14.3, 1.6, 'Truco para el examen',
     [{'s': 'Small', 'r': [('Fíjate en la señal lingüística más fuerte. Si empieza por «en resumen», es de conclusión aunque dentro '
                            'desarrolle una causa.', None)]}])
s.footer(PIE, '5')
s.notes('Qué decir: no leas las doce casillas en voz alta: agrupa. Cuatro presentan, cuatro hacen comprender, tres razonan y dos cierran.\n'
        'Avisa de la trampa: la lista mezcla criterios, y lo que se evalúa es la señal lingüística dominante, no una etiqueta única.')

# ---------- 6 · TIPOS QUE PRESENTAN ----------
s = Slide(d, 'Presentan')
head(s, 'BLOQUE 2 · TIPOS QUE PRESENTAN', 'Expositivo, descriptivo y narrativo',
     'Sitúan al lector: qué hay, cómo es y qué pasó.')
card(s, 2.0, 6.15, 9.6, 6.0, 'Expositivo', [
    {'s': 'CardBody', 'r': [('Información objetiva y ordenada: define, clasifica, enumera. No opina ni pretende convencer.', None)]},
    {'s': 'CardBody', 'r': [('Marca: ', 'AccentSpan'), ('«se clasifica en», «consta de».', None)]},
    {'s': 'CardBody', 'r': [('Ej.: «Los residuos del taller se clasifican en tres grupos según su origen.»', None)]},
])
card(s, 12.1, 6.15, 9.6, 6.0, 'Descriptivo', [
    {'s': 'CardBody', 'r': [('Dice cómo es un objeto, un espacio o una persona. Abundan adjetivos y verbos de estado.', None)]},
    {'s': 'CardBody', 'r': [('Marca: ', 'TealSpan'), ('«tiene», «presenta», «se encuentra».', None)]},
    {'s': 'CardBody', 'r': [('Ej.: «El taller mide 40 m², con dos ventanales al patio y una puerta de carga.»', None)]},
], 'PillTeal')
card(s, 22.2, 6.15, 9.6, 6.0, 'Narrativo', [
    {'s': 'CardBody', 'r': [('Cuenta una secuencia con sujetos que actúan. Verbos en pasado y un hilo temporal.', None)]},
    {'s': 'CardBody', 'r': [('Marca: ', 'AccentSpan'), ('«entonces», «de pronto», «mientras».', None)]},
    {'s': 'CardBody', 'r': [('Ej.: «A las nueve, la formadora abrió el aula y repartió las fichas.»', None)]},
], 'PillMagenta')
band(s, 12.5, 2.2, 'Uso en el material',
     [{'s': 'Small', 'r': [('El expositivo abre epígrafe; el descriptivo presenta herramientas e instalaciones antes de explicar su uso; '
                            'el narrativo sirve para casos y supuestos prácticos.', None)]}])
s.footer(PIE, '6')
s.notes('Qué decir: diferencia expositivo de descriptivo con un ejemplo del propio módulo: clasificar residuos es exponer; '
        'describir el taller es describir.\n'
        'Del narrativo, subraya que no es «contar una historia»: es narrar un caso que después se analiza.')

# ---------- 7 · TIPOS QUE HACEN COMPRENDER ----------
s = Slide(d, 'Comprender')
head(s, 'BLOQUE 2 · TIPOS QUE HACEN COMPRENDER', 'Explicativo, comparativo, causa-efecto y cronológico',
     'Convierten el dato en comprensión: por qué, frente a qué, con qué consecuencia y en qué orden.')
card(s, 2.0, 6.15, 14.3, 3.2, 'Explicativo', [
    {'s': 'CardBody', 'r': [('Responde a por qué: relaciona el hecho con su causa y lo traduce al lector.', None)]},
    {'s': 'CardBody', 'r': [('Ej.: «La masa no sube porque la levadura necesita temperatura estable.»', None)]},
])
card(s, 17.5, 6.15, 14.3, 3.2, 'Comparativo', [
    {'s': 'CardBody', 'r': [('Contrasta con un criterio explícito. Sin criterio no hay comparación, solo dos descripciones.', None)]},
    {'s': 'CardBody', 'r': [('Ej.: «Frente al papel, el digital se actualiza sin coste, pero exige conexión.»', None)]},
], 'PillTeal')
card(s, 2.0, 9.55, 14.3, 3.2, 'Causa-efecto', [
    {'s': 'CardBody', 'r': [('Encadena motivo y consecuencia: si A, entonces B. Importa la relación, no la comparación.', None)]},
    {'s': 'CardBody', 'r': [('Ej.: «El ruido obliga a subir el volumen y eso provoca fatiga auditiva.»', None)]},
], 'PillMagenta')
card(s, 17.5, 9.55, 14.3, 3.2, 'Cronológico', [
    {'s': 'CardBody', 'r': [('Ordena pasos en el tiempo con ordinales o fechas. Sin protagonistas ni conflicto.', None)]},
    {'s': 'CardBody', 'r': [('Ej.: «Primero se registra la solicitud; después se revisa en diez días.»', None)]},
], 'PillAmber')
band(s, 13.05, 2.0, 'Frontera fina',
     [{'s': 'Small', 'r': [('Explicativo = por qué ocurre; causa-efecto = qué provoca qué; cronológico = cuándo. Los tres usan conectores '
                            'parecidos, y por eso se confunden en los test.', None)]}])
s.footer(PIE, '7')
s.notes('Qué decir: usa el ejemplo del pan para explicar el explicativo y el del ruido para el causa-efecto.\n'
        'Pregunta al grupo qué tipo usaría para describir un procedimiento de matrícula: la respuesta correcta es cronológico, y suele contestarse «expositivo».')

# ---------- 8 · TIPOS QUE RAZONAN ----------
s = Slide(d, 'Razonan')
head(s, 'BLOQUE 2 · TIPOS QUE RAZONAN', 'Argumentativo, deductivo e inductivo',
     'Aquí el autor toma posición o construye una conclusión: es donde más se confunde el tipo.')
card(s, 2.0, 6.15, 9.6, 5.0, 'Argumentativo', [
    {'s': 'CardBody', 'r': [('Defiende una tesis con razones, datos o ejemplos, y anticipa objeciones. Hay alguien que sostiene algo.', None)]},
    {'s': 'CardBody', 'r': [('Ej.: «No basta con prohibir el móvil: prohibir no enseña a usarlo.»', None)]},
])
card(s, 12.1, 6.15, 9.6, 5.0, 'Deductivo', [
    {'s': 'CardBody', 'r': [('De la regla general al caso concreto. Esqueleto silogístico: premisa mayor, menor y conclusión.', None)]},
    {'s': 'CardBody', 'r': [('Ej.: «Toda evaluación exige criterios. Este taller se evalúa, luego los criterios van al inicio.»', None)]},
], 'PillTeal')
card(s, 22.2, 6.15, 9.6, 5.0, 'Inductivo', [
    {'s': 'CardBody', 'r': [('De los casos observados a la regla. Necesita varios ejemplos y un cierre que generalice.', None)]},
    {'s': 'CardBody', 'r': [('Ej.: «En los tres grupos se repitió el patrón; se observa, por tanto, que…»', None)]},
], 'PillMagenta')
band(s, 11.45, 2.15, 'Regla de tres segundos',
     [{'s': 'Small', 'r': [('Si el párrafo ordena, es expositivo; si aclara, explicativo; si defiende, argumentativo; si recoge, de conclusión. '
                            'La presencia de una opinión («conviene», «no basta», «debería») es la pista más rápida del argumentativo.', None)]}])
band(s, 13.8, 2.05, 'Ojo',
     [{'s': 'Small', 'r': [('Deductivo e inductivo describen el camino del razonamiento, no el grado de verdad. Un párrafo deductivo puede '
                            'partir de una premisa falsa y ser impecable en su forma.', None)]}])
s.footer(PIE, '8')
s.notes('Qué decir: escribe en la pizarra el silogismo del ejemplo deductivo y pide al grupo que lo convierta en inductivo.\n'
        'Sirve para ver que el contenido es el mismo y cambia el orden. Insiste en la pista de la opinión para detectar el argumentativo.')

# ---------- 9 · TIPOS QUE CIERRAN ----------
s = Slide(d, 'Cierran')
head(s, 'BLOQUE 2 · TIPOS QUE CIERRAN', 'Conclusión, cierre… y expositivo no es explicativo',
     'Los dos últimos tipos recogen o despiden; el error más caro del epígrafe es confundir los dos primeros.')
card(s, 2.0, 6.15, 14.3, 3.4, 'De conclusión', [
    {'s': 'CardBody', 'r': [('Sintetiza lo ya expuesto y lo devuelve ordenado. No aporta información nueva.', None)]},
    {'s': 'CardBody', 'r': [('Ej.: «En resumen: párrafo medio, alineación izquierda y control de viudas.»', None)]},
])
card(s, 17.5, 6.15, 14.3, 3.4, 'De cierre', [
    {'s': 'CardBody', 'r': [('Termina el texto o el bloque y abre el paso a lo siguiente: llamada a la acción, pregunta o adelanto.', None)]},
    {'s': 'CardBody', 'r': [('Ej.: «Con esto termina 1.2.2; en la próxima veremos la página.»', None)]},
], 'PillTeal')
card(s, 2.0, 9.85, 14.3, 3.9, 'Expositivo · qué hay', [
    {'s': 'CardBody', 'r': [('El contrato formativo tiene dos modalidades: para la obtención de práctica profesional y para la formación '
                              'en alternancia con el empleo.', None)]}])
card(s, 17.5, 9.85, 14.3, 3.9, 'Explicativo · por qué', [
    {'s': 'CardBody', 'r': [('Se organiza en dos modalidades porque cada una responde a un punto de partida distinto: quien acaba de '
                              'titularse necesita práctica y quien alterna estudio y trabajo necesita compatibilidad de horarios.', None)]}], 'PillMagenta')
s.footer(PIE, '9')
s.notes('Qué decir: lee los dos párrafos del final seguidos y pregunta cuál explica.\n'
        'El expositivo responde a «qué hay» y el explicativo a «por qué es así»; mismo contenido, distinta intención.\n'
        'Este par es la pregunta 2 del test, así que conviene dejarlo muy claro.')

# ---------- 10 · LONGITUD ----------
s = Slide(d, 'Longitud')
head(s, 'BLOQUE 3 · ESTRUCTURA POR LONGITUD', 'Corto, medio y largo: tres decisiones, no tres caprichos',
     'La extensión se elige por el lector y el soporte; se mide contando líneas.')
card(s, 2.0, 6.15, 9.6, 5.4, 'Corto · 1–3 líneas', [
    {'s': 'CardBody', 'r': [('Hasta 35 palabras.', None)]},
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Transiciones, notas, pies de figura.', None)]},
        {'s': 'CardBody', 'r': [('Instrucciones y pantallas.', None)]},
        {'s': 'CardBody', 'r': [('Riesgo: si todo va así, el texto parece un listado.', None)]},
    ]}])
card(s, 12.1, 6.15, 9.6, 5.4, 'Medio · referencia', [
    {'s': 'CardBody', 'r': [('4–6 líneas · 60–80 palabras.', None)]},
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Cuerpo del manual didáctico.', None)]},
        {'s': 'CardBody', 'r': [('Una idea, su explicación y un ejemplo o dato.', None)]},
        {'s': 'CardBody', 'r': [('Riesgo: se queda corto si hay que matizar.', None)]},
    ]}], 'PillTeal')
card(s, 22.2, 6.15, 9.6, 5.4, 'Largo · 7–12 líneas', [
    {'s': 'CardBody', 'r': [('120–200 palabras.', None)]},
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Informes, argumentaciones, lectores expertos.', None)]},
        {'s': 'CardBody', 'r': [('Riesgo: muro de texto y abandono.', None)]},
        {'s': 'CardBody', 'r': [('Si lo usas, divide en párrafos con subtítulo.', None)]},
    ]}], 'PillMagenta')
band(s, 11.85, 2.35, 'El cálculo que lo explica',
     [{'s': 'Small', 'r': [('Una línea bien compuesta tiene 60–75 caracteres, que en castellano son 12–14 palabras. Seis líneas × 12 '
                            'palabras = 72. Por eso «4–6 líneas» y «60–80 palabras» describen casi lo mismo, y por eso puedes medir sin '
                            'contar caracteres.', None)]}])
s.text(2.3, 14.45, 29.2, 1.5, [
    {'s': 'H2', 'r': [('Tres correcciones de oficio', None)]},
    {'s': 'Small', 'r': [('En pantalla, baja un escalón; en columna estrecha (45 caracteres), acorta; en nivel 1, no pases de cuatro líneas.', None)]}])
s.footer(PIE, '10')
s.notes('Qué decir: haz la cuenta en voz alta con el grupo: 60 caracteres por línea, 12 palabras, seis líneas, 72 palabras.\n'
        'Después pide que abran un manual y cuenten líneas en tres párrafos al azar: casi siempre sale uno de más de diez.')

# ---------- 11 · ORACIONES ----------
s = Slide(d, 'Oraciones')
head(s, 'BLOQUE 4 · ESTRUCTURA POR ORACIONES', 'Simple y complejo: la complejidad está en la frase',
     'Un párrafo corto puede ser complejo; y al revés. Son dos ejes distintos.')
card(s, 2.0, 6.15, 14.3, 5.0, 'Simple', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Oraciones cortas, una principal por frase.', None)]},
        {'s': 'CardBody', 'r': [('Sin subordinadas encadenadas ni incisos.', None)]},
        {'s': 'CardBody', 'r': [('Hasta 25 palabras por frase.', None)]},
        {'s': 'CardBody', 'r': [('Se memoriza y se traslada bien a guion, diapositiva o audio.', None)]},
    ]}])
card(s, 17.5, 6.15, 14.3, 5.0, 'Complejo', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Subordinadas en cadena, incisos, enumeraciones largas.', None)]},
        {'s': 'CardBody', 'r': [('Aporta precisión: condiciones, causas, salvedades.', None)]},
        {'s': 'CardBody', 'r': [('Riesgo: ambigüedad y relectura.', None)]},
        {'s': 'CardBody', 'r': [('Más de 30 palabras o dos condiciones: hay que partir.', None)]},
    ]}], 'PillMagenta')
for x, tit, h in ((2.0, 'Antes · 52 palabras', 3.1), (17.5, 'Después · cuatro frases', 3.1)):
    s.rect('CardBg', x, 11.45, 14.3, h, desc='')
    s.text(x + 0.4, 11.62, 13.5, 0.5, [{'s': 'CardTitle', 'r': [(tit, None)]}])
ANTES = ('El alumno que no haya entregado la ficha antes del viernes, siempre que haya justificado la ausencia mediante el '
         'formulario que se encuentra en la plataforma y que el tutor haya validado la justificación, podrá realizar la '
         'recuperación en la fecha que determine el centro.')
DESPUES = ('Para recuperar, el alumno debe entregar la ficha antes del viernes. Si faltó, tiene que justificarlo con el formulario '
           'de la plataforma. El tutor valida la justificación y el centro fija la fecha. La recuperación no cuenta como segunda '
           'convocatoria.')
s.text(2.4, 12.2, 13.5, 2.2, [{'s': 'CardBody', 'r': [(ANTES, None)]}])
s.text(17.9, 12.2, 13.5, 2.2, [{'s': 'CardBody', 'r': [(DESPUES, None)]}])
band(s, 14.85, 1.55, 'Regla completa',
     [{'s': 'Small', 'r': [('Una idea por párrafo y una condición por frase. Con dos condiciones encadenadas, el alumno cumplirá una y '
                            'olvidará la otra.', None)]}])
s.footer(PIE, '11')
s.notes('Qué decir: lee la frase «Antes» de un tirón, sin respirar, y luego la versión corta. Pregunta qué requisito se perdieron al escuchar la primera.\n'
        'Cierra con las seis operaciones del documento de estudio: partir, sacar el inciso, deshacer la nominalización, poner el sujeto delante, quitar la pasiva y resolver la doble negación.')

# ---------- 12 · ALINEACIÓN (1 DE 2) ----------
s = Slide(d, 'Alineacion1')
head(s, 'BLOQUE 5 · DISEÑO GRÁFICO · 1 DE 2', 'Izquierda o justificada: dónde apoya el ojo',
     'Mismo texto, dos alineaciones. La diferencia no es estética: es de lectura.')
card(s, 2.0, 6.15, 14.3, 4.6, 'Izquierda o bandera', [
    {'s': 'CardBody', 'r': [('El texto se apoya en el margen izquierdo y todas las líneas empiezan en el mismo punto. El borde derecho queda '
                              'irregular, como una bandera, y el espacio entre palabras es siempre el mismo. La vista no tiene que '
                              'recolocarse en cada salto de línea.', None)]}])
card(s, 17.5, 6.15, 14.3, 4.6, 'Justificada', [
    {'s': 'CardBody', 'r': [('El texto se apoya en los dos márgenes, de modo que cada línea mide exactamente lo mismo. Para conseguirlo, el '
                              'programa reparte el espacio sobrante entre las palabras y, cuando la línea lleva términos muy largos o '
                              'pocas palabras, ese reparto deja huecos visibles.', None)]}], 'PillTeal')
card(s, 2.0, 10.9, 14.3, 3.2, 'Cuándo conviene', [
    {'s': 'CardBody', 'r': [('Espacio constante entre palabras, ritmo natural y punto de entrada fijo. Opción por defecto del cuerpo de '
                              'texto, sobre todo en pantalla y en lectura fácil.', None)]}])
card(s, 17.5, 10.9, 14.3, 3.2, 'Qué obliga', [
    {'s': 'CardBody', 'r': [('Bloque limpio y formal en columnas anchas. Sin partición de palabras produce calles o ríos; se corrige '
                              'partiendo palabras, no apretando el interletraje.', None)]}], 'PillMagenta')
s.footer(PIE, '12')
s.notes('Qué decir: proyecta las dos demos y pide que lean cada una en voz alta. La justificada se lee más despacio porque el hueco cambia en cada línea.\n'
        'Aclara que justificar no es un error: es una decisión con obligaciones (partición activa y 12–14 palabras por línea).')

# ---------- 13 · ALINEACIÓN (2 DE 2) ----------
s = Slide(d, 'Alineacion2')
head(s, 'BLOQUE 5 · DISEÑO GRÁFICO · 2 DE 2', 'Centrada, derecha y en curva: usos legítimos y límites',
     'Tres recursos de composición que no sirven para el cuerpo de texto.')
card(s, 2.0, 6.15, 9.6, 5.2, 'Centrada', [
    {'s': 'CardBody', 'r': [('Cada línea se equilibra en un eje central, de modo que el ojo busca el comienzo en un punto distinto en '
                              'cada renglón.', None)]},
    {'s': 'CardBody', 'r': [('Uso: ', 'AccentSpan'), ('titulares, portadas, poemas, pies breves. Nunca más de tres líneas.', None)]},
])
card(s, 12.1, 6.15, 9.6, 5.2, 'Derecha', [
    {'s': 'CardBody', 'r': [('Se apoya en el margen derecho. Recurso de composición, no de lectura continua.', None)]},
    {'s': 'CardBody', 'r': [('Uso: ', 'TealSpan'), ('firmas, fechas, créditos, cifras y lenguas que se escriben de derecha a izquierda.', None)]},
], 'PillTeal')
card(s, 22.2, 6.15, 9.6, 5.2, 'En curva o silueteada', [
    {'s': 'CardBody', 'r': [('El texto se adapta al contorno de una imagen o forma: las líneas siguen la silueta en lugar de acabar en un '
                              'margen recto.', None)]},
    {'s': 'CardBody', 'r': [('Uso: ', 'AccentSpan'), ('aperturas de unidad y material promocional. Rompe el rectángulo de lectura: fuera del '
                              'cuerpo de un manual.', None)]},
], 'PillMagenta')
band(s, 11.75, 2.8, 'Accesibilidad',
     [{'s': 'Small', 'r': [('Las WCAG 2.2 no prohíben justificar, pero las guías de lectura fácil y las asociaciones de dislexia recomiendan '
                            'alineación izquierda, sin justificar y sin partir palabras a mitad de línea. ', None),
                           ('Si el material va a usarse con alumnado diverso, la decisión ya está tomada.', 'AccentSpan')]}])
s.footer(PIE, '13')
s.notes('Qué decir: destaca que centrar y alinear a la derecha son recursos de composición, no de lectura: sirven para tres líneas y estorban en un párrafo.\n'
        'La demo en curva se ve mejor proyectada que explicada: deja que el grupo note que las líneas se acortan junto a la forma.')

# ---------- 14 · SANGRADO ----------
s = Slide(d, 'Sangrado')
head(s, 'BLOQUE 6 · EL SANGRADO', 'Primera línea y francés: dos sangrías, dos funciones',
     'La sangría no decora: señala dónde empieza un párrafo sin gastar una línea en blanco.')
card(s, 2.0, 6.15, 14.3, 5.0, 'Sangría de primera línea · 5–8 mm', [
    {'s': 'CardBody', 'r': [('La primera línea entra respecto al margen y el resto se apoya en él. Es la señal clásica del libro impreso: '
                              'el ojo detecta el escalón sin necesidad de aire entre párrafos.', None)]},
    {'s': 'CardBody', 'r': [('Con menos de cuatro milímetros no se percibe; con más de un centímetro, el párrafo se desequilibra.', None)]},
])
card(s, 17.5, 6.15, 14.3, 5.0, 'Sangría francesa · para listas', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('MF1443_3 — Materiales, medios y recursos didácticos.', None)]},
        {'s': 'CardBody', 'r': [('MF1444_3 — Impartición y tutorización de acciones formativas.', None)]},
        {'s': 'CardBody', 'r': [('MF1445_3 — Evaluación del proceso de enseñanza-aprendizaje.', None)]},
    ]},
    {'s': 'CardBody', 'r': [('La primera línea al margen y el resto sangrado: la primera palabra de cada entrada queda alineada.', None)]},
], 'PillTeal')
card(s, 2.0, 11.45, 14.3, 3.3, 'Dónde', [
    {'s': 'CardBody', 'r': [('La primera línea, en impreso de lectura continua. La francesa, en bibliografías, glosarios, índices y listas '
                              'donde la primera palabra debe alinearse.', None)]}])
card(s, 17.5, 11.45, 14.3, 3.3, 'Cómo', [
    {'s': 'CardBody', 'r': [('En el estilo de párrafo, nunca con tabulador ni con espacios. Al cambiar el cuerpo de letra, la sangría '
                              'hecha a mano se descuadra.', None)]}], 'PillMagenta')
s.footer(PIE, '14')
s.notes('Qué decir: aclara que «francesa» no alude al idioma: es una tradición tipográfica de diccionarios y bibliografías.\n'
        'Muestra en pantalla la diferencia entre aplicar la sangría al estilo y hacerlo con el tabulador: cambia el cuerpo de letra y la hecha a mano se rompe.')

# ---------- 15 · UNA SOLA SEÑAL ----------
s = Slide(d, 'UnaSenal')
head(s, 'BLOQUE 6 · LA REGLA DE ORO', 'Una sola señal: sangría o espacio',
     'El punto y aparte es obligatorio; la sangría y el espacio son alternativas, no sumandos.')
card(s, 2.0, 6.15, 14.3, 4.2, 'Combinaciones que funcionan', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Sangría, sin espacio → párrafo español. Impreso continuo.', None)]},
        {'s': 'CardBody', 'r': [('Sin sangría, con espacio → párrafo alemán. Digital y fichas.', None)]},
        {'s': 'CardBody', 'r': [('Sin sangría y sin espacio solo en textos muy breves, con título entre párrafos.', None)]},
    ]}])
card(s, 17.5, 6.15, 14.3, 4.2, 'Combinaciones que fallan', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Sangría + espacio: doble señal; los párrafos parecen secciones.', None)]},
        {'s': 'CardBody', 'r': [('Espacio + línea en blanco: dos espacios distintos para lo mismo.', None)]},
        {'s': 'CardBody', 'r': [('Sangría distinta en cada párrafo: delata el copia-pega.', None)]},
    ]}], 'PillMagenta')
band(s, 10.6, 2.35, 'Los cuatro errores que se ven en casi todas las entregas',
     [{'s': 'Small', 'r': [('Sangrar con tabulador o espacios · dejar la sangría de 1,25 cm del procesador y sumarle espacio · sangrar la primera '
                            'línea después de un título · aplicar sangría a las listas con viñeta, que ya tienen su propia entrada.', None)]}])
band(s, 13.2, 1.75, 'Decisión previa',
     [{'s': 'Small', 'r': [('La forma (sangría o espacio) se elige en la plantilla y se aplica como estilo de párrafo. ', None),
                           ('No se cambia a mitad del documento.', 'AccentSpan')]}])
s.footer(PIE, '15')
s.notes('Qué decir: pide que alguien abra un trabajo propio y cuente cuántas señales usa.\n'
        'La doble señal es el hallazgo más frecuente y el más fácil de corregir: se elige una, se aplica al estilo y el documento entero cambia en un clic.')

# ---------- 16 · LÍNEAS (1 DE 2) ----------
s = Slide(d, 'Lineas1')
head(s, 'BLOQUE 7 · LAS LÍNEAS · 1 DE 2', 'Llena, corta y sangrada: las tres que no son defecto',
     'Siete tipos de línea; solo cinco son fallos que hay que cazar.')
s.grid(2.0, 6.15, [5.6, 13.2, 11.0], [
    [('Línea', 'CellHeadText'), ('Qué es', 'CellHeadText'), ('Cuándo es defecto', 'CellHeadText')],
    [('Llena', 'CellTextB'), ('Ocupa todo el ancho de la caja y alcanza el margen derecho. Es la línea del cuerpo de texto.', 'CellSm'), ('No se corrige: es la referencia con la que se comparan las demás.', 'CellSm')],
    [('Corta', 'CellTextB'), ('Cierra el párrafo sin llegar al margen derecho, como esta. Es normal en la última línea.', 'CellSm'), ('Solo si queda por debajo de un cuarto del ancho; se reescribe la frase anterior.', 'CellSm')],
    [('Sangrada', 'CellTextB'), ('Entra respecto al margen porque abre un párrafo con sangría. Señala el inicio.', 'CellSm'), ('Solo si la sangría no coincide con la del resto del documento.', 'CellSm')],
    [('Regla de lectura', 'CellTextB'), ('Cuenta las líneas de cada párrafo y mira cómo acaba: llena, corta o sangrada.', 'CellSm'), ('Ese recuento, en dos minutos por página, detecta casi todos los defectos.', 'CellSm')],
], row_h=1.5, head_h=0.7, name='lineas1')
band(s, 13.75, 1.75, 'Antes de seguir',
     [{'s': 'Small', 'r': [('De los siete tipos, dos son estructurales (llena y sangrada) y cinco son defectos: corta en exceso, ladrona, '
                            'viuda, huérfana y perdida.', None)]}])
s.footer(PIE, '16')
s.notes('Qué decir: aclara el matiz que más se falla: la línea corta no es un error en sí; lo es cuando es tan corta que deja un hueco visible.\n'
        'La sangrada tampoco es un defecto si el estilo la prevé. Los cinco fallos de verdad vienen en la lámina siguiente.')

# ---------- 17 · LÍNEAS (2 DE 2) ----------
s = Slide(d, 'Lineas2')
head(s, 'BLOQUE 7 · LAS LÍNEAS · 2 DE 2', 'Ladrona, viuda, huérfana y perdida',
     'Cuatro defectos, cuatro correcciones. La viuda y la huérfana se confunden hasta en los manuales.')
s.grid(2.0, 6.15, [5.0, 12.4, 12.4], [
    [('Defecto', 'CellHeadText'), ('Se detecta', 'CellHeadText'), ('Se corrige', 'CellHeadText')],
    [('Ladrona', 'CellTextB'), ('Una palabra sola en la última línea.', 'CellSm'), ('Reescribir la frase anterior o ajustar el interletraje. Nunca con Intro.', 'CellSm')],
    [('Viuda', 'CellTextB'), ('La última línea del párrafo sube sola a la página nueva.', 'CellSm'), ('Control de viudas y huérfanas del procesador; ajustar el texto.', 'CellSm')],
    [('Huérfana', 'CellTextB'), ('La primera línea del párrafo se queda al pie de la página.', 'CellSm'), ('Bajar el párrafo completo a la página siguiente.', 'CellSm')],
    [('Perdida', 'CellTextB'), ('Renglón suelto entre dos párrafos.', 'CellSm'), ('Quitar el salto manual; usar «conservar con el siguiente».', 'CellSm')],
], row_h=1.6, head_h=0.7, name='lineas2')
band(s, 13.2, 2.05, 'Memoria rápida',
     [{'s': 'Small', 'r': [('La huérfana se queda sin su párrafo al pie; la viuda llega sola a la página nueva. ', None),
                           ('Algunos manuales invierten los nombres: si en la convocatoria usan la otra convención, mantén la que te pidan y explica el caso concreto.', None)]}])
s.footer(PIE, '17')
s.notes('Qué decir: regala la memoria rápida: la huérfana se queda sin su párrafo al pie; la viuda llega sola a la página nueva.\n'
        'Avisa de que algunos manuales invierten los nombres: si en la convocatoria usan la otra convención, mantén la que te pidan y explica siempre el caso concreto.')

# ---------- 18 · FORMAS DE PÁRRAFO ----------
s = Slide(d, 'Formas')
head(s, 'BLOQUE 8 · CLASIFICACIÓN SEGÚN SU FORMA', 'Ordinario, alemán y francés: cómo se señaliza el párrafo',
     'Solo hay dos recursos —sangría y espacio— y de sus combinaciones salen las cuatro formas del epígrafe.')
MUESTRA = 'Ponemos la mano en la puerta y comprobamos que no hay nadie detrás antes de abrir. El protocolo es siempre el mismo.'
MUESTRA2 = 'Dentro, la luz se enciende por tramos y el proyector tarda en arrancar.'
card(s, 2.0, 6.15, 9.6, 6.0, 'Ordinario / español', [
    {'s': 'CardBody', 'r': [(MUESTRA, None)]},
    {'s': 'CardBody', 'r': [(MUESTRA2, None)]},
    {'s': 'CardBody', 'r': [('Sangría de primera línea, sin espacio. Libro y manual impreso.', 'AccentSpan')]},
])
card(s, 12.1, 6.15, 9.6, 6.0, 'Alemán', [
    {'s': 'CardBody', 'r': [(MUESTRA, None)]},
    {'s': 'CardBody', 'r': [(MUESTRA2, None)]},
    {'s': 'CardBody', 'r': [('Sin sangría, con espacio posterior: la forma del documento digital.', 'TealSpan')]},
], 'PillTeal')
s.rect('CardW', 22.2, 6.15, 9.6, 6.0, desc='')
s.rect('PillMagenta', 22.2, 6.15, 0.14, 6.0, desc='')
s.text(22.65, 6.45, 8.7, 0.8, [{'s': 'CardTitle', 'r': [('Francés', None)]}])
s.text(22.65, 7.3, 8.7, 2.6, [{'t': 'ul', 'items': [
    {'s': 'CardBody', 'r': [('RD 659/2023 — Ordenación del Sistema de Formación Profesional.', None)]},
    {'s': 'CardBody', 'r': [('RD 1697/2011 — Certificados de profesionalidad, anexo IV.', None)]},
]}])
s.text(22.65, 10.3, 8.7, 1.4, [{'s': 'CardBody', 'r': [('Sangría francesa. Bibliografía, glosario, listas e índices.', 'AccentSpan')]}])
band(s, 12.45, 2.3, 'Ordinario y español son sinónimos en la práctica',
     [{'s': 'Small', 'r': [('Sangría de primera línea y sin espacio. Algunos manuales llaman «ordinario» al párrafo que solo se distingue por el '
                            'punto y aparte. Si te piden los cuatro tipos, identifica las señales y añade la nota: lo que se evalúa es que '
                            'reconozcas sangría, espacio y sangría francesa.', None)]}])
band(s, 14.85, 1.75, 'No mezclar',
     [{'s': 'Small', 'r': [('La forma se elige en la plantilla y se aplica como estilo de párrafo. Cambiarla entre capítulos hace que el lector '
                            'crea que pasa algo distinto.', None)]}])
s.footer(PIE, '18')
s.notes('Qué decir: la demo de las tres formas con el mismo texto es lo que hace entender el apartado.\n'
        'Aprovecha para advertir del error de la doble señal: sangría más espacio es la suma de español y alemán, y es la combinación que más se cuela en las entregas.')

# ---------- 19 · PÁRRAFO MODELO ----------
s = Slide(d, 'Modelo')
head(s, 'BLOQUE 9 · EJEMPLO INTEGRADOR', 'Un párrafo modelo, comentado decisión por decisión',
     'Setenta y seis palabras, cinco líneas y ninguna decisión al azar.')
MODELO = ('Antes de enviar el material a imprenta, conviene hacer una última revisión en papel. La pantalla engaña: los párrafos '
          'parecen más cortos y las calles de la justificación pasan desapercibidas. Imprime una página a tamaño real, colócala a '
          'la distancia de lectura y recorre el texto con el dedo. Si encuentras tres párrafos de más de diez líneas, dos líneas '
          'ladronas y una viuda al pie, no estás ante un problema de imprenta: tienes un texto que todavía no está compuesto.')
card(s, 2.0, 6.15, 29.8, 3.4, 'Manual · epígrafe 1.2.2 · pág. 24',
     [{'s': 'BodyS', 'r': [(MODELO, None)]}])
KPIS = [('76', 'palabras'), ('1', 'una idea'), ('4', 'frases'), ('2/3', 'última línea'), ('0', 'calles')]
for i, (num, label) in enumerate(KPIS):
    x = 2.0 + i * 6.05
    s.rect('CardW', x, 9.8, 5.6, 1.9, desc='')
    s.text(x + 0.35, 9.95, 4.9, 0.95, [{'s': 'BigNumS', 'r': [(num, None)]}])
    s.text(x + 0.35, 10.95, 4.9, 0.6, [{'s': 'KpiLabel', 'r': [(label, None)]}])
DEC = [
    ('1', 'Longitud: 5 líneas y 76 palabras, dentro del párrafo medio.'),
    ('2', 'Apertura: la idea va en la primera frase; el resto la sostiene.'),
    ('3', 'Oraciones: la más larga tiene 24 palabras y ninguna acumula dos condiciones.'),
    ('4', 'Alineación: izquierda, sin justificar, porque también se lee en pantalla.'),
    ('5', 'Forma: sin sangría y con espacio, párrafo alemán de ficha digital.'),
    ('6', 'Cierre: reorienta el problema y deja una tarea al lector.'),
]
for k, (num, txt) in enumerate(DEC):
    x = 2.0 if k < 3 else 17.5
    y = 12.15 + (k % 3) * 1.35
    s.rect('CardW', x, y, 14.3, 1.2, desc='')
    s.text(x + 0.35, y + 0.16, 1.1, 0.9, [{'s': 'BigNumS', 'r': [(num, None)]}])
    s.text(x + 1.5, y + 0.16, 12.4, 0.95, [{'s': 'CardBody', 'r': [(txt, None)]}])
s.footer(PIE, '19')
s.notes('Qué decir: lee el párrafo entero en voz alta y luego recorre las seis decisiones. Es el momento de la sesión en que el grupo entiende que componer es decidir.\n'
        'Y ahora, al revés: justifícalo en columna estrecha, ponle sangría y espacio, encadena subordinadas y deja una palabra sola al final. La diferencia entre los dos textos es, exactamente, el contenido de este epígrafe.\n'
        'Si hay tiempo, pide que reescriban el mismo párrafo para un nivel 1: bajará a cuatro frases cortas.')

# ---------- 20 · CHECKLIST ----------
s = Slide(d, 'Checklist')
head(s, 'BLOQUE 10 · CONTROL DE CALIDAD', 'Diez comprobaciones y cinco errores de entrega',
     'Lo que se revisa en dos minutos sobre una página impresa, antes de enviar el material.')
CHK1 = ['¿Una sola idea, anunciada en la primera frase?', '¿Entre cuatro y seis líneas, 60–80 palabras?',
        '¿Ninguna frase pasa de 25 palabras?', '¿Sin dos condiciones encadenadas en la misma frase?',
        '¿Izquierda, o justificada con partición activa?']
CHK2 = ['¿Una sola señal: sangría o espacio?', '¿Sangría de 5–8 mm aplicada al estilo?',
        '¿Cero líneas ladronas?', '¿Sin viudas ni huérfanas al pie de página?',
        '¿Sin calles en los párrafos justificados?']
for x, items in ((2.0, CHK1), (17.5, CHK2)):
    s.rect('CardW', x, 6.15, 14.3, 3.4, desc='')
    s.rect('PillTeal', x, 6.15, 0.14, 3.4, desc='')
    s.text(x + 0.5, 6.3, 13.3, 3.1,
           [{'t': 'ul', 'items': [{'s': 'CardBody', 'r': [(c, None)]} for c in items]}])
s.grid(2.0, 9.85, [5.0, 12.4, 12.4], [
    [('Error', 'CellHeadText'), ('Se ve así', 'CellHeadText'), ('Se corrige', 'CellHeadText')],
    [('Doble señal', 'CellTextB'), ('Sangría y espacio a la vez.', 'CellSm'), ('Elegir una y aplicarla al estilo.', 'CellSm')],
    [('Párrafo-muro', 'CellTextB'), ('Más de diez líneas seguidas.', 'CellSm'), ('Dividir por ideas, no por longitud.', 'CellSm')],
    [('Ladrona', 'CellTextB'), ('Una palabra sola al final.', 'CellSm'), ('Reescribir la frase anterior.', 'CellSm')],
    [('Tabulador', 'CellTextB'), ('Sangría que se descuadra al cambiar el cuerpo.', 'CellSm'), ('Estilo de párrafo, nunca tabulador.', 'CellSm')],
    [('Copia-pega', 'CellTextB'), ('Sangrías distintas en el mismo texto.', 'CellSm'), ('Unificar en la plantilla del documento.', 'CellSm')],
], row_h=1.02, head_h=0.7, name='errores')
s.text(2.3, 15.9, 29.2, 1.3,
       [{'s': 'Small', 'r': [('Prueba final: ', 'TealSpan'),
                             ('imprime una página a tamaño real, colócala a la distancia de lectura y recórrela con el dedo. Lo que no se '
                              'vea así, no se verá en pantalla.', None)]}])
s.footer(PIE, '20')
s.notes('Qué decir: reparte las diez comprobaciones entre el grupo y pide que cada persona aplique dos a un texto propio.\n'
        'Sale casi siempre la doble señal y la línea ladrona. Insiste en que la lista completa cabe en dos minutos por página.')

# ---------- 21 · TEST (1 DE 2) ----------
s = Slide(d, 'Test1')
head(s, 'TEST · PREGUNTAS 1 A 5', 'Definición, tipos, razón y estructura',
     'Una opción por pregunta. La clave comentada está en la lámina 23.')
QS = [
    ('Según su definición, un párrafo es…',
     ['Un bloque de líneas de altura fija.', 'Un texto entre punto y aparte que desarrolla una idea.',
      'Una oración con varias subordinadas.', 'Cualquier texto con una línea en blanco detrás.']),
    ('¿Qué diferencia hay entre un párrafo expositivo y uno explicativo?',
     ['El expositivo es siempre más largo.', 'El explicativo solo aparece en textos científicos.',
      'El expositivo ordena la información; el explicativo aclara por qué.', 'Son dos nombres del mismo tipo.']),
    ('«Toda acción formativa exige evaluación. Este taller es una acción formativa. Por tanto, exige evaluación.» Es…',
     ['Deductivo.', 'Inductivo.', 'Narrativo.', 'De cierre.']),
    ('Un párrafo de 60–80 palabras y cuatro a seis líneas es, por su longitud…',
     ['Corto.', 'Medio.', 'Largo.', 'Complejo.']),
    ('¿Qué señal indica que un párrafo es complejo según sus oraciones?',
     ['Que sus frases tienen menos de quince palabras.', 'Que ocupa más de diez líneas.',
      'Que lleva sangría francesa.', 'Que encadena subordinadas y acumula condiciones.']),
]
for i, (q, opts) in enumerate(QS):
    test_block(s, 6.15 + i * 2.12, i + 1, q, opts)
s.footer(PIE, '21')
s.notes('Qué decir: deja un minuto por pregunta y corrige en voz alta pidiendo la justificación, no solo la letra.\n'
        'La 2 y la 5 son las que separan a quien ha entendido los ejes de quien solo ha memorizado nombres.')

# ---------- 22 · TEST (2 DE 2) ----------
s = Slide(d, 'Test2')
head(s, 'TEST · PREGUNTAS 6 A 10', 'Alineación, líneas y formas',
     'Las cinco preguntas del bloque de diseño gráfico.')
QS = [
    ('Para un manual que también se lee en pantalla, la alineación recomendable es…',
     ['Justificada, con partición activada.', 'Centrada.', 'Izquierda o bandera.', 'Derecha.']),
    ('Justificas sin partir palabras y aparecen huecos blancos verticales. Ese defecto es…',
     ['Línea ladrona.', 'Calle o río.', 'Viuda.', 'Sangría francesa.']),
    ('La última línea de un párrafo lleva una sola palabra. Esa línea es…',
     ['Viuda.', 'Huérfana.', 'Ladrona.', 'Llena.']),
    ('¿Cuál de estas descripciones corresponde a una huérfana?',
     ['La última línea que sube sola a la página siguiente.', 'Un renglón descolgado por un salto manual.',
      'La línea que entra al abrir el párrafo.', 'La primera línea que queda sola al pie de la página.']),
    ('El párrafo alemán se caracteriza por…',
     ['Sangría de primera línea y sin espacio.', 'Sangría francesa con la primera línea al margen.',
      'Sin sangría y con espacio posterior.', 'Siempre justificado y con partición.']),
]
for i, (q, opts) in enumerate(QS):
    test_block(s, 6.15 + i * 2.12, i + 6, q, opts)
s.footer(PIE, '22')
s.notes('Qué decir: la 9 es la trampa clásica: la huérfana es la primera línea al pie y la viuda la última que sube.\n'
        'Corrige el test entero pidiendo la regla, no la letra, y vuelve a la lámina 17 con las maquetas si hay dudas.')

# ---------- 23 · CLAVE Y CIERRE ----------
s = Slide(d, 'Clave')
head(s, 'CLAVE Y CIERRE', 'Diez respuestas y a dónde vuelve cada una',
     'Corrige, suma y repasa solo lo fallado: cada pregunta señala su lámina.')
CLAVE = ['b', 'c', 'a', 'b', 'd', 'c', 'b', 'c', 'd', 'c']
for i, letra in enumerate(CLAVE):
    chip(s, 2.0 + (i % 5) * 6.05, 6.15 + (i // 5) * 1.35, 5.6, 1.2, str(i + 1), letra)
card(s, 2.0, 8.9, 14.3, 5.5, 'Qué repasa cada pregunta', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('1–2 · definición de párrafo y tipos por intención (láminas 3–9).', None)]},
        {'s': 'CardBody', 'r': [('3 · razonamiento deductivo frente a inductivo (lámina 8).', None)]},
        {'s': 'CardBody', 'r': [('4–5 · los dos ejes de estructura: longitud y oraciones (10–11).', None)]},
        {'s': 'CardBody', 'r': [('6–7 · alineación y defecto de la justificación (12–13).', None)]},
        {'s': 'CardBody', 'r': [('8–9 · líneas defectuosas y su nombre exacto (16–17).', None)]},
        {'s': 'CardBody', 'r': [('10 · las cuatro formas de párrafo (18).', None)]},
    ]}])
card(s, 17.5, 8.9, 14.3, 5.5, 'Para seguir', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Teoría ampliada del epígrafe 1.2.2, con las diez preguntas corregidas.', None)]},
        {'s': 'CardBody', 'r': [('Unidad 1 del MF1443_3 · resumen del epígrafe y epígrafes vecinos.', None)]},
        {'s': 'CardBody', 'r': [('1.2.3 · la página · el siguiente nivel de composición.', None)]},
        {'s': 'CardBody', 'r': [('Módulo MF1443_3 · índice completo.', None)]},
    ]}], 'PillTeal')
band(s, 14.75, 2.15, 'La idea que queda',
     [{'s': 'BodyS', 'r': [('Componer un párrafo es tomar tres decisiones —cuánto dice, cómo lo dice y cómo se ve— y poder justificar '
                            'cada una por el lector y el soporte. Todo lo demás es vocabulario.', None)]}])
s.footer(PIE, '23')
s.notes('Cierre: corrige el test con la clave de esta lámina y devuelve cada pregunta a su lámina de origen.\n'
        'La idea final es la de la banda: componer es decidir y poder justificar; los nombres de los doce tipos, de las siete '
        'líneas y de las cuatro formas son solo el vocabulario con el que se explica la decisión.\n'
        'Anuncia el 1.2.3 (la página) como siguiente nivel de composición.')

d.save(SRC + '.fodp')
d.save_alt(SRC + '.alt.json')
print('Generadas %d láminas en %s.fodp' % (Slide.n, SRC))
