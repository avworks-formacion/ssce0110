"""Genera `diapositivas_UA2_MF1442_3.fodp`: la UA 2 corregida y completada.

Sustituye a las tres capturas que entrega el centro (`Diapositivas UA2 MF1442.pdf`) por siete
láminas con la misma rejilla que la presentación del módulo. Las correcciones y los añadidos
están razonados en `../revision_diapositivas_UA2.md`:

1. Portada.
2. Estructura del certificado de profesionalidad (tres bloques + definiciones).
3. Estructura del módulo formativo (art. 5 RD 34/2008) y qué no forma parte de él.
4. Cadena UC → MF → UF con la regla de las 90 / 30 horas y ejemplos reales.
5. NUEVA · Vías de adquisición y acreditación parcial acumulable.
6. NUEVA · El MP0353: el módulo de prácticas profesionales no laborales.
7. Vigencia (LO 3/2022, RD 659/2023) y resumen de correcciones.

Uso: `cd MF1442_3/fuentes && python3 generar_diapositivas_ua2.py`
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from deck import Slide
from theme import build, head, card, kpi

d = build()

# ---------- 1 · PORTADA ----------
s = Slide(d, 'UA2 Portada')
s.rect('Dark', 0, 0, 33.867, 19.05)
s.rect('Accent', 0, 0, 0.55, 19.05)
s.rect('Accent2', 0.55, 0, 0.18, 19.05)
s.rect('PillTeal', 24.4, 1.75, 7.3, 1.15)
s.text(24.75, 1.97, 6.6, 0.8, [{'s': 'PillText', 'r': [('VERSIÓN CORREGIDA', None)]}])
s.text(2.3, 3.2, 21.0, 0.9, [{'s': 'Kicker', 'r': [('SSCE0110 · MF1442_3 · UA 2', None)]}])
s.text(2.3, 3.85, 24.0, 6.4, [{'s': 'TitleBig', 'r': [('Certificados de profesionalidad: del referente al aula', None)]}])
s.text(2.3, 8.3, 27.0, 1.4, [{'s': 'SubLight', 'r': [('Siete diapositivas que corrigen y completan el material del centro · 60 h · nivel 3', None)]}])
s.text(2.3, 15.4, 27.0, 0.9, [{'s': 'SubLight', 'r': [('CEFI Formación (Almonte) · 24/11/2026 → 04/12/2026', None)]}])
s.text(2.3, 16.35, 28.0, 0.9, [{'s': 'Small', 'r': [('Fuente: RD 1697/2011 (anexo IV) y RD 34/2008 · Revisión en revision_diapositivas_UA2.md', None)]}])

# ---------- 2 · ESTRUCTURA DEL CERTIFICADO ----------
s = Slide(d, 'UA2 Certificado')
head(s, '01 · REFERENTE DEL CERTIFICADO', 'Estructura del certificado de profesionalidad',
     'Tres bloques y cada pieza con su nombre oficial: lo que se pregunta y lo que se confunde.')
card(s, 2.0, 6.1, 9.6, 3.7, 'Perfil profesional',
     [{'s': 'CardBody', 'r': [('Referente ocupacional. Competencia general, unidades de competencia con sus realizaciones y criterios de realización, contexto y ocupaciones.', None)]}])
card(s, 12.1, 6.1, 9.6, 3.7, 'Formación del certificado',
     [{'s': 'CardBody', 'r': [('Referente formativo. Módulos formativos con capacidades, criterios de evaluación y contenidos; y el módulo de formación práctica (MP0353).', None)]}], 'PillTeal')
card(s, 22.2, 6.1, 9.6, 3.7, 'Prescripciones',
     [{'s': 'CardBody', 'r': [('Formadores de cada módulo (titulación y experiencia) y requisitos mínimos de espacios, instalaciones y equipamiento.', None)]}], 'PillMagenta')
s.grid(2.0, 10.2, [5.2, 24.6], [
    [('Concepto', 'CellHeadText'), ('Definición', 'CellHeadText')],
    [('Competencia general', 'CellTextB'), ('Cometido y funciones esenciales del profesional, en una frase.', 'CellSm')],
    [('Unidad de competencia', 'CellTextB'), ('Cada función profesional; es la unidad mínima que se acredita.', 'CellSm')],
    [('Realización profesional', 'CellTextB'), ('Elementos de la competencia: el resultado que se espera de la actividad.', 'CellSm')],
    [('Criterio de realización', 'CellTextB'), ('Nivel aceptable de cada realización profesional; guía para evaluar.', 'CellSm')],
    [('Capacidad', 'CellTextB'), ('Resultado de aprendizaje del módulo: lo que la persona debe saber hacer.', 'CellSm')],
    [('Criterio de evaluación', 'CellTextB'), ('Conducta observable que demuestra la capacidad.', 'CellSm')],
    [('Contenidos formativos', 'CellTextB'), ('Desarrollo de las capacidades, ordenado en bloques.', 'CellSm')],
    [('Contexto', 'CellTextB'), ('Ámbito y condiciones en los que se desarrolla la formación.', 'CellSm')],
], row_h=0.70, head_h=0.80, name='cert')
s.footer('MF1442_3 · UA 2 · Diapositivas corregidas', '2')

# ---------- 3 · ESTRUCTURA DEL MÓDULO FORMATIVO ----------
s = Slide(d, 'UA2 Modulo formativo')
head(s, '02 · REFERENTE FORMATIVO', 'Estructura del módulo formativo',
     'Lo que declara cada módulo del catálogo (art. 5 del RD 34/2008) y lo que no declara.')
card(s, 2.0, 6.0, 9.6, 5.7, 'Datos de identificación',
     [{'t': 'ul', 'items': [
         {'s': 'CardBody', 'r': [('Denominación y código alfanumérico.', None)]},
         {'s': 'CardBody', 'r': [('Nivel de cualificación (3 en MF1442_3).', None)]},
         {'s': 'CardBody', 'r': [('Unidad de competencia asociada: UC1442_3.', None)]},
         {'s': 'CardBody', 'r': [('Duración en horas: 60 h.', None)]},
         {'s': 'CardBody', 'r': [('Requisitos de acceso del alumnado.', None)]},
     ]}])
card(s, 12.1, 6.0, 9.6, 5.7, 'Especificaciones de la formación',
     [{'t': 'ul', 'items': [
         {'s': 'CardBody', 'r': [('Capacidades y sus criterios de evaluación.', None)]},
         {'s': 'CardBody', 'r': [('Capacidades que exigen entorno real de trabajo.', None)]},
         {'s': 'CardBody', 'r': [('Contenidos que permiten alcanzarlas.', None)]},
         {'s': 'CardBody', 'r': [('Unidades formativas, si las hay.', None)]},
         {'s': 'CardBody', 'r': [('Orientaciones metodológicas.', None)]},
     ]}], 'PillTeal')
card(s, 22.2, 6.0, 9.6, 5.7, 'Parámetros de contexto',
     [{'t': 'ul', 'items': [
         {'s': 'CardBody', 'r': [('Perfil del formador de cada módulo.', None)]},
         {'s': 'CardBody', 'r': [('Espacios e instalaciones.', None)]},
         {'s': 'CardBody', 'r': [('Equipamientos.', None)]},
         {'s': 'CardBody', 'r': [('Criterios de acceso del alumnado.', None)]},
     ]}], 'PillMagenta')
s.rect('CardBg', 2.0, 12.2, 29.8, 3.2)
s.text(2.4, 12.4, 29.0, 2.9, [
    {'s': 'H2', 'r': [('Dos avisos que la diapositiva del centro no da', None)]},
    {'s': 'Small', 'r': [('Formación asociada: ', 'AccentSpan'), ('los «MF 1 … N» son la relación de módulos del certificado, no una pieza del módulo; cada MF solo declara su UC asociada.', None)]},
    {'s': 'Small', 'r': [('Entorno real de trabajo: ', 'AccentSpan'), ('esa nota cuelga de las capacidades, no de los criterios de evaluación; es lo que justifica el MP0353.', None)]},
])
s.footer('MF1442_3 · UA 2 · Diapositivas corregidas', '3')

# ---------- 4 · CADENA UC → MF → UF ----------
s = Slide(d, 'UA2 Cadena')
head(s, '03 · CADENA DE CONCRECIÓN', 'Del certificado al aula: UC, MF y UF',
     'La regla de las 90 horas no es la duración del módulo: dice cuándo puede dividirse.')
cadena = [
    (2.0, 'Certificado', 'Se configura por unidades de competencia y su formación asociada.', 'PillIndigo'),
    (9.9, 'Unidad de competencia', 'La unidad mínima acreditable; cada UC tiene un módulo asociado.', 'PillTeal'),
    (17.8, 'Módulo formativo', 'Bloque de formación con duración fija: 60 h en MF1442_3.', 'PillMagenta'),
    (25.7, 'Unidad formativa', 'División interna del módulo, con capacidades, CE y contenidos.', 'PillAmber'),
]
for x, titulo, cuerpo, pill in cadena:
    card(s, x, 6.0, 6.9, 3.6, titulo, [{'s': 'CardBody', 'r': [(cuerpo, None)]}], pill)
    if x < 25:
        s.text(x + 6.9, 7.2, 1.0, 1.0, [{'s': 'ArrowSpan', 'r': [('→', None)]}])
s.rect('CardBg', 2.0, 10.0, 29.8, 1.5)
s.text(2.4, 10.15, 29.0, 1.3, [{'s': 'Small', 'r': [
    ('Regla (art. 6 RD 34/2008): ', 'AccentSpan'),
    ('solo los módulos de más de 90 h pueden dividirse en UF; ninguna UF por debajo de 30 h; con carácter general, máximo tres UF por módulo.', None)]}])
s.grid(2.0, 12.2, [8.4, 4.4, 17.0], [
    [('Módulo', 'CellHeadText'), ('Horas', 'CellHeadText'), ('¿Tiene unidades formativas?', 'CellHeadText')],
    [('MF1442_3', 'CellTextB'), ('60 h', 'CellSm'), ('No: no supera las 90 h, así que no se divide.', 'CellSm')],
    [('MF1446_3', 'CellTextB'), ('30 h', 'CellSm'), ('No: tampoco supera el umbral.', 'CellSm')],
    [('MF1444_3', 'CellTextB'), ('100 h', 'CellSm'), ('Sí: dos unidades formativas.', 'CellSm')],
    [('MP0353', 'CellTextB'), ('40 h', 'CellSm'), ('No es un módulo del catálogo: es formación práctica.', 'CellSm')],
], row_h=0.85, head_h=0.85, name='cad')
s.footer('MF1442_3 · UA 2 · Diapositivas corregidas', '4')

# ---------- 5 · VÍAS DE ADQUISICIÓN (nueva) ----------
s = Slide(d, 'UA2 Vias')
head(s, '04 · VÍAS DE ADQUISICIÓN', 'Cómo se obtiene el certificado',
     'Tres caminos y una regla de acumulación: no hay examen único nacional.')
card(s, 2.0, 6.0, 9.6, 4.2, 'Formación',
     [{'s': 'CardBody', 'r': [('Cursar y superar la formación del certificado en un centro autorizado, presencial o en línea.', None)]}])
card(s, 12.1, 6.0, 9.6, 4.2, 'Experiencia y vías no formales',
     [{'s': 'CardBody', 'r': [('Acreditar las competencias adquiridas trabajando o por vías no formales, con el procedimiento de la administración.', None)]}], 'PillTeal')
card(s, 22.2, 6.0, 9.6, 4.2, 'Vía mixta',
     [{'s': 'CardBody', 'r': [('Combinar formación y acreditación parcial: lo ya acreditado no se repite.', None)]}], 'PillMagenta')
s.rect('CardBg', 2.0, 10.7, 29.8, 2.2)
s.text(2.4, 10.9, 29.0, 1.9, [
    {'s': 'H2', 'r': [('Acreditación parcial acumulable', None)]},
    {'s': 'Small', 'r': [('Cada UF se certifica por separado; superar todas las UF de un módulo da derecho a la certificación del módulo y a acreditar su UC. Con todas las UC se obtiene el certificado completo.', None)]},
])
card(s, 2.0, 13.4, 14.3, 2.9, 'Validez',
     [{'s': 'CardBody', 'r': [('Oficial y válida en todo el territorio nacional; la expide la administración laboral competente.', None)]}], 'PillAmber')
card(s, 17.5, 13.4, 14.3, 2.9, 'Cuidado',
     [{'s': 'CardBody', 'r': [('Superar un módulo no da el certificado completo: acredita su unidad de competencia.', None)]}], 'PillAmber')
s.footer('MF1442_3 · UA 2 · Diapositivas corregidas', '5')

# ---------- 6 · MP0353 (nueva) ----------
s = Slide(d, 'UA2 Practicas')
head(s, '05 · EL MÓDULO DE PRÁCTICAS', 'MP0353: las 40 horas de prácticas',
     'El módulo que no tiene UC: existe para completar las capacidades en un entorno real de trabajo.')
x = 2.0
for num, label in (('40 h', 'Prácticas no laborales'), ('11', 'Sesiones del cronograma'),
                   ('0', 'UC propia'), ('Nivel 3', 'Cualificación')):
    kpi(s, x, 6.0, 6.9, num, label)
    x += 7.4
card(s, 2.0, 9.4, 9.6, 4.2, 'Qué es',
     [{'s': 'CardBody', 'r': [('Formación práctica en centros de trabajo que integra las UC1442_3 a UC1446_3. No pertenece al catálogo de módulos formativos.', None)]}])
card(s, 12.1, 9.4, 9.6, 4.2, 'Cómo se evalúa',
     [{'s': 'CardBody', 'r': [('Diario de prácticas, una sesión impartida y el informe final, con rúbrica y seguimiento del tutor de empresa.', None)]}], 'PillTeal')
card(s, 22.2, 9.4, 9.6, 4.2, 'Exención',
     [{'s': 'CardBody', 'r': [('Por experiencia profesional acreditada. El manual fija 6 meses, pero la exención la resuelve la administración: comprueba la convocatoria.', None)]}], 'PillMagenta')
s.rect('CardBg', 2.0, 13.9, 29.8, 1.5)
s.text(2.4, 14.05, 29.0, 1.2, [{'s': 'Small', 'r': [
    ('En el cronograma: ', 'AccentSpan'),
    ('25/02/2027 → 12/03/2027, once sesiones de unas 3,6 h. No son horas de aula: son prácticas.', None)]}])
s.footer('MF1442_3 · UA 2 · Diapositivas corregidas', '6')

# ---------- 7 · VIGENCIA Y FUENTES ----------
s = Slide(d, 'UA2 Vigencia')
head(s, '06 · VIGENCIA Y FUENTES', 'Qué cambia en el aula y qué se ha corregido',
     'El manual conserva la redacción de 2011; el SSCE0110 ya tiene certificado sustituto.')
card(s, 2.0, 6.0, 14.3, 4.4, 'Marco vigente',
     [{'t': 'ul', 'items': [
         {'s': 'CardBody', 'r': [('LO 3/2022: cinco grados de oferta (A–E) y tres niveles de competencia.', None)]},
         {'s': 'CardBody', 'r': [('RD 659/2023: nuevo modelo de certificados profesionales (grado C).', None)]},
         {'s': 'CardBody', 'r': [('SSC_C_017_5B (RD 86/2026) sustituye al SSCE0110.', None)]},
         {'s': 'CardBody', 'r': [('En el examen manda el manual del curso y su anexo IV.', None)]},
     ]}])
card(s, 17.5, 6.0, 14.3, 4.4, 'Correcciones a las diapositivas del centro',
     [{'t': 'ul', 'items': [
         {'s': 'CardBody', 'r': [('Definición de certificado: acreditación oficial, no «un documento».', None)]},
         {'s': 'CardBody', 'r': [('La nota de entorno real de trabajo va con las capacidades.', None)]},
         {'s': 'CardBody', 'r': [('Las 90 h son el umbral de división en UF, no la duración del módulo.', None)]},
         {'s': 'CardBody', 'r': [('La formación asociada pertenece a la estructura del certificado.', None)]},
     ]}], 'PillTeal')
s.rect('CardBg', 2.0, 10.9, 29.8, 3.4)
s.text(2.4, 11.1, 29.0, 3.1, [
    {'s': 'H2', 'r': [('Fuentes y material propio', None)]},
    {'s': 'Small', 'r': [('RD 1697/2011, anexo IV', 'AccentSpan'), (' (certificado SSCE0110: MF1442_3, 60 h).', None)]},
    {'s': 'Small', 'r': [('RD 34/2008, arts. 2, 4, 5, 5 bis y 6', 'AccentSpan'), (' (derogado por el RD 659/2023, salvo el anexo IV).', None)]},
    {'s': 'Small', 'r': [('Material propio: ', 'AccentSpan'), ('modulo_MF1442_3.html (UD 2), modulo_MP0353.html y revision_diapositivas_UA2.md.', None)]},
])
s.footer('MF1442_3 · UA 2 · Diapositivas corregidas · Aj Fonts', '7')

d.save('diapositivas_UA2_MF1442_3.fodp')
print('slides:', Slide.n)
