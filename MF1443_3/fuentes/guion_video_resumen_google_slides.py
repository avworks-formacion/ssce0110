#!/usr/bin/env python3
"""Guion del vídeo-resumen de Google Slides (≈10 minutos, voz sintética).

Fuente única de verdad del vídeo. De aquí salen:

  · la locución que se pide a Google TTS (una petición por frase, troceada
    para no pasar de ``LIMITE_TTS`` caracteres),
  · los rótulos de los insertos (``INSERTOS``),
  · los subtítulos ``.srt`` y el orden de los visuales,
  · el presupuesto de tiempo, que ``check()`` valida antes de generar nada.

Lo consume ``generar_video_resumen_google_slides.py``. El texto es una versión
hablada del guion de la sesión (``guion_sesion_google_slides.py``): mismas
ideas, mismas cifras, sin las llamadas al aula («levantad la mano», «en
parejas»…) que un vídeo no puede hacer.

Cada tramo (capítulo) lleva:

  n       folio del capítulo
  clave   nombre corto, único
  titulo  rótulo del capítulo (informativo; no se quema en pantalla)
  visual  qué se ve mientras se habla:
            ('lamina', n)    → la lámina n del deck de la sesión, a 1080p
            ('inserto', id)  → una captura real compuesta con título y pie
            ('clip',)        → el clip real de práctica (34 s, sin voz propia)
  voz     frases que se dicen, en orden; una frase = una petición TTS

Reglas de tiempo: cada frase dura su audio más ``PAUSA_S``; al cerrar el tramo
se suma ``PAUSA_TRAMO_S``; el tramo del clip dura al menos ``CLIP_S``. Como la
duración real del audio solo se conoce al pedirlo, ``check()`` valida con la
estimación ``PPM`` palabras/min y el generador reajusta después con el audio
real: los subtítulos y el montaje salen de ahí.
"""
import os

PPM = 125                    # palabras/min de la voz sintética (español)
PAUSA_S = 0.45               # silencio entre frases
PAUSA_TRAMO_S = 0.7          # silencio extra al cerrar un capítulo
CLIP_S = 34                  # el clip real de práctica, sin voz propia
LIMITE_TTS = 200             # caracteres máximos por petición a Google TTS
VENTANA_S = (560, 640)       # 9:20–10:40: lo que se admite como «unos 10 min»

AQUI = os.path.dirname(os.path.abspath(__file__))       # .../MF1443_3/fuentes
RAIZ = os.path.dirname(AQUI)                            # .../MF1443_3
CAPTURAS = os.path.join(RAIZ, 'practica_google_slides_presentacion')
DECK_PDF = os.path.join(RAIZ, 'presentacion_MF1443_3_sesion_google_slides.pdf')
CLIP = os.path.join(CAPTURAS,
                    'Grabación de pantalla desde 2026-12-16 14-01-26.webm')
TITULO = 'Google Slides en diez minutos · resumen práctico'

# Capturas reales que se usan en los insertos. El recorte y la marca van en
# píxeles de la captura original; el generador los reescala al 1080p.
INSERTOS = {
    'apps': {
        'etiqueta': 'EJEMPLO · ENTRAR',
        'titulo': 'Drive, Nuevo, Google Slides',
        'archivo': 'Captura desde 2026-12-16 13-50-22.png',
        'recorte': None,
        'marca': None,
        'pie': 'En el menú de aplicaciones de Google, Presentaciones está '
               'entre Documentos y Hojas de cálculo.',
    },
    'plantillas': {
        'etiqueta': 'EJEMPLO · CREAR',
        'titulo': 'En blanco o con plantilla',
        'archivo': 'Captura desde 2026-12-16 13-50-04.png',
        'recorte': None,
        'marca': None,
        'pie': 'Página de inicio de Presentaciones: galería de plantillas, '
               'presentación en blanco y presentaciones recientes.',
    },
    'boton': {
        'etiqueta': 'EJEMPLO · COMPARTIR',
        'titulo': 'El botón azul, arriba a la derecha',
        'archivo': 'Captura desde 2026-12-16 13-50-45.png',
        'recorte': (1250, 0, 1721, 120),
        'marca': (1310, 4, 1508, 58),
        'pie': 'El candado indica que el enlace solo funciona para quien ya '
               'tiene acceso.',
    },
}


TRAMOS = [
    {
        'n': 1,
        'clave': 'portada',
        'titulo': 'Diez minutos para tu primera presentación',
        'visual': ('lamina', 1),
        'voz': [
            'En diez minutos vas a aprender lo justo para crear tu primera '
            'presentación con Google Slides: qué es, cómo se crea, cómo se '
            'inserta una imagen y cómo se comparte.',
            'Sin instalar nada: solo una cuenta de Google y un navegador. Y al '
            'final, un ejemplo real y cinco pasos para practicar.',
        ],
    },
    {
        'n': 2,
        'clave': 'que_es',
        'titulo': 'Qué es Google Slides: tres ideas',
        'visual': ('lamina', 2),
        'voz': [
            'Google Slides es el editor de presentaciones de Google, y se '
            'resume en tres ideas. Primera: es gratis y vive en el navegador; '
            'no hay programa que instalar ni una licencia que pagar.',
            'Segunda: lo que escribes se guarda solo en Google Drive. Aquí no '
            'hay botón de Guardar: cada cambio queda guardado.',
            'Tercera: para entrar, abre drive.google.com con tu cuenta y pulsa '
            'Nuevo, Google Slides. Drive es la carpeta y Slides es el editor: '
            'la presentación se abre desde Drive y se edita ahí mismo.',
        ],
    },
    {
        'n': 3,
        'clave': 'entrada',
        'titulo': 'Dónde está Presentaciones',
        'visual': ('inserto', 'apps'),
        'voz': [
            'Mira la captura: en el menú de aplicaciones de Google, '
            'Presentaciones está entre Documentos y Hojas de cálculo.',
            'Y en Drive, el botón Nuevo, arriba a la izquierda, es la puerta '
            'de entrada: Nuevo, Google Slides. Son tres clics y ya tienes una '
            'diapositiva en blanco.',
        ],
    },
    {
        'n': 4,
        'clave': 'crear',
        'titulo': 'En blanco o con plantilla',
        'visual': ('lamina', 3),
        'voz': [
            'Al crear, Google da a elegir dos caminos, y aquí están los dos.',
            'A la izquierda, la presentación en blanco: una hoja vacía con un '
            'título y un cuadro de texto; es la opción cuando ya sabes qué '
            'quieres contar.',
            'A la derecha, la galería de plantillas: diseños ya hechos con '
            'fondos, títulos y cajas colocadas; solo hay que sustituir el '
            'texto.',
            'La regla es sencilla: si vas justo de tiempo, plantilla; si '
            'tienes claro el contenido, empieza en blanco.',
            'La plantilla no es hacer trampa: lo que tiene que ser tuyo es el '
            'contenido, el título y la idea.',
        ],
    },
    {
        'n': 5,
        'clave': 'galeria',
        'titulo': 'La galería de plantillas y lo reciente',
        'visual': ('inserto', 'plantillas'),
        'voz': [
            'Esto es la página de inicio de Presentaciones: arriba, la galería '
            'de plantillas, con ejemplos como Muestras de proyectos, Propuesta '
            'de una idea o Álbum de fotos.',
            'A la izquierda está la Presentación en blanco y debajo, las '
            'presentaciones recientes: si ya habías creado una, continúa desde '
            'ahí en vez de empezar otra.',
            'Y si te bloqueas: elige una plantilla y cambia solo el título; en '
            'dos minutos tienes una diapositiva presentable.',
        ],
    },
    {
        'n': 6,
        'clave': 'imagen_texto',
        'titulo': 'Imagen y texto: los tres clics',
        'visual': ('lamina', 4),
        'voz': [
            'Para dar contenido hay tres sitios que se tocan, y están marcados '
            'con números en la captura.',
            'Uno: el menú Insertar, donde están Imagen, cuadro de texto, forma '
            'y vídeo.',
            'Dos: la herramienta de texto, el icono de la T dentro de un '
            'cuadrado, que crea un cuadro de texto nuevo.',
            'Tres: el lienzo, la diapositiva en sí: se arrastra, se mueve y se '
            'cambia de tamaño. Y con un doble clic dentro del recuadro que ya '
            'existe también se escribe.',
            'Si la imagen sale enorme, arrastra una esquina con la tecla Mayús '
            'para no deformarla; y Control Z deshace.',
            'La regla de oro: una imagen grande que ayude a entender y poco '
            'texto alrededor.',
            'Si tienes que leer la diapositiva en voz alta, hay demasiado '
            'texto.',
        ],
    },
    {
        'n': 7,
        'clave': 'menus',
        'titulo': 'Los cuatro menús que se usan',
        'visual': ('lamina', 5),
        'voz': [
            'No hace falta memorizar todos los menús: con cuatro se hace una '
            'presentación completa.',
            'Archivo: renombrar, descargar en PDF y recuperar versiones '
            'anteriores; ahí está también Compartir. Editar: deshacer, cortar '
            'y pegar; Control Z deshace en cualquier ordenador.',
            'Ver: el zoom, la pantalla completa y las notas del orador. '
            'Insertar: imagen, cuadro de texto, forma y vídeo, el menú de lo '
            'multimedia.',
            'Y el truco: si no recuerdas dónde está algo, búscalo en Insertar '
            'o en Formato. Son menús cortos y en español: lo que no está en '
            'uno suele estar en el de al lado.',
        ],
    },
    {
        'n': 8,
        'clave': 'guardar',
        'titulo': 'Se guarda solo y se comparte con un clic',
        'visual': ('lamina', 6),
        'voz': [
            'La pregunta más repetida: ¿dónde se guarda? En Google Slides se '
            'guarda solo, en Google Drive; no hay botón de Guardar.',
            'El nombre está arriba a la izquierda: se hace clic y se cambia por '
            'uno reconocible, porque es lo primero que se ve cuando alguien '
            'abre la carpeta.',
            'Para compartir está el botón azul: se elige el permiso y se copia '
            'el enlace. Hay tres permisos: Lector, solo mira; Comentador, mira '
            'y deja comentarios; Editor, escribe y cambia el diseño.',
            'Ejemplos: Lector para quien quiere repasar; Comentador para quien '
            'aporta ideas; Editor para quien monta la presentación contigo.',
            'Ojo: como Lector el enlace no deja cambiar nada; como Editor, '
            'cualquiera que lo tenga puede editar.',
            'Y para guardar una copia que no se toque: Archivo, Descargar, PDF. '
            'El historial de versiones está en Archivo: si alguien estropea '
            'algo, se recupera la versión anterior.',
            'Regla: el nombre y el permiso se ponen antes de compartir, no '
            'después.',
        ],
    },
    {
        'n': 9,
        'clave': 'compartir',
        'titulo': 'El botón Compartir en detalle',
        'visual': ('inserto', 'boton'),
        'voz': [
            'Aquí tienes el botón en grande. Fíjate en el candado: si aparece '
            'cerrado, el enlace solo funciona para quien ya tiene acceso.',
            'Al pulsarlo se abre la ventana de compartir: se escribe el correo '
            'de la persona, se elige Lector, Comentador o Editor, y se pulsa '
            'Enviar.',
            'Y si lo que quieres es un enlace, se copia y se pega donde haga '
            'falta.',
            'Un ejemplo: para que tu familia vea la presentación, comparte como '
            'Lector; para que un compañero te ayude, como Comentador.',
            'Y solo como Editor si va a escribir, porque con Editor cualquiera '
            'que tenga el enlace puede cambiarlo todo.',
        ],
    },
    {
        'n': 10,
        'clave': 'ventajas',
        'titulo': 'Lo bueno y lo que conviene saber',
        'visual': ('lamina', 7),
        'voz': [
            'Ventajas: gratis y en el navegador, sin instalar nada; se guarda '
            'solo y se puede recuperar una versión anterior; se comparte con un '
            'enlace y cada persona elige su permiso.',
            'Inconvenientes, con su arreglo al lado: sin internet no se edita, '
            'así que descarga una copia o usa el modo sin conexión; y hace '
            'falta una cuenta de Google.',
            'Y las plantillas se repiten, así que cambia el título y añade una '
            'imagen propia.',
            'Conclusión: para clase y trabajo en grupo, Google Slides funciona; '
            'y para presentar sin conexión, lleva el PDF como copia de '
            'seguridad.',
        ],
    },
    {
        'n': 11,
        'clave': 'demo',
        'titulo': 'Ejemplo real: abrir Drive y crear (34 s)',
        'visual': ('clip',),
        'voz': [
            'Mira ahora un ejemplo real, en treinta y cuatro segundos: abrir '
            'Drive, pulsar Nuevo, elegir Google Slides y poner el nombre arriba '
            'a la izquierda.',
            'Fíjate en dos cosas: cómo se entra desde la página de inicio y '
            'cómo se pone nombre a la presentación. Son tres o cuatro clics.',
        ],
    },
    {
        'n': 12,
        'clave': 'practica',
        'titulo': 'Práctica en cinco pasos',
        'visual': ('lamina', 8),
        'voz': [
            'Ahora te toca a ti. Pausa el vídeo y hazlo en cinco pasos.',
            'Paso uno: abre Drive con tu cuenta. Paso dos: Nuevo, Google Slides; '
            'si te lías, elige una plantilla y cámbiale el título.',
            'Paso tres: escribe un título y una sola idea, la que quieras '
            'contar.',
            'Paso cuatro: Insertar, Imagen, Subir, y coloca la foto donde ayude '
            'a entender.',
            'Paso cinco: ponle nombre, pulsa Presentar y comprueba que se lee '
            'desde el fondo del aula.',
            'Con eso ya tienes tu primera diapositiva; lo que importa es que se '
            'entienda la idea, no el diseño.',
        ],
    },
    {
        'n': 13,
        'clave': 'cierre',
        'titulo': 'Tres ideas para llevarte',
        'visual': ('lamina', 9),
        'voz': [
            'Resumiendo, tres ideas: una idea por diapositiva, una imagen que '
            'ayude y probar siempre el modo presentación antes de dar la clase '
            'por preparada.',
            'Lo que más se pregunta es cómo se comparte: lo tienes en el '
            'capítulo del botón azul. Vuelve a ese punto si lo necesitas.',
            'Puedes ver el vídeo otra vez, o pararlo y repetir la práctica con '
            'el ejemplo en pantalla. Nos vemos en la próxima.',
        ],
    },
]


def tramo(clave):
    """Devuelve el tramo (capítulo) por su clave."""
    for t in TRAMOS:
        if t['clave'] == clave:
            return t
    raise KeyError('tramo desconocido: %r' % clave)


def inserto(clave):
    """Ficha del inserto con la ruta de su captura ya resuelta."""
    i = dict(INSERTOS[clave])
    i['ruta'] = os.path.join(CAPTURAS, i['archivo'])
    return i


def mmss(seg):
    seg = int(round(seg))
    return '%d:%02d' % (seg // 60, seg % 60)


def palabras(t):
    """Palabras de la voz de un tramo."""
    return sum(len(f.split()) for f in t['voz'])


def habla_s(t):
    """Segundos estimados de voz del tramo a ``PPM`` palabras/min."""
    return palabras(t) * 60.0 / PPM


def pausas_s(t):
    """Silencios previstos del tramo: entre frases y al cerrarlo."""
    return len(t['voz']) * PAUSA_S + PAUSA_TRAMO_S


def estimado_s(t):
    """Duración estimada del tramo; el del clip nunca baja de ``CLIP_S``."""
    d = habla_s(t) + pausas_s(t)
    return max(d, CLIP_S) if t['visual'][0] == 'clip' else d


def cronologia():
    """Tramos acumulados (estimación), empezando en 0."""
    t, filas = 0.0, []
    for tr in TRAMOS:
        d = estimado_s(tr)
        filas.append({'n': tr['n'], 'clave': tr['clave'],
                      'inicio': t, 'fin': t + d, 'dur': d})
        t += d
    return filas


def total_s():
    """Duración total estimada del vídeo."""
    return sum(f['dur'] for f in cronologia())


def trocear(texto, limite=LIMITE_TTS):
    """Parte un texto en trozos de como mucho ``limite`` caracteres.

    Google TTS no admite peticiones largas: se corta por la última coma y, si
    no la hay, por el último espacio. Cada trozo es una petición; la frase
    original sigue siendo un solo subtítulo.
    """
    texto = ' '.join(texto.split())
    if len(texto) <= limite:
        return [texto]
    trozos, resto = [], texto
    while len(resto) > limite:
        corte = resto.rfind(', ', 0, limite)
        if corte < limite // 2:
            corte = resto.rfind(' ', 0, limite)
        if corte <= 0:
            corte = limite
        trozos.append(resto[:corte + 1].strip())
        resto = resto[corte + 1:].strip()
    if resto:
        trozos.append(resto)
    return trozos


def _visual_texto(v):
    if v[0] == 'lamina':
        return 'lámina %d' % v[1]
    if v[0] == 'inserto':
        return 'inserto «%s»' % v[1]
    return 'clip real (%d s)' % CLIP_S


def check(verbose=False):
    """Valida capítulos, frases, visuales y que el total dé «unos 10 min».

    Devuelve las filas del informe; si algo no cuadra lanza ``SystemExit`` con
    el detalle, de modo que el vídeo no se empiece a generar con un guion
    imposible.
    """
    errores = []
    if [t['n'] for t in TRAMOS] != list(range(1, len(TRAMOS) + 1)):
        errores.append('los capítulos no van del 1 al %d en orden'
                       % len(TRAMOS))
    claves = [t['clave'] for t in TRAMOS]
    if len(set(claves)) != len(claves):
        errores.append('hay claves de capítulo repetidas: %r' % claves)
    if not os.path.isfile(DECK_PDF):
        errores.append('falta el PDF del deck: %s' % DECK_PDF)
    if not os.path.isfile(CLIP):
        errores.append('falta el clip real: %s' % CLIP)

    filas = []
    for t, f in zip(TRAMOS, cronologia()):
        if not t['voz']:
            errores.append('el capítulo %d no tiene voz' % t['n'])
        for frase in t['voz']:
            if len(frase) > LIMITE_TTS:
                errores.append('frase de %d caracteres en el capítulo %d '
                               '(máximo %d): %r'
                               % (len(frase), t['n'], LIMITE_TTS, frase[:48]))
            if not frase.strip():
                errores.append('frase vacía en el capítulo %d' % t['n'])
        v = t['visual']
        if v[0] == 'lamina':
            if not 1 <= v[1] <= 9:
                errores.append('lámina fuera de rango en el capítulo %d: %r'
                               % (t['n'], v[1]))
        elif v[0] == 'inserto':
            if v[1] not in INSERTOS:
                errores.append('inserto desconocido en el capítulo %d: %r'
                               % (t['n'], v[1]))
            elif not os.path.isfile(inserto(v[1])['ruta']):
                errores.append('falta la captura del inserto %r: %s'
                               % (v[1], INSERTOS[v[1]]['archivo']))
        elif v[0] != 'clip':
            errores.append('visual desconocido en el capítulo %d: %r'
                           % (t['n'], v))
        filas.append({
            'n': t['n'],
            'clave': t['clave'],
            'titulo': t['titulo'],
            'visual': _visual_texto(v),
            'inicio': f['inicio'],
            'fin': f['fin'],
            'dur': f['dur'],
            'palabras': palabras(t),
            'habla': habla_s(t),
            'frases': len(t['voz']),
        })

    total = total_s()
    if not VENTANA_S[0] <= total <= VENTANA_S[1]:
        errores.append('la estimación suma %s (%d palabras) y debería quedar '
                       'entre %s y %s'
                       % (mmss(total), sum(f['palabras'] for f in filas),
                          mmss(VENTANA_S[0]), mmss(VENTANA_S[1])))
    if errores:
        raise SystemExit('guion_video_resumen_google_slides: '
                         + '; '.join(errores))

    if verbose:
        print('%-3s %-7s %-7s %-6s %-5s %-6s %s'
              % ('n', 'inicio', 'fin', 'dur', 'pal.', 'voz', 'visual'))
        for r in filas:
            print('%-3d %-7s %-7s %-6s %-5d %-6s %s · %s'
                  % (r['n'], mmss(r['inicio']), mmss(r['fin']),
                     mmss(r['dur']), r['palabras'], mmss(r['habla']),
                     r['visual'], r['titulo']))
        print('total %s estimado (%d palabras = %s de voz a %d ppm, ventana '
              '%s–%s)'
              % (mmss(total), sum(r['palabras'] for r in filas),
                 mmss(sum(r['habla'] for r in filas)), PPM,
                 mmss(VENTANA_S[0]), mmss(VENTANA_S[1])))
    return filas


if __name__ == '__main__':
    check(verbose=True)
