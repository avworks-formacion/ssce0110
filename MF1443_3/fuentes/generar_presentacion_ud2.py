#!/usr/bin/env python3
"""Genera la presentación de 10 diapositivas de la UD 2 del MF1443_3.

Es la pieza que pide el entregable «presentación de 10 diapositivas aplicando
las reglas de diseño»: el contenido es la propia unidad (medios y recursos
gráficos) y la forma aplica lo que la unidad enseña —una idea por lámina,
letra grande, contraste, alt text y notas del orador—.

Uso:
    python3 generar_presentacion_ud2.py
    soffice --headless --convert-to pptx --outdir .. presentacion_MF1443_3_UD2.fodp
    soffice --headless --convert-to pdf  --outdir .. presentacion_MF1443_3_UD2.fodp
    python3 postprocess_pptx.py ../presentacion_MF1443_3_UD2.pptx \
            --alt presentacion_MF1443_3_UD2.alt.json
    python3 check_deck.py ../presentacion_MF1443_3_UD2.pptx --strict

El `.fodp` y el mapa de alt text se quedan en esta carpeta, junto al generador;
en la raíz del módulo solo viven los entregables (`.pptx` y `.pdf`).
"""
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

from deck import Slide                      # noqa: E402
from theme import build, head, card, kpi    # noqa: E402

# Origen (esta carpeta): el .fodp y el mapa de alt text acompañan al generador.
SRC = os.path.join(BASE, 'presentacion_MF1443_3_UD2')

AUTOR = 'Aj Fonts · CEFI Formación (Almonte)'
TITULO = 'Planificación y utilización de medios y recursos gráficos · MF1443_3 · UD 2'


d = build()
d.meta(
    title=TITULO,
    author=AUTOR,
    subject='SSCE0110 · MF1443_3 · Unidad 2',
    description=('Diez diapositivas de la UD 2: tipos de medios y recursos gráficos, '
                 'ubicación en el aula, recomendaciones de uso y guión de una sesión.'),
    keywords='SSCE0110, MF1443_3, UD 2, medios gráficos, recursos didácticos, accesibilidad',
)

# ---------- 1 · PORTADA ----------
s = Slide(d, 'Portada')
s.rect('Dark', 0, 0, 33.867, 19.05, name='fondo', desc='')
s.rect('Accent', 0, 0, 0.55, 19.05, desc='')
s.rect('Accent2', 0.55, 0, 0.18, 19.05, desc='')
s.rect('PillTeal', 24.6, 1.75, 7.1, 1.15, desc='')
s.text(24.95, 1.97, 6.4, 0.8, [{'s': 'PillText', 'r': [('UD 2 · 15 H', None)]}])
s.text(2.3, 3.2, 22.0, 0.9, [{'s': 'Kicker', 'r': [('SSCE0110 · MF1443_3 · UNIDAD 2', None)]}])
s.text(2.3, 3.85, 28.6, 6.2,
       [{'s': 'TitleBig', 'r': [('Planificación y utilización de medios y recursos gráficos', None)]}])
s.text(2.3, 10.6, 27.0, 2.2,
       [{'s': 'SubLight', 'r': [('Diez diapositivas: tipos de medios, ubicación en el aula, uso y guión de una sesión.', None)]}])
s.text(2.3, 15.4, 27.0, 0.9,
       [{'s': 'SubLight', 'r': [('CEFI Formación (Almonte) · 09/12/2026 → 23/12/2026', None)]}])
s.text(2.3, 16.3, 28.0, 0.9,
       [{'s': 'Small', 'r': [('Material propio · RD 1697/2011 (anexo IV), modificado por RD 625/2013', None)]}])
s.notes('Portada de la unidad 2. Duración orientativa: 15 horas del módulo.\n'
        'Presenta la unidad como un cambio de sitio del material: en la UD 1 se llevaba en la mano; aquí se queda en la pared.\n'
        'Avisa de que las diez láminas son el índice y que el desarrollo completo está en la teoría publicada.')

# ---------- 2 · OBJETIVOS ----------
s = Slide(d, 'Objetivos')
head(s, '00 · OBJETIVOS', 'Al terminar la unidad sabrás…',
     'Seis resultados observables; la teoría de la UD 2 los desarrolla uno a uno.')
card(s, 2.0, 6.2, 9.6, 4.2, 'Mirar y decidir', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Distinguir los tipos de medios y su función.', None)]},
        {'s': 'CardBody', 'r': [('Elegir el medio por objetivo, grupo y espacio.', None)]},
    ]}])
card(s, 12.1, 6.2, 9.6, 4.2, 'Colocar y usar', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Ubicarlo con criterios de visibilidad y luz.', None)]},
        {'s': 'CardBody', 'r': [('Diseñar un guión de uso con evidencias.', None)]},
    ]}], 'PillTeal')
card(s, 22.2, 6.2, 9.6, 4.2, 'Anticipar y cumplir', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Resolver imprevistos sin depender de la tecnología.', None)]},
        {'s': 'CardBody', 'r': [('Integrar PRL y accesibilidad en el uso diario.', None)]},
    ]}], 'PillMagenta')
s.rect('CardBg', 2.0, 11.7, 29.8, 2.6, name='banda-idea', desc='')
s.text(2.4, 11.85, 29.0, 2.3, [
    {'s': 'H2', 'r': [('La idea que ordena la unidad', None)]},
    {'s': 'Small', 'r': [('Un medio gráfico no apoya la explicación: ', None),
                          ('ocupa el sitio de la explicación durante unos segundos', 'AccentSpan'),
                          ('. Si en ese tiempo no muestra, ordena o provoca algo que la voz sola no consigue, el medio sobra. Y si el grupo no lo ve, no existe.', None)]},
])
s.footer('MF1443_3 · UD 2 · Medios y recursos gráficos', '2')
s.notes('Lee los seis resultados y conecta cada uno con una lámina posterior.\n'
        'La idea de la banda inferior es el criterio de todas las decisiones: el medio ocupa un tiempo y un espacio; si no aporta, resta.\n'
        'Pregunta al grupo por un medio que hayan visto usar sin función: suele salir el Power Point leído de principio a fin.')

# ---------- 3 · CONCEPTO ----------
s = Slide(d, 'Concepto')
head(s, '01 · CONCEPTO', 'Qué convierte un objeto en medio gráfico',
     'Tres rasgos que lo separan del material impreso (UD 1) y del multimedia (UD 3).')
card(s, 2.0, 6.1, 9.6, 3.6, 'Estático',
     [{'s': 'CardBody', 'r': [('La información no avanza sola: el ritmo lo marca quien explica.', None)]}])
card(s, 12.1, 6.1, 9.6, 3.6, 'En el espacio',
     [{'s': 'CardBody', 'r': [('Se consulta a la vez que se habla y comparte aula con el grupo.', None)]}], 'PillTeal')
card(s, 22.2, 6.1, 9.6, 3.6, 'Visible para todos',
     [{'s': 'CardBody', 'r': [('Su éxito depende de la distancia, la altura y la luz, no solo del diseño.', None)]}], 'PillMagenta')
s.grid(2.0, 10.3, [6.6, 23.2], [
    [('Función', 'CellHeadText'), ('Qué hace y cuándo se nota', 'CellHeadText')],
    [('Mostrar', 'CellTextB'), ('Trae al aula lo que no está: un lugar, un objeto, un rostro. Se nota cuando el grupo reconoce algo que antes solo imaginaba.', 'CellSm')],
    [('Ordenar', 'CellTextB'), ('Hace visible una estructura: pasos, causas, partes. Se nota cuando alguien puede resumir el esquema con sus palabras.', 'CellSm')],
    [('Señalar', 'CellTextB'), ('Fija la atención en un detalle concreto. Se nota cuando las preguntas se dirigen al punto marcado.', 'CellSm')],
    [('Provocar', 'CellTextB'), ('Plantea un contraste, un error o un caso que obliga a tomar postura. Se nota cuando aparece discusión.', 'CellSm')],
    [('Fijar', 'CellTextB'), ('Deja a la vista lo esencial para consultarlo durante la práctica. Se nota cuando el grupo deja de preguntar lo que ya está escrito.', 'CellSm')],
], row_h=0.92, head_h=0.8, name='funciones')
s.footer('MF1443_3 · UD 2 · Medios y recursos gráficos', '3')
s.notes('Los tres rasgos separan el medio gráfico del impreso y del multimedia; sirven para justificar por qué un cartel no es un documento.\n'
        'Recorre la tabla con un ejemplo por función y pide al grupo que proponga otro. La columna «se nota cuando» es la que convierte la función en evidencia observable.\n'
        'Cierra con la advertencia de la teoría: el efecto novedad no demuestra aprendizaje; si el medio solo entretiene, no evalúa.')

# ---------- 4 · TIPOS (1 DE 2) ----------
s = Slide(d, 'Tipos 1')
head(s, '02 · TIPOS (1 DE 2)', 'Pizarra y rotafolio: el medio se construye delante del grupo',
     'Dos medios baratos que fallan por la misma razón: se usan como decorado.')
card(s, 2.0, 6.0, 14.3, 4.8, 'Pizarra tradicional y pizarra blanca', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Para qué: ', 'AccentSpan'), ('ordenar pasos, fijar vocabulario y resolver dudas en el momento.', None)]},
        {'s': 'CardBody', 'r': [('Cómo: ', 'AccentSpan'), ('escribe de pie, deja lo esencial y borra el resto al terminar la idea.', None)]},
        {'s': 'CardBody', 'r': [('Límite: ', 'AccentSpan'), ('no se fotografía; si importa, pásalo a un cartel o a la guía.', None)]},
    ]}])
card(s, 17.5, 6.0, 14.3, 4.8, 'Rotafolio o papelógrafo', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Para qué: ', 'TealSpan'), ('dejar una idea fija mientras el grupo trabaja.', None)]},
        {'s': 'CardBody', 'r': [('Cómo: ', 'TealSpan'), ('una hoja por idea, letra gruesa y esquina doblada para volver.', None)]},
        {'s': 'CardBody', 'r': [('Límite: ', 'TealSpan'), ('compite con la pizarra; tapa lo que ya no toca.', None)]},
    ]}], 'PillTeal')
s.rect('CardBg', 2.0, 12.3, 29.8, 2.1, name='banda-regla', desc='')
s.text(2.4, 12.45, 29.0, 1.8, [
    {'s': 'H2', 'r': [('Regla práctica', None)]},
    {'s': 'Small', 'r': [('La pizarra se construye con el grupo, no se lee: si lo escribes todo antes, el grupo llega tarde a la explicación y tú acabas de espaldas.', None)]},
])
s.footer('MF1443_3 · UD 2 · Medios y recursos gráficos', '4')
s.notes('La pizarra es el único medio que se construye en directo: su valor está en el orden en que aparecen las ideas.\n'
        'Demuestra la diferencia: escribe tres pasos con el grupo y luego borra el intermedio; se ve al instante por qué el orden importa.\n'
        'El rotafolio sirve para lo que debe quedarse fijo; si se llena de hojas, deja de ser un apoyo y pasa a ser un archivo.')

# ---------- 5 · TIPOS (2 DE 2) ----------
s = Slide(d, 'Tipos 2')
head(s, '03 · TIPOS (2 DE 2)', 'Cartel, mural, mapas, objetos y tarjetas',
     'Cada medio tiene un verbo: mostrar, ordenar, señalar o provocar.')
card(s, 2.0, 6.0, 14.3, 3.4, 'Cartel y mural',
     [{'s': 'CardBody', 'r': [('Una sola idea, legible a cinco metros: titular, imagen y poco más. El mural añade la ventaja de construirse entre todos.', None)]}])
card(s, 17.5, 6.0, 14.3, 3.4, 'Mapas, planos y esquemas',
     [{'s': 'CardBody', 'r': [('Ordenan el territorio o el proceso. Se usan señalando con el dedo el punto exacto, no describiéndolos de memoria.', None)]}], 'PillTeal')
card(s, 2.0, 10.4, 14.3, 3.4, 'Imágenes y objetos reales',
     [{'s': 'CardBody', 'r': [('Acercan lo que no está en el aula. Cuida la escala, la licencia y el texto alternativo de cada imagen.', None)]}], 'PillMagenta')
card(s, 17.5, 10.4, 14.3, 3.4, 'Tarjetas y organizadores',
     [{'s': 'CardBody', 'r': [('Clasifican, comparan y obligan a decidir. Se manipulan, se reordenan y dejan ver el razonamiento del grupo.', None)]}], 'PillAmber')
s.footer('MF1443_3 · UD 2 · Medios y recursos gráficos', '5')
s.notes('Cuatro familias con cuatro verbos distintos. Pide un ejemplo de cada una en el contexto del certificado que estén trabajando.\n'
        'En imágenes y objetos, recuerda las tres comprobaciones: escala, licencia y texto alternativo. Es el puente con el entregable de licencias.\n'
        'Las tarjetas son el medio más participativo y el más fácil de convertir en evidencia: se recogen al final y se fotografía el resultado.')

# ---------- 6 · UBICACIÓN ----------
s = Slide(d, 'Ubicacion')
head(s, '04 · ESPACIO', 'Si no se ve, no existe',
     'Altura, distancia, ángulo y luz: cuatro números resuelven casi todos los problemas.')
for x, num, label in ((2.0, '90 cm', 'borde inferior del soporte'),
                      (9.8, '1 cm', 'de letra por cada 2,5–3 m'),
                      (17.6, '60°', 'cono de visión cómodo'),
                      (25.4, '300–500', 'lux sobre la superficie')):
    kpi(s, x, 6.1, 7.3, num, label)
s.grid(2.0, 9.7, [8.0, 8.0, 13.8], [
    [('Distancia', 'CellHeadText'), ('Altura de letra', 'CellHeadText'), ('Dónde se usa', 'CellHeadText')],
    [('3 m', 'CellTextB'), ('1,2 cm', 'CellSm'), ('Aula pequeña o sala de reuniones', 'CellSm')],
    [('8 m', 'CellTextB'), ('3,2 cm', 'CellSm'), ('Aula estándar de formación', 'CellSm')],
    [('12 m', 'CellTextB'), ('4,3 cm', 'CellSm'), ('Salón de actos o patio', 'CellSm')],
], row_h=0.9, head_h=0.8, name='distancias')
s.rect('CardBg', 2.0, 13.9, 29.8, 2.2, name='banda-luz', desc='')
s.text(2.4, 14.05, 29.0, 1.9, [
    {'s': 'H2', 'r': [('La luz decide más que el diseño', None)]},
    {'s': 'Small', 'r': [('Nunca proyectes sobre la pizarra: el reflejo borra la mitad del texto. Si hay ventana detrás, baja la persiana o cambia el soporte de sitio.', None)]},
])
s.footer('MF1443_3 · UD 2 · Medios y recursos gráficos', '6')
s.notes('Los cuatro números son la parte más práctica de la unidad: 90 cm, 1 cm por cada 2,5–3 m, 60 grados y 300–500 lux.\n'
        'Mide en el aula con el grupo: altura real del borde inferior y distancia desde la última fila. Suele aparecer el problema del proyector sobre la pizarra.\n'
        'Recuerda que la tabla de distancias es una referencia de letra mínima, no una receta: si hay duda, siempre más grande.')

# ---------- 7 · USO ----------
s = Slide(d, 'Uso')
head(s, '05 · USO', 'Antes, durante y después: la regla de los 15 minutos',
     'El medio entra cuando aporta y sale cuando ya no aporta; si no, ocupa el sitio del grupo.')
card(s, 2.0, 6.1, 9.6, 4.3, 'Antes', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Comprueba que se ve desde la última fila.', None)]},
        {'s': 'CardBody', 'r': [('Ten el archivo local y una alternativa.', None)]},
        {'s': 'CardBody', 'r': [('Prepara la pregunta que abre el medio.', None)]},
    ]}])
card(s, 12.1, 6.1, 9.6, 4.3, 'Durante', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Señala el punto exacto; no leas.', None)]},
        {'s': 'CardBody', 'r': [('Da quince segundos de silencio para mirar.', None)]},
        {'s': 'CardBody', 'r': [('Retira o tapa lo que ya no toca.', None)]},
    ]}], 'PillTeal')
card(s, 22.2, 6.1, 9.6, 4.3, 'Después', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Pide al grupo que resuma lo visto.', None)]},
        {'s': 'CardBody', 'r': [('Recoge la evidencia en una frase.', None)]},
        {'s': 'CardBody', 'r': [('Guarda el material con su licencia.', None)]},
    ]}], 'PillMagenta')
s.rect('CardBg', 2.0, 11.6, 29.8, 2.4, name='banda-reglas', desc='')
s.text(2.4, 11.75, 29.0, 2.1, [
    {'s': 'H2', 'r': [('Tres reglas que valen para todos los medios', None)]},
    {'s': 'Small', 'r': [('Una idea por soporte.  ·  ', None), ('Si el grupo no lo ve, no existe.', 'AccentSpan'), ('  ·  Lo que no se usa, se retira.', None)]},
    {'s': 'Small', 'r': [('Regla de los 15 minutos: si en ese tiempo el medio no muestra, ordena ni provoca nada, sobra.', None)]},
])
s.footer('MF1443_3 · UD 2 · Medios y recursos gráficos', '7')
s.notes('El antes, durante y después convierte el medio en una secuencia, no en un objeto.\n'
        'La regla de los 15 minutos es un criterio de decisión: pasado ese tiempo, o cambia lo que se muestra o se retira.\n'
        'Insiste en la alternativa sin tecnología: archivo local, versión impresa o actividad oral. Es el plan B del screencast y de la sesión en vivo.')

# ---------- 8 · ERRORES ----------
s = Slide(d, 'Errores')
head(s, '06 · ERRORES', 'Siete fallos que se ven desde la última fila',
     'Todos se detectan antes de la sesión con una prueba de tres minutos.')
s.grid(2.0, 6.0, [8.6, 11.2, 10.0], [
    [('Fallo', 'CellHeadText'), ('Qué provoca', 'CellHeadText'), ('Corrección', 'CellHeadText')],
    [('Letra pequeña', 'CellTextB'), ('Nadie lee desde el fondo', 'CellSm'), ('Regla 1 cm / 2,5–3 m', 'CellSm')],
    [('Pizarra llena', 'CellTextB'), ('Se pierde el foco', 'CellSm'), ('Borra o tapa lo anterior', 'CellSm')],
    [('Leer la diapositiva', 'CellTextB'), ('El grupo desconecta', 'CellSm'), ('Señala y calla', 'CellSm')],
    [('Medio sin función', 'CellTextB'), ('Ruido visual', 'CellSm'), ('Declara para qué entra', 'CellSm')],
    [('Proyector sobre la pizarra', 'CellTextB'), ('Reflejo y texto borroso', 'CellSm'), ('Cambia el soporte de sitio', 'CellSm')],
    [('Texto sobre imagen', 'CellTextB'), ('Ilegible', 'CellSm'), ('Banda de color o fondo limpio', 'CellSm')],
    [('No retirar lo usado', 'CellTextB'), ('Compite con lo nuevo', 'CellSm'), ('Retira al terminar', 'CellSm')],
], row_h=0.92, head_h=0.85, name='errores')
s.rect('CardBg', 2.0, 13.8, 29.8, 2.3, name='banda-prueba', desc='')
s.text(2.4, 13.95, 29.0, 2.0, [
    {'s': 'H2', 'r': [('La prueba de tres minutos', None)]},
    {'s': 'Small', 'r': [('Uno: ve a la última fila y lee el texto más pequeño. Dos: mira el soporte con la luz real de la sesión. Tres: cronometra quince segundos; si no se entiende, se cambia.', None)]},
])
s.footer('MF1443_3 · UD 2 · Medios y recursos gráficos', '8')
s.notes('Los siete fallos se detectan con la prueba de los tres minutos: ponerse en la última fila y mirar.\n'
        'El más frecuente es leer la diapositiva; el más caro, no retirar lo usado, porque el grupo sigue mirando el cartel anterior.\n'
        'Pide al grupo que añada un octavo fallo visto en alguna formación: se queda en la pizarra como compromiso de la sesión.')

# ---------- 9 · GUIÓN DE USO ----------
s = Slide(d, 'Guion')
head(s, '07 · GUIÓN DE USO', 'Cinco columnas y un ejemplo de 90 minutos',
     'El guión didáctico (UD 1) dice qué material; el guión de uso dice cuándo entra y qué se comprueba.')
s.grid(2.0, 6.0, [3.8, 8.2, 8.2, 5.8, 3.8], [
    [('Minuto', 'CellHeadText'), ('Qué se muestra', 'CellHeadText'), ('Qué haces tú', 'CellHeadText'),
     ('Qué hace el grupo', 'CellHeadText'), ('Evidencia', 'CellHeadText')],
    [('0–10', 'CellTextB'), ('Pizarra: pregunta inicial', 'CellSm'), ('Escribes las respuestas', 'CellSm'),
     ('Responde y compara', 'CellSm'), ('Lista de ideas', 'CellSm')],
    [('10–30', 'CellTextB'), ('Rotafolio: tres criterios', 'CellSm'), ('Explicas y señalas', 'CellSm'),
     ('Toma notas', 'CellSm'), ('Criterios copiados', 'CellSm')],
    [('30–55', 'CellTextB'), ('Cartel: caso real', 'CellSm'), ('Guías la observación', 'CellSm'),
     ('Analiza por parejas', 'CellSm'), ('Ficha de análisis', 'CellSm')],
    [('55–80', 'CellTextB'), ('Tarjetas: práctica', 'CellSm'), ('Repartes y corriges', 'CellSm'),
     ('Clasifica', 'CellSm'), ('Tarjetas', 'CellSm')],
    [('80–90', 'CellTextB'), ('Pizarra: cierre', 'CellSm'), ('Recoges ideas', 'CellSm'),
     ('Resume', 'CellSm'), ('Mapa final', 'CellSm')],
], row_h=1.0, head_h=0.9, name='guion')
s.rect('CardBg', 2.0, 12.6, 29.8, 2.0, name='banda-oro', desc='')
s.text(2.4, 12.75, 29.0, 1.7, [
    {'s': 'H2', 'r': [('Regla de oro', None)]},
    {'s': 'Small', 'r': [('Cada medio entra con una pregunta y sale con una evidencia. ', None),
                          ('Si no hay evidencia, el medio era decoración.', 'AccentSpan')]},
])
s.footer('MF1443_3 · UD 2 · Medios y recursos gráficos', '9')
s.notes('El guión de uso es la herramienta que convierte la lista de materiales en una sesión: cinco columnas y una fila por tramo.\n'
        'Recorre el ejemplo de 90 minutos y muestra que cada medio tiene una evidencia asociada; sin ella, no se puede evaluar.\n'
        'Este guión es la plantilla del entregable de la unidad: se entrega relleno con el certificado que cada grupo esté trabajando.')

# ---------- 10 · CIERRE ----------
s = Slide(d, 'Cierre')
head(s, '08 · CIERRE', 'Cinco ideas para llevarte',
     'Si recuerdas esto, la unidad ha servido.')
card(s, 2.0, 6.1, 17.0, 5.6, 'Ideas', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('El medio se elige por función, no por gusto.', None)]},
        {'s': 'CardBody', 'r': [('Si no se ve desde la última fila, no existe.', None)]},
        {'s': 'CardBody', 'r': [('La regla de los 15 minutos decide si sobra.', None)]},
        {'s': 'CardBody', 'r': [('El guión de uso convierte el medio en actividad.', None)]},
        {'s': 'CardBody', 'r': [('PRL y accesibilidad son parte del uso, no un extra.', None)]},
    ]}])
card(s, 19.6, 6.1, 12.2, 5.6, 'Checklist rápido', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('¿Se ve desde el fondo?', None)]},
        {'s': 'CardBody', 'r': [('¿Tiene una función declarada?', None)]},
        {'s': 'CardBody', 'r': [('¿Hay alternativa sin tecnología?', None)]},
        {'s': 'CardBody', 'r': [('¿Está registrada la licencia?', None)]},
    ]}], 'PillTeal')
s.rect('CardBg', 2.0, 12.5, 29.8, 1.3, name='banda-siguiente', desc='')
s.text(2.4, 12.65, 29.0, 1.0,
       [{'s': 'Small', 'r': [('Siguiente · UD 3: ', 'AccentSpan'),
                             ('materiales y presentaciones multimedia. La UD 2 deja el aula preparada; la UD 3 añade el medio que se reproduce solo.', None)]}])
s.footer('MF1443_3 · UD 2 · Medios y recursos gráficos', '10')
s.notes('Cierra con las cinco ideas y deja la checklist como autoevaluación antes de montar la sesión.\n'
        'Anuncia la UD 3: el multimedia añade reproducción autónoma, pero hereda todas las reglas de esta unidad.\n'
        'Recuerda dónde está la teoría publicada y el guión descargable; el alumnado debe poder consultarlos sin la presentación.')

# ---------- guardado ----------
d.save(SRC + '.fodp')
d.save_alt(SRC + '.alt.json')
print('Generado: %s.fodp (%d diapositivas)' % (SRC, len(d.alt)))
print('Alt text: %s.alt.json' % SRC)
print('Convierte a .pptx y .pdf en %s' % os.path.normpath(os.path.join(BASE, '..')))
