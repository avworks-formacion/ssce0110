#!/usr/bin/env python3
"""Genera la presentación de 13 diapositivas de la UD 3 del MF1443_3.

Sigue el índice de la unidad 3 del manual (pp. 85-102): el proyector multimedia
(3.1), la presentación multimedia (3.2) y la aplicación de medidas de prevención
de riesgos laborales y protección medioambiental (3.3). El manual se usa como
índice; el desarrollo es material de estudio propio contrastado con la normativa
que se cita al final (RD 1697/2011, RDL 1/1996, LO 1/1982, Ley 31/1995…).

Uso:
    python3 generar_presentacion_ud3.py
    soffice --headless --convert-to pptx --outdir .. presentacion_MF1443_3_UD3.fodp
    soffice --headless --convert-to pdf  --outdir .. presentacion_MF1443_3_UD3.fodp
    python3 postprocess_pptx.py ../presentacion_MF1443_3_UD3.pptx \
            --alt presentacion_MF1443_3_UD3.alt.json
    python3 check_deck.py ../presentacion_MF1443_3_UD3.pptx --strict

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
SRC = os.path.join(BASE, 'presentacion_MF1443_3_UD3')

AUTOR = 'Aj Fonts · CEFI Formación (Almonte)'
TITULO = 'Diseño y elaboración de materiales y presentaciones multimedia · MF1443_3 · UD 3'
PIE = 'MF1443_3 · UD 3 · Materiales y presentaciones multimedia'

# Normas citadas en las láminas 9 y 11: se enlaza el texto consolidado del BOE.
# Identificadores comprobados uno a uno contra boe.es (16/12/2026).
BOE = 'https://www.boe.es/buscar/act.php?id='
U_TRLPI = BOE + 'BOE-A-1996-8930'       # RDL 1/1996, de 12 de abril (propiedad intelectual)
U_LO1982 = BOE + 'BOE-A-1982-11196'     # LO 1/1982, de 5 de mayo (honor, intimidad e imagen)
U_LPRL = BOE + 'BOE-A-1995-24292'       # Ley 31/1995, de 8 de noviembre (PRL)
U_RD485 = BOE + 'BOE-A-1997-8668'       # RD 485/1997 (señalización de seguridad y salud)
U_RD487 = BOE + 'BOE-A-1997-8670'       # RD 487/1997 (manipulación manual de cargas) · solo en notas; enlazado en la teoría HTML
U_RD488 = BOE + 'BOE-A-1997-8671'       # RD 488/1997 (pantallas de visualización)
U_RD1215 = BOE + 'BOE-A-1997-17824'     # RD 1215/1997 (equipos de trabajo)
U_RD110 = BOE + 'BOE-A-2015-1762'       # RD 110/2015 (residuos de aparatos eléctricos y electrónicos)


def band(s, y, h, title, paras, x=2.0, w=29.8):
    """Banda gris con título y uno o varios párrafos de runs."""
    s.rect('CardBg', x, y, w, h, desc='')
    items = [{'s': 'H2', 'r': [(title, None)]}] + paras
    s.text(x + 0.4, y + 0.15, w - 0.8, h - 0.3, items)


def chip(s, x, y, w, h, num, text, pill='PillIndigo'):
    """Casilla con número de epígrafe y texto, para el índice."""
    s.rect('CardW', x, y, w, h, desc='')
    s.rect(pill, x, y, 0.12, h, desc='')
    s.text(x + 0.35, y + 0.08, 2.6, h - 0.16, [{'s': 'BigNumS', 'r': [(num, None)]}], anchor='frMid')
    s.text(x + 3.0, y + 0.08, w - 3.4, h - 0.16, [{'s': 'CardBody', 'r': [(text, None)]}], anchor='frMid')


d = build()
d.meta(
    title=TITULO,
    author=AUTOR,
    subject='SSCE0110 · MF1443_3 · Unidad 3',
    description=('Trece diapositivas de la UD 3: el proyector multimedia, el diseño y la '
                 'secuenciación de la presentación, la propiedad intelectual, las aplicaciones '
                 'informáticas y la prevención de riesgos y del medio ambiente.'),
    keywords='SSCE0110, MF1443_3, UD 3, presentaciones multimedia, proyector, diapositivas, propiedad intelectual, PRL',
)

# ---------- 1 · PORTADA ----------
s = Slide(d, 'Portada')
s.rect('Dark', 0, 0, 33.867, 19.05, name='fondo', desc='')
s.rect('Accent', 0, 0, 0.55, 19.05, desc='')
s.rect('Accent2', 0.55, 0, 0.18, 19.05, desc='')
s.rect('PillTeal', 24.6, 1.75, 7.1, 1.15, desc='')
s.text(24.95, 1.97, 6.4, 0.8, [{'s': 'PillText', 'r': [('UD 3 · 15 H', None)]}])
s.text(2.3, 3.2, 22.0, 0.9, [{'s': 'Kicker', 'r': [('SSCE0110 · MF1443_3 · UNIDAD 3', None)]}])
s.text(2.3, 3.85, 28.6, 6.2,
       [{'s': 'TitleBig', 'r': [('Diseño y elaboración de materiales y presentaciones multimedia', None)]}])
s.text(2.3, 10.6, 27.4, 2.2,
       [{'s': 'SubLight', 'r': [('Trece diapositivas: el proyector, la presentación multimedia y la prevención de riesgos.', None)]}])
s.text(2.3, 15.4, 27.0, 0.9,
       [{'s': 'SubLight', 'r': [('CEFI Formación (Almonte) · 09/12/2026 → 23/12/2026', None)]}])
s.text(2.3, 16.3, 28.0, 0.9,
       [{'s': 'Small', 'r': [('Material propio · índice del manual MF1443_3, UD 3 (pp. 85–102) · RD 1697/2011 (anexo IV)', None)]}])
s.notes('Portada de la unidad 3. Duración orientativa: 15 horas del módulo.\n'
        'Retoma la UD 2: allí el material se quedaba en la pared; aquí entra el medio que se reproduce solo.\n'
        'Avisa de que las trece láminas siguen el índice del manual —3.1 el proyector, 3.2 la presentación, 3.3 la prevención— '
        'y de que el desarrollo completo está en la teoría publicada (teoria_MF1443_3_UD3.html).')
# ---------- 2 · RECORRIDO ----------
s = Slide(d, 'Recorrido')
head(s, 'RECORRIDO', 'Trece láminas, tres epígrafes y un solo hilo',
     'El índice de la unidad 3 del manual: el medio (3.1), el producto (3.2) y la prevención (3.3).')
ITEMS = [
    ('3.1', 'El proyector multimedia'),
    ('3.1.1', 'Características y finalidad didáctica'),
    ('3.1.2', 'Recomendaciones de uso'),
    ('3.1.3', 'Ubicación en el espacio'),
    ('3.2', 'La presentación multimedia'),
    ('3.2.1', 'Diseño de diapositivas'),
    ('3.2.2', 'Estructura de la presentación'),
    ('3.2.3', 'Secuenciación de la presentación'),
    ('3.2.4', 'Propiedad intelectual'),
    ('3.2.5', 'Aplicaciones informáticas'),
    ('3.3', 'Riesgos laborales y medio ambiente'),
    ('≡', 'Resumen y autoevaluación'),
]
for i, (num, txt) in enumerate(ITEMS):
    chip(s, 2.0 + (i % 3) * 10.0, 6.15 + (i // 3) * 1.3, 9.7, 1.15, num, txt)
band(s, 11.45, 2.35, 'Cómo se usa este material',
     [{'s': 'Small', 'r': [('Cada epígrafe tiene su lámina y su nota del orador. La nota dice qué contar y con qué contrastarlo; '
                                  'la lámina solo lleva lo que el grupo tiene que mirar.', None)]}])
band(s, 14.05, 2.5, 'Fuente y límites',
     [{'s': 'Small', 'r': [('Sigue el índice de la UD 3 del manual (pp. 85–102) y se contrasta con el RD 1697/2011 y con la normativa '
                                  'citada en la UD 1. ', None),
                           ('Es material de estudio propio: no reproduce el texto del manual.', 'AccentSpan')]}])
s.footer(PIE, '2')
s.notes('Recorre el índice en voz alta y marca los tres bloques: el medio (3.1), el producto (3.2) y los riesgos (3.3).\n'
        'Índice del manual: UD 3, pp. 85–102 (introducción en la p. 87; resumen y autoevaluación en las pp. 101–102).\n'
        'Aclara la nota de límites: el manual vale como índice; el contenido es propio y se contrasta con la norma. '
        'Así nadie confunde una cita con una transcripción.')

# ---------- 3 · OBJETIVOS ----------
s = Slide(d, 'Objetivos')
head(s, '00 · OBJETIVOS', 'Al terminar la unidad sabrás…',
     'Seis resultados observables que responden a las capacidades C3 y C4 del módulo.')
card(s, 2.0, 6.2, 9.6, 4.2, 'Proyectar', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Elegir el equipo por brillo, resolución y conexión.', None)]},
        {'s': 'CardBody', 'r': [('Colocarlo donde todos lo vean, sin reflejos.', None)]},
    ]}])
card(s, 12.1, 6.2, 9.6, 4.2, 'Diseñar', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Componer láminas con una idea y seis elementos.', None)]},
        {'s': 'CardBody', 'r': [('Estructurar en introducción, desarrollo y cierre.', None)]},
    ]}], 'PillTeal')
card(s, 22.2, 6.2, 9.6, 4.2, 'Publicar con criterio', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Citar autoría y licencia de cada recurso.', None)]},
        {'s': 'CardBody', 'r': [('Aplicar la prevención de riesgos y del medio ambiente.', None)]},
    ]}], 'PillMagenta')
band(s, 11.2, 2.6, 'La idea que ordena la unidad',
     [{'s': 'Small', 'r': [('Una presentación multimedia no es un documento proyectado: es ', None),
                           ('lo que el grupo entiende mientras la explicas', 'AccentSpan'),
                           ('. Si la lámina lo dice todo, tu voz sobra; si no dice nada, el grupo se pierde.', None)]}])
band(s, 14.05, 2.2, 'Del programa',
     [{'s': 'Small', 'r': [('C3: identificar las posibilidades didácticas del audio, el vídeo y la presentación; seleccionar o adaptar; '
                                  'elaborar un guion con introducción, desarrollo y cierre. C4: ubicar los recursos, comprobar que se ven '
                                  'y se oyen, y prever alternativa.', None)]}])
s.footer(PIE, '3')
s.notes('Lee los seis resultados y conecta cada uno con la lámina que lo desarrolla.\n'
        'La banda inferior es el criterio de todas las decisiones: si la lámina lo dice todo, la voz sobra; si no dice nada, '
        'el grupo se pierde entre la pantalla y tú.\n'
        'Cierra con la pregunta que suele salir aquí: «¿y cuántas diapositivas son muchas?». La respuesta está en la regla 6×6 y '
        'en el reloj, no en el número.')

# ---------- 4 · EL PROYECTOR (3.1.1) ----------
s = Slide(d, 'Proyector')
head(s, '01 · 3.1.1 · EL PROYECTOR', 'Qué hace un proyector y qué se le pide hoy',
     'Amplía en pantalla la señal de un ordenador o de un vídeo: no mejora la explicación, la hace visible.')
card(s, 2.0, 6.05, 14.3, 4.3, 'Qué es y para qué sirve', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Qué es: ', 'AccentSpan'), ('equipo que amplía en pantalla la señal de un ordenador o de un vídeo.', None)]},
        {'s': 'CardBody', 'r': [('Para qué: ', 'AccentSpan'), ('que todo el grupo vea lo mismo a la vez, sin repartir copias.', None)]},
        {'s': 'CardBody', 'r': [('Cuándo: ', 'AccentSpan'), ('mostrar un procedimiento, comparar dos opciones, ver un vídeo corto.', None)]},
    ]}])
card(s, 17.5, 6.05, 14.3, 4.3, 'Parámetros que se miran', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Lúmenes: ', 'TealSpan'), ('más brillo cuanto más luz hay en el aula.', None)]},
        {'s': 'CardBody', 'r': [('Resolución: ', 'TealSpan'), ('1920×1080 mínimo; 4K si hay letra fina.', None)]},
        {'s': 'CardBody', 'r': [('Conexión: ', 'TealSpan'), ('HDMI o USB-C; la inalámbrica, solo si es estable.', None)]},
        {'s': 'CardBody', 'r': [('Lámpara o LED: ', 'TealSpan'), ('vida útil, ruido y ventilación.', None)]},
    ]}], 'PillTeal')
s.grid(2.0, 10.5, [5.4, 12.4, 12.0], [
    [('Tecnología', 'CellHeadText'), ('Cómo forma la imagen', 'CellHeadText'), ('Cuándo conviene', 'CellHeadText')],
    [('LCD', 'CellTextB'), ('Tres paneles de cristal líquido y lámpara o LED', 'CellSm'),
     ('Color fiable y precio medio: aula y sala de reuniones', 'CellSm')],
    [('DLP', 'CellTextB'), ('Microespejos y rueda de color; contraste alto', 'CellSm'),
     ('Aulas con algo de luz; vigila el efecto arcoíris', 'CellSm')],
    [('LED / láser', 'CellTextB'), ('Fuente de estado sólido, sin lámpara que cambiar', 'CellSm'),
     ('Uso intensivo: arranque rápido y más vida útil', 'CellSm')],
    [('Ultra corto tiro', 'CellTextB'), ('Pegado a la pared, proyecta hacia arriba', 'CellSm'),
     ('Aulas pequeñas: sin sombras y sin cables en el paso', 'CellSm')],
], row_h=0.86, head_h=0.78, name='tecnologias')
band(s, 14.95, 1.85, 'La finalidad manda',
     [{'s': 'Small', 'r': [('Un proyector no mejora la explicación: la hace visible. Si el grupo mira el portátil en vez de la pantalla, '
                                  'el problema es de ubicación, no del equipo.', None)]}])
s.footer(PIE, '4')
s.notes('Índice del manual: 3.1.1 Características y finalidad didáctica (p. 89).\n'
        'Empieza por la finalidad: un proyector sirve para que el grupo mire lo mismo a la vez. Después, los cuatro parámetros que '
        'de verdad se notan en el aula: lúmenes, resolución, conexión y lámpara o LED.\n'
        'La tabla de tecnologías se lee sin entrar en siglas: LCD, DLP, LED y ultra corto tiro. Pide al grupo que mire el proyector '
        'del aula y diga cuál es; casi nadie lo sabe, y saberlo evita sorpresas el día de la sesión.')

# ---------- 5 · USO Y UBICACIÓN (3.1.2–3.1.3) ----------
s = Slide(d, 'Uso')
head(s, '02 · 3.1.2–3.1.3 · USO Y UBICACIÓN', 'Recomendaciones de uso y sitio en el aula',
     'El proyector se instala una vez y se comprueba cada vez: media hora antes y sin público.')
for x, num, label in ((2.0, '1920×1080', 'resolución mínima hoy'),
                      (9.8, '3 000', 'lúmenes orientativos (más, si hay luz)'),
                      (17.6, '4,5:1', 'contraste mínimo del texto'),
                      (25.4, '30 s', 'de prueba antes de empezar')):
    kpi(s, x, 5.95, 7.3, num, label)
card(s, 2.0, 9.0, 14.3, 4.4, 'Antes de la sesión', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Archivo local y en pendrive; una copia en PDF.', None)]},
        {'s': 'CardBody', 'r': [('Cable y adaptador probados: HDMI, VGA, USB-C.', None)]},
        {'s': 'CardBody', 'r': [('Pantalla duplicada, resolución y foco correctos.', None)]},
        {'s': 'CardBody', 'r': [('Audio por HDMI o altavoz, comprobado.', None)]},
        {'s': 'CardBody', 'r': [('Persianas y luz del aula, reguladas.', None)]},
    ]}])
card(s, 17.5, 9.0, 14.3, 4.4, 'Ubicación en el espacio', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Pantalla centrada y visible desde la última fila.', None)]},
        {'s': 'CardBody', 'r': [('Borde inferior, por encima de las cabezas.', None)]},
        {'s': 'CardBody', 'r': [('Nunca sobre la pizarra: el reflejo borra el texto.', None)]},
        {'s': 'CardBody', 'r': [('Luz lateral: el haz no debe deslumbrar a nadie.', None)]},
        {'s': 'CardBody', 'r': [('Cables canalizados, fuera de la zona de paso.', None)]},
    ]}], 'PillTeal')
band(s, 13.65, 1.7, 'Si el proyector falla',
     [{'s': 'Small', 'r': [('La sesión no se cancela: PDF en el aula virtual, ficha impresa y explicación con la pizarra. '
                                  'Di en voz alta qué falta y sigue con el plan B.', None)]}])
band(s, 15.5, 1.6, 'El proyector no es una pizarra',
     [{'s': 'Small', 'r': [('No se escribe sobre él. Para anotar en directo, usa la pizarra o la pizarra digital interactiva '
                                  '(UD 5 del manual).', None)]}])
s.footer(PIE, '5')
s.notes('Índice del manual: 3.1.2 Recomendaciones de uso y 3.1.3 Ubicación en el espacio (pp. 91).\n'
        'Los cuatro números son la parte práctica: 1920×1080, unos 3 000 lúmenes en aula con luz controlada, contraste 4,5:1 del '
        'texto y treinta segundos de comprobación real antes de empezar.\n'
        'Reparte la clase en dos bloques: antes de la sesión (cables, archivo local, audio, luz) y dónde se coloca. Pide al grupo que '
        'mida en el aula la altura real del borde inferior de la pantalla y la distancia desde la última fila.')

# ---------- 6 · DISEÑO DE DIAPOSITIVAS (3.2.1) ----------
s = Slide(d, 'Diseno')
head(s, '03 · 3.2.1 · DISEÑO DE DIAPOSITIVAS', 'Seis elementos y una regla: una idea por lámina',
     'Composición, texto, color, imagen fija y en movimiento, animación y sonido.')
ELEMENTOS = [
    ('Composición', 'Retícula sencilla, jerarquía y aire: lo esencial en el tercio central, márgenes libres de adornos.', 'PillIndigo'),
    ('Texto', 'Una idea por lámina. Cuerpo de 24–28 pt, seis palabras por línea y seis líneas como techo.', 'PillIndigo'),
    ('Color', 'Tres colores: fondo, texto y acento. Contraste de 4,5:1 y nunca el color como único código.', 'PillIndigo'),
    ('Imagen fija y en movimiento', 'Resolución suficiente, sin deformar y con la fuente al lado; el vídeo, corto, con subtítulos y en local.', 'PillTeal'),
    ('Animación', 'Solo si marca un orden o un foco: entrada y énfasis. Transición discreta, sin efectos por adornar.', 'PillTeal'),
    ('Sonido', 'Si aporta: volumen comprobado en el aula, guion y subtítulos. Nada de música que tape la voz.', 'PillTeal'),
]
for i, (title, body, pill) in enumerate(ELEMENTOS):
    card(s, 2.0 + (i % 3) * 10.1, 6.05 + (i // 3) * 3.55, 9.6, 3.3, title,
         [{'s': 'CardBody', 'r': [(body, None)]}], pill)
band(s, 13.15, 1.95, 'Regla 6×6, como techo',
     [{'s': 'Small', 'r': [('Seis palabras por línea y seis líneas por lámina. Si no cabe, la idea es demasiado grande: ', None),
                           ('divídela en dos láminas', 'AccentSpan'), ('.', None)]}])
band(s, 15.3, 1.85, 'La lámina no es el guion',
     [{'s': 'Small', 'r': [('Lo que se dice en voz alta casi nunca se escribe en la pantalla. Lo que se proyecta tiene que entenderse '
                                  'en diez segundos, con tu explicación al lado.', None)]}])
s.footer(PIE, '6')
s.notes('Índice del manual: 3.2.1 Diseño de diapositivas (p. 93), con los seis elementos que nombra el título del epígrafe.\n'
        'Recorre los seis en el mismo orden del manual y pide un ejemplo de cada uno: una lámina mal compuesta, un texto que se lee '
        'entero, un color que no contrasta, una imagen pixelada, una animación que retrasa y un sonido que tapa la voz.\n'
        'La regla 6×6 es un techo, no una meta: sirve para que el grupo deje de leer y empiece a mirar. '
        'Y el cierre es el criterio de siempre: si quitas la animación y se entiende, la animación sobra.')

# ---------- 7 · ESTRUCTURA (3.2.2) ----------
s = Slide(d, 'Estructura')
head(s, '04 · 3.2.2 · ESTRUCTURA', 'Introducción, desarrollo y conclusión',
     'La estructura también es cuestión de tiempo: abre, demuestra y cierra.')
card(s, 2.0, 6.05, 9.6, 3.9, 'Introducción', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Qué se va a ver y por qué importa.', None)]},
        {'s': 'CardBody', 'r': [('Una o dos láminas: pregunta o dato.', None)]},
        {'s': 'CardBody', 'r': [('Se anuncia la estructura: «tres ideas y un ejercicio».', None)]},
    ]}])
card(s, 12.1, 6.05, 9.6, 3.9, 'Desarrollo', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('De tres a cinco ideas clave, una por lámina.', None)]},
        {'s': 'CardBody', 'r': [('Cada idea, con un ejemplo o una actividad.', None)]},
        {'s': 'CardBody', 'r': [('Se avisa del avance: «segunda de tres».', None)]},
    ]}], 'PillTeal')
card(s, 22.2, 6.05, 9.6, 3.9, 'Conclusión', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Se recapitula y se responde la pregunta inicial.', None)]},
        {'s': 'CardBody', 'r': [('Una o dos láminas y una llamada a la acción.', None)]},
        {'s': 'CardBody', 'r': [('Nada de contenido nuevo aquí.', None)]},
    ]}], 'PillMagenta')
for x, num, label in ((2.0, '10 %', 'del tiempo en abrir'),
                      (12.1, '80 %', 'en el desarrollo'),
                      (22.2, '10 %', 'en cerrar')):
    kpi(s, x, 10.25, 9.6, num, label)
band(s, 13.55, 2.5, 'Errores de estructura',
     [{'s': 'Small', 'r': [('Empezar por «hola, hoy vengo a hablar de…», encadenar definiciones sin ejemplo y terminar con '
                                  '«¿preguntas?» sin haber resumido.', None)]},
      {'s': 'Small', 'r': [('La conclusión se prepara antes que el desarrollo: ', None),
                           ('es lo que el grupo recuerda al salir', 'AccentSpan'), ('.', None)]}])
s.footer(PIE, '7')
s.notes('Índice del manual: 3.2.2 Estructuración de la presentación (introducción, desarrollo y conclusión), p. 94.\n'
        'Explica las tres partes con un mismo ejemplo y enseña el reparto de tiempo: diez, ochenta y diez. No es una norma, es un '
        'aviso de por qué las presentaciones largas se caen siempre por el medio.\n'
        'Insiste en el «se anuncia la estructura»: el grupo aprende mejor cuando sabe cuánto falta. Y en la conclusión no se estrena '
        'contenido: se responde la pregunta que abrió la sesión.')

# ---------- 8 · SECUENCIACIÓN (3.2.3) ----------
s = Slide(d, 'Secuenciacion')
head(s, '05 · 3.2.3 · SECUENCIACIÓN', 'Secuenciar es decidir orden, ritmo y pausa',
     'Un ejemplo de diez láminas en 90 minutos: cada tramo dice qué se ve, qué haces y qué hace el grupo.')
s.grid(2.0, 6.05, [4.4, 9.2, 8.6, 7.6], [
    [('Tramo', 'CellHeadText'), ('Qué se ve', 'CellHeadText'), ('Qué haces tú', 'CellHeadText'),
     ('Qué hace el grupo', 'CellHeadText')],
    [('1–2 · Abrir', 'CellTextB'), ('Pregunta y objetivo en una frase', 'CellSm'),
     ('Preguntas, escuchas y anotas', 'CellSm'), ('Responde y apunta dudas', 'CellSm')],
    [('3–5 · Idea 1', 'CellTextB'), ('Qué es, ejemplo y límite', 'CellSm'),
     ('Explicas señalando, no leyendo', 'CellSm'), ('Toma notas y pregunta', 'CellSm')],
    [('6–7 · Idea 2', 'CellTextB'), ('Caso real que contradice', 'CellSm'),
     ('Guías la comparación', 'CellSm'), ('Compara y toma postura', 'CellSm')],
    [('8 · Idea 3', 'CellTextB'), ('Esquema de síntesis', 'CellSm'),
     ('Lo construyes con el grupo', 'CellSm'), ('Completa el esquema', 'CellSm')],
    [('9 · Práctica', 'CellTextB'), ('Tarea y criterios', 'CellSm'),
     ('Repartes, cronometras y corriges', 'CellSm'), ('Trabaja en parejas', 'CellSm')],
    [('10 · Cierre', 'CellTextB'), ('Tres ideas y el puente a la UD 4', 'CellSm'),
     ('Recoges y devuelves la pregunta', 'CellSm'), ('Resume en una frase', 'CellSm')],
], row_h=0.9, head_h=0.85, name='secuencia')
band(s, 12.55, 1.8, 'El ritmo',
     [{'s': 'Small', 'r': [('Una idea cada minuto y medio y una pausa o una pregunta cada tres o cuatro láminas. '
                                  'La pausa no es tiempo perdido: es donde se aprende.', None)]}])
band(s, 14.55, 2.2, 'Dos reglas de secuencia',
     [{'s': 'Small', 'r': [('Primero el problema, después el método, luego la práctica y al final la síntesis. ', None),
                           ('Si una lámina no ocupa un tramo del guion, sobra.', 'AccentSpan')]},
      {'s': 'Small', 'r': [('Las transiciones se dicen en voz alta («vamos con la parte difícil»), '
                                  'no se confían a un efecto de animación.', None)]}])
s.footer(PIE, '8')
s.notes('Índice del manual: 3.2.3 Secuenciación de la presentación (p. 95).\n'
        'Este es el guion que la UD 1 llamaba guion didáctico, pasado a láminas: cada tramo tiene lo que se ve, lo que haces y lo que '
        'hace el grupo. La cuarta columna es la que se olvida y la que convierte la presentación en sesión.\n'
        'Reparte el ejemplo entre el grupo: que sustituyan las ideas 1, 2 y 3 por las de su propio módulo. Si no cabe en seis tramos, '
        'hay dos temas escondidos en uno.')

# ---------- 9 · PROPIEDAD INTELECTUAL (3.2.4) ----------
s = Slide(d, 'Licencias')
head(s, '06 · 3.2.4 · PROPIEDAD INTELECTUAL', 'Montar la presentación sin saltarse la ley',
     'Todo lo que se pega en una lámina tiene autor; la ley no distingue si es para clase.')
card(s, 2.0, 6.05, 14.3, 4.6, 'Qué puedes y qué no', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Sí: ', 'AccentSpan'), ('citar un fragmento divulgado, con autoría y fuente.', None)]},
        {'s': 'CardBody', 'r': [('Sí: ', 'AccentSpan'), ('dominio público y licencias CC, en sus condiciones.', None)]},
        {'s': 'CardBody', 'r': [('No: ', 'AccentSpan'), ('copiar un capítulo, un vídeo o un tema sin permiso.', None)]},
        {'s': 'CardBody', 'r': [('No: ', 'AccentSpan'), ('la primera imagen que sale en el buscador.', None)]},
        {'s': 'CardBody', 'r': [('Personas: ', 'AccentSpan'), ('su imagen exige consentimiento (', None),
                                ('LO 1/1982', 'LinkCard', U_LO1982), (').', None)]},
    ]}])
card(s, 17.5, 6.05, 14.3, 4.6, 'Licencias que te vas a encontrar', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('CC0 y dominio público: uso libre, incluso comercial.', None)]},
        {'s': 'CardBody', 'r': [('CC BY y BY-SA: atribución (y compartir igual).', None)]},
        {'s': 'CardBody', 'r': [('CC BY-NC y BY-ND: sin uso comercial o sin derivadas.', None)]},
        {'s': 'CardBody', 'r': [('Todos los derechos reservados: solo con permiso.', None)]},
        {'s': 'CardBody', 'r': [('Plantillas y bancos de imágenes: lee la letra pequeña.', None)]},
    ]}], 'PillTeal')
band(s, 10.85, 1.95, 'Fórmula TASL: cómo se acredita bien',
     [{'s': 'Small', 'r': [('Título · Autoría · Fuente con enlace · Licencia y versión, más si se ha modificado. Ejemplo: '
                                  '«Esquema propio a partir de Estructuras didácticas (2024), CC BY-SA 4.0; adaptado al módulo».', None)]}])
band(s, 12.95, 2.45, 'La excepción docente no es barra libre',
     [{'s': 'Small', 'r': [('El artículo 32 del ', None), ('TRLPI', 'LinkSm', U_TRLPI),
                            (' permite citar fragmentos de obras divulgadas para ilustrar la enseñanza, '
                                  'con autor y fuente; no ampara copiar el manual entero ni publicar en abierto lo ajeno.', None)]},
      {'s': 'Small', 'r': [('Si usas IA para texto o imágenes, declara la herramienta y comprueba que no reproduce material '
                                  'protegido.', None)]}])
band(s, 15.6, 1.55, 'Ficha de licencias',
     [{'s': 'Small', 'r': [('Un registro por presentación: recurso, autor, fuente, licencia y fecha. Si no puedes acreditarlo, '
                                  'no lo publicas.', None)]}])
s.footer(PIE, '9')
s.notes('Índice del manual: 3.2.4 Elaboración de presentaciones multimedia, respetando la normativa sobre propiedad intelectual '
        '(p. 95).\n'
        'Aquí se enlaza con la UD 1: la ley es la misma (RDL 1/1996) y el filtro de licencias también. Lo que cambia es que en '
        'multimedia el material ajeno entra con más facilidad: una imagen, un vídeo incrustado, un fragmento de música.\n'
        'Trabaja con la fórmula TASL y con la ficha de licencias: si el grupo no puede acreditar un recurso, no lo publica. '
        'Y recuerda que el consentimiento por la imagen de una persona también es una licencia que falta.\n'
        'Los dos nombres de norma de la lámina son enlaces al texto consolidado del BOE: si el aula no tiene internet, '
        'dicta la norma en voz alta para que la busquen después.')

# ---------- 10 · APLICACIONES INFORMÁTICAS (3.2.5) ----------
s = Slide(d, 'Aplicaciones')
head(s, '07 · 3.2.5 · APLICACIONES', 'Con qué se hace y cómo se elige la herramienta',
     'Todas proyectan lo mismo; cambian la licencia, la conexión que exigen y lo que dejan exportar.')
s.grid(2.0, 6.05, [5.0, 10.6, 14.2], [
    [('Familia', 'CellHeadText'), ('Ejemplos', 'CellHeadText'), ('Cuándo conviene', 'CellHeadText')],
    [('Escritorio', 'CellTextB'), ('PowerPoint, Impress, Keynote', 'CellSm'),
     ('Sin internet, control fino y exportación a .pptx y .pdf', 'CellSm')],
    [('En la nube', 'CellTextB'), ('Google Slides, Canva, Genially', 'CellSm'),
     ('Colaborar y partir de plantillas; revisa su licencia y la conexión', 'CellSm')],
    [('Interactiva', 'CellTextB'), ('H5P, Genially, PowerPoint con hipervínculos', 'CellSm'),
     ('Ramas, preguntas y autoavance; pruébala también sin conexión', 'CellSm')],
    [('Vídeo y demo', 'CellTextB'), ('OBS Studio y la captura de pantalla del sistema', 'CellSm'),
     ('Screencast para lo que exige ver el movimiento', 'CellSm')],
], row_h=0.9, head_h=0.85, name='familias')
card(s, 2.0, 10.8, 14.3, 3.95, 'Criterios para elegir', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('¿Funciona sin internet el día de la sesión?', None)]},
        {'s': 'CardBody', 'r': [('¿Exporta a .pptx y a .pdf sin romper el formato?', None)]},
        {'s': 'CardBody', 'r': [('¿Tiene notas, modo presentador y texto alternativo?', None)]},
        {'s': 'CardBody', 'r': [('¿Las plantillas y las fuentes permiten tu uso?', None)]},
    ]}])
card(s, 17.5, 10.8, 14.3, 3.95, 'La IA como apoyo: Gemini Notebook', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('Sube tus fuentes (manual, RD, apuntes) y pide resumen o guion.', None)]},
        {'s': 'CardBody', 'r': [('Pide de qué página sale cada idea y compruébalo: puede inventar.', None)]},
        {'s': 'CardBody', 'r': [('Si genera texto o imágenes, declara la herramienta y revisa la licencia.', None)]},
    ]}], 'PillTeal')
band(s, 14.95, 1.85, 'Exporta siempre a PDF',
     [{'s': 'Small', 'r': [('El .pptx es el editable; el .pdf es la copia que no se mueve de sitio. Proyecta desde el disco, '
                                  'no desde la nube, y lleva los dos en el pendrive.', None)]}])
s.footer(PIE, '10')
s.notes('Índice del manual: 3.2.5 Utilizaciones de aplicaciones informáticas para diseño de presentaciones multimedia (p. 96).\n'
        'No se enseña una herramienta: se enseña a elegir. Pasa por las cuatro familias y pregunta cuál usan ellos y por qué. '
        'Las dos preguntas que deciden son «¿funciona sin internet?» y «¿qué me deja exportar?».\n'
        'La tarjeta de IA es la novedad del módulo: Gemini Notebook se usa como apoyo para resumir y ordenar las fuentes propias, '
        'siempre pidiendo la cita y comprobándola. La IA propone; la lámina la firma quien la lleva al aula.\n'
        'Aviso de nombre: el manual impreso puede llamarlo NotebookLM; desde julio de 2026 la herramienta se llama Gemini Notebook '
        'y los cuadernos y enlaces antiguos siguen funcionando.')

# ---------- 11 · PRL Y MEDIO AMBIENTE (3.3) ----------
s = Slide(d, 'PRL')
head(s, '08 · 3.3 · PRL Y MEDIO AMBIENTE', 'Preparar y proyectar también es trabajar',
     'Pantalla, cable, maletín y residuo: riesgos del diseño y la proyección de una presentación multimedia.')
s.grid(2.0, 6.05, [4.6, 10.4, 14.8], [
    [('Riesgo', 'CellHeadText'), ('Dónde aparece', 'CellHeadText'), ('Medida preventiva', 'CellHeadText')],
    [('Fatiga visual', 'CellTextB'), ('Horas editando y proyectando con luz alta', 'CellSm'),
     ('500 lux sin reflejos, pausas y regla 20-20-20', 'CellSm')],
    [('Musculoesquelético', 'CellTextB'), ('Portátil, ratón y postura mantenida', 'CellSm'),
     ('Silla regulable, pantalla a la altura de los ojos, cambios de postura', 'CellSm')],
    [('Riesgo eléctrico', 'CellTextB'), ('Regletas encadenadas, alargador por el paso', 'CellSm'),
     ('Cables canalizados, no encadenar regletas, revisar enchufes', 'CellSm')],
    [('Caídas y golpes', 'CellTextB'), ('Cable que cruza el aula, trípode, proyector en mesa', 'CellSm'),
     ('Cinta de cables, soporte estable, nada en la zona de paso', 'CellSm')],
    [('Sobreesfuerzo', 'CellTextB'), ('Maletín, proyector y altavoz de un lado a otro', 'CellSm'),
     ('Carro, reducir la carga y pedir ayuda; levantar con las piernas', 'CellSm')],
    [('Calor y ventilación', 'CellTextB'), ('Proyector y portátil en un rincón cerrado', 'CellSm'),
     ('Dejar respirar el equipo, no tapar rejillas, apagar al terminar', 'CellSm')],
], row_h=0.88, head_h=0.8, name='riesgos')
band(s, 12.4, 1.7, 'Marco normativo',
     [{'s': 'Small', 'r': [('Ley 31/1995', 'LinkSm', U_LPRL), (' (PRL) · ', None),
                           ('RD 488/1997', 'LinkSm', U_RD488), (' (pantallas de visualización) · ', None),
                           ('RD 1215/1997', 'LinkSm', U_RD1215), (' (equipos de trabajo) · ', None),
                           ('RD 485/1997', 'LinkSm', U_RD485), (' (señalización).', None)]}])
band(s, 14.35, 2.5, 'Protección medioambiental: cuatro gestos',
     [{'s': 'Small', 'r': [('Apaga proyector y portátil al terminar · proyecta sin color si no aporta · comparte el PDF en el aula '
                                  'virtual en vez de imprimir una copia por persona.', None)]},
      {'s': 'Small', 'r': [('Reutiliza plantillas y borra las versiones que no usas · lleva lámparas, pilas y equipos al punto '
                                  'limpio (RAEE, ', None), ('RD 110/2015', 'LinkSm', U_RD110), (').', None)]}])
s.footer(PIE, '11')
s.notes('Índice del manual: 3.3 Aplicación de medidas de prevención de riesgos laborales y protección medioambiental en el diseño '
        'y elaboración de una presentación multimedia (p. 97).\n'
        'La tabla es la misma lógica de la UD 1 aplicada al puesto multimedia: pantalla, cable, peso y calor. Lo nuevo son los cables '
        'que cruzan el aula y el proyector en una mesa inestable.\n'
        'Cierra con los cuatro gestos ambientales y con una cuenta: cuántas copias impresas se evitan si el PDF va al aula virtual. '
        'El criterio de evaluación pide prevención y protección medioambiental, no solo nombrarlas.\n'
        'El marco normativo y el RD 110/2015 son enlaces al texto consolidado del BOE en la propia lámina: ábrelos solo si '
        'alguien pide la referencia exacta; si no hay internet, la norma dictada en voz alta basta.')

# ---------- 12 · ERRORES ----------
s = Slide(d, 'Errores')
head(s, '09 · ERRORES', 'Siete fallos que se detectan antes de proyectar',
     'Todos se cazan con una prueba de tres minutos y una pasada por la última fila.')
s.grid(2.0, 6.05, [6.6, 11.4, 11.8], [
    [('Fallo', 'CellHeadText'), ('Qué provoca', 'CellHeadText'), ('Corrección', 'CellHeadText')],
    [('Leer la diapositiva', 'CellTextB'), ('La voz se apaga: el grupo desconecta', 'CellSm'),
     ('Señala lo que no se ve y explica', 'CellSm')],
    [('Lámina documento', 'CellTextB'), ('Nadie lee sesenta palabras', 'CellSm'),
     ('Regla 6×6 y a otra lámina', 'CellSm')],
    [('Texto sobre imagen', 'CellTextB'), ('Sin contraste, ilegible', 'CellSm'),
     ('Banda opaca o fondo limpio', 'CellSm')],
    [('Animación por adornar', 'CellTextB'), ('Retrasa la idea que importa', 'CellSm'),
     ('Solo si marca un orden o un foco', 'CellSm')],
    [('Vídeo sin subtítulos', 'CellTextB'), ('Deja fuera a parte del grupo', 'CellSm'),
     ('Subtítulos y duración avisada', 'CellSm')],
    [('Imágenes sin licencia', 'CellTextB'), ('Riesgo legal y pérdida de autoridad', 'CellSm'),
     ('Ficha de licencias y créditos', 'CellSm')],
    [('Proyector sin probar', 'CellTextB'), ('Veinte minutos perdidos', 'CellSm'),
     ('Cables, foco y archivo local, comprobados', 'CellSm')],
], row_h=0.88, head_h=0.85, name='errores')
band(s, 13.3, 1.9, 'La prueba de tres minutos',
     [{'s': 'Small', 'r': [('Vete a la última fila y lee la letra más pequeña · mira la pantalla con la luz real de la sesión · '
                                  'cuenta hasta treinta: si en ese tiempo no se entiende la idea, se cambia.', None)]}])
band(s, 15.3, 2.0, 'Antes de publicar',
     [{'s': 'Small', 'r': [('Repasa ortografía, enlaces y notas · comprueba que los vídeos están en el disco o en el aula virtual · '
                                  'revisa que fuentes y licencias están citadas · exporta el PDF y guárdalo junto al .pptx.', None)]}])
s.footer(PIE, '12')
s.notes('Esta lámina resume los siete fallos más frecuentes y se puede usar como lista de comprobación antes de entregar.\n'
        'El más habitual es leer la diapositiva; el más caro, no probar el proyector: veinte minutos perdidos delante del grupo '
        'no se recuperan.\n'
        'Pide al grupo que añada un octavo fallo que haya visto en una formación real. Se anota en la pizarra y queda como '
        'compromiso para sus propias presentaciones.')

# ---------- 13 · CIERRE ----------
s = Slide(d, 'Cierre')
head(s, '10 · CIERRE', 'Cinco ideas para llevarte',
     'Si recuerdas esto, la unidad ha servido.')
card(s, 2.0, 6.1, 17.0, 5.0, 'Ideas', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('El proyector no mejora la explicación: la hace visible.', None)]},
        {'s': 'CardBody', 'r': [('Una idea por lámina; el resto, en la voz y en las notas.', None)]},
        {'s': 'CardBody', 'r': [('La estructura se nota: abre, demuestra y cierra.', None)]},
        {'s': 'CardBody', 'r': [('Secuenciar es decidir orden, ritmo y pausa.', None)]},
        {'s': 'CardBody', 'r': [('Cada recurso tiene autor, licencia y residuo.', None)]},
    ]}])
card(s, 19.6, 6.1, 12.2, 5.0, 'Checklist rápido', [
    {'t': 'ul', 'items': [
        {'s': 'CardBody', 'r': [('¿Se lee desde la última fila?', None)]},
        {'s': 'CardBody', 'r': [('¿Tiene una idea y no un documento?', None)]},
        {'s': 'CardBody', 'r': [('¿Funciona sin internet y sin proyector?', None)]},
        {'s': 'CardBody', 'r': [('¿Están citadas fuentes y licencias?', None)]},
        {'s': 'CardBody', 'r': [('¿Cabe en el tiempo que tengo?', None)]},
    ]}], 'PillTeal')
s.rect('CardBg', 2.0, 11.4, 29.8, 1.45, desc='')
s.text(2.4, 11.55, 29.0, 1.25,
       [{'s': 'Small', 'r': [('Siguiente · UD 4: ', 'AccentSpan'),
                             ('utilización de la web como recurso didáctico (manual, p. 107). La red aporta recursos; '
                              'la UD 3 deja el criterio para elegirlos, citarlos y proyectarlos.', None)]}])
band(s, 13.05, 2.2, 'Fuentes de contraste',
     [{'s': 'Small', 'r': [('Manual MF1443_3, UD 3 (pp. 85–102) · RD 1697/2011, anexo IV, modificado por RD 625/2013 · '
                                  'RDL 1/1996, art. 32 (propiedad intelectual) · LO 1/1982 · Ley 31/1995 y RD 485/1997, 487/1997, '
                                  '488/1997 y 1215/1997 · RD 110/2015 (RAEE) · WCAG 2.2.', None)]}])
s.footer(PIE, '13')
s.notes('Cierra con las cinco ideas y deja la checklist como autoevaluación antes de montar la presentación.\n'
        'Anuncia la UD 4: la web como recurso didáctico. Todo lo que se aprendió aquí —una idea por lámina, citar la fuente, '
        'pensar en el que mira— se aplica igual a un recurso descargado de internet.\n'
        'Recuerda que la teoría publicada es teoria_MF1443_3_UD3.html (mismos epígrafes que estas láminas) y que todas llevan '
        'notas del orador; el alumnado debe poder estudiar la unidad sin la presentación delante.')

# ---------- guardado ----------
d.save(SRC + '.fodp')
d.save_alt(SRC + '.alt.json')
print('Generado: %s.fodp (%d diapositivas)' % (SRC, len(d.alt)))
print('Alt text: %s.alt.json' % SRC)
print('Convierte a .pptx y .pdf en %s' % os.path.normpath(os.path.join(BASE, '..')))

