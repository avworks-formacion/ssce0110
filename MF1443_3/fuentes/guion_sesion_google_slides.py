#!/usr/bin/env python3
"""Guion y reloj de la sesión formativa de Google Slides (9 láminas).

Fuente única de verdad de los tiempos. De aquí salen:

  · la guía-chuleta impresa (``generar_guia_chuleta_sesion_google_slides.py``),
  · la primera línea —«Tiempo: …»— de las notas del orador del deck
    (``generar_presentacion_sesion_google_slides.py``).

Dos relojes, los dos cuyos tramos suman exactamente lo que se anuncia:

  · ``SESION_S = 1800``  → 30:00, versión completa (la que promete el chip
    «20–30 MIN» de portada y cierre),
  · ``CORTA_S = 1200``   → 20:00, versión exprés: mismas láminas y mismo
    guion, con el recorte que indica ``recorta`` en cada una.

El vídeo de la lámina 2 (``VIDEO_S = 34`` s) arranca solo y va **dentro** del
tiempo de esa lámina; la cortinilla de 0,8 s de cada cambio de lámina también:
no se suma aparte. El ritmo de dicción con el que se mide el guion es
``PPM = 130`` palabras por minuto (aula, con pausas), de modo que
``palabras * 60 / PPM`` es lo que se tarda en leerlo y ``check()`` comprueba que
cabe en el tramo. Si no cabe, el programa falla antes de generar nada.
"""
import sys

PPM = 130            # palabras por minuto de dicción de aula, con pausas
SESION_S = 1800      # 30:00 — versión completa
CORTA_S = 1200       # 20:00 — versión exprés
VIDEO_S = 34         # vídeo de práctica de la lámina 2 (arranca solo)

# Cada lámina:
#   n          folio del pie («3 / 9»)
#   clave      nombre de la forma de la capa (coincide con el generador del deck)
#   titulo     rótulo de la lámina, tal como se ve proyectada
#   ves        qué se ve en pantalla (para reconocerla de un vistazo)
#   dur        segundos con el reloj completo; dur_corta con el exprés
#   hitos      [(segundo, qué toca hacer)] — reloj interno de la lámina
#   guion      [('di', texto que se dice), ('cue', aviso de escena)]
#   hazlo      lo que se hace en pantalla mientras se habla
#   recorta    qué se quita y a cambio de cuánto, en la versión exprés
#   amplia     qué añadir si sobra tiempo
#   siguiente  frase-puente para pasar de lámina
#   extra      sufijo de la línea «Tiempo: …» de las notas del orador
LAMINAS = [
    {
        'n': 1,
        'clave': 'portada',
        'titulo': 'Portada · Presentación multimedia – Google Slides',
        'ves': ('Fondo pastel, chip «SESIÓN FORMATIVA · NIVEL BÁSICO», título, '
                'subtítulo, tres chips (20–30 MIN · PRÁCTICA GUIADA · '
                '0 INSTALACIONES), autoría y pie 1 / 9; a la derecha, el GIF de '
                'tres diapositivas en bucle.'),
        'dur': 60,
        'dur_corta': 60,
        'hitos': [],
        'guion': [
            ('di', 'Buenos días. Somos Amelia, Antonio Jesús, Jacob y María '
                   'Gallego. En veinte o treinta minutos vamos a ver cómo se '
                   'hace una presentación de principio a fin con Google Slides.'),
            ('di', 'El objetivo es concreto: cada uno sale de aquí con una '
                   'diapositiva propia, con un título, una idea y una imagen.'),
            ('di', 'A la derecha hay una animación en bucle: son tres '
                   'diapositivas de ejemplo. Fijaos en lo que tienen en común: '
                   'poco texto y una imagen que ayuda.'),
            ('di', 'Y una tranquilidad: no hace falta instalar nada. Solo una '
                   'cuenta de Google y un navegador.'),
        ],
        'hazlo': [
            'Deja la lámina puesta mientras saludas: el GIF se mueve solo.',
            'Comprueba el 16:9 y el pie «1 / 9» antes de empezar.',
        ],
        'recorta': 'Exprés (1:00): igual; quita la frase de la animación.',
        'amplia': ('Preséntate con nombre y módulo: SSCE0110 · MF1443_3 · '
                   'Presentación multimedia.'),
        'siguiente': '«Empecemos por lo primero: qué es Google Slides». Lámina 2.',
        'extra': '. Presentación del equipo y del objetivo de la sesión',
    },
    {
        'n': 2,
        'clave': 'que_es',
        'titulo': '¿Qué es Google Slides? · vídeo de práctica (34 s)',
        'ves': ('Cabecera «1 · QUÉ ES», tarjeta «En tres ideas», póster del '
                'vídeo con el pie «Vídeo de práctica: abrir Drive y crear una '
                'presentación (34 s)», aviso «Si es tu primera vez…» y folio '
                '2 / 9. El vídeo arranca solo al entrar en la lámina.'),
        'dur': 240,
        'dur_corta': 150,
        'hitos': [
            (0, 'Titular y tarjeta: las tres ideas.'),
            (10, 'El vídeo arranca solo (0:10). Si no lo hace, pulsa el póster.'),
            (44, 'El vídeo ha terminado (34 s). Retoma: «¿Lo habéis visto?».'),
            (120, 'Pide que abran drive.google.com y encuentren el botón Nuevo.'),
            (200, 'Cierra la lámina y pasa a «En blanco o con plantilla».'),
        ],
        'guion': [
            ('di', 'Google Slides es el editor de presentaciones de Google. Lo '
                   'resume la tarjeta de la izquierda en tres ideas.'),
            ('di', 'Primera: es gratis y vive en el navegador. No hay programa '
                   'que instalar, ni licencia, ni un Windows concreto: se abre '
                   'como una página web.'),
            ('di', 'Segunda: lo que escribes se guarda solo en Google Drive. '
                   'Aquí no hay botón de Guardar: cada cambio queda guardado, '
                   'aunque se vaya la luz a mitad de clase.'),
            ('di', 'Tercera: para entrar se abre drive.google.com con tu cuenta '
                   'de Google y se pulsa Nuevo, Google Slides.'),
            ('cue', 'VÍDEO (34 s) — arranca solo al entrar en la lámina; si no '
                    'lo hace, pulsa el póster. No lo pares.'),
            ('di', 'Fijaos en dos cosas del vídeo: cómo se entra desde la '
                   'página de inicio y cómo se pone nombre a la presentación.'),
            ('di', 'Ya está: son tres o cuatro clics. Drive, Nuevo, Google '
                   'Slides y el nombre arriba a la izquierda.'),
            ('di', '¿Y por qué merece la pena? Porque la presentación no viaja '
                   'en un pendrive: es un enlace. Quien lo abre ve siempre la '
                   'última versión, y los cambios se guardan en el mismo sitio.'),
            ('di', 'Drive es la carpeta; Slides es el editor. La presentación se '
                   'abre desde Drive y se edita ahí mismo, sin descargar nada.'),
            ('di', 'Ahora lo hacéis vosotros: abrid drive.google.com en el '
                   'ordenador o en el móvil. Quien no tenga cuenta de Google se '
                   'sienta junto a un compañero y repite los clics en la misma '
                   'pantalla.'),
            ('di', '¿Todo el mundo ve la pantalla de inicio? El botón Nuevo, '
                   'arriba a la izquierda, es la puerta de entrada a todo lo '
                   'que viene después.'),
            ('di', 'Y si es tu primera vez, repite los clics del vídeo una vez '
                   'en casa antes de la práctica.'),
        ],
        'hazlo': [
            'No toques el vídeo: arranca solo al entrar en la lámina.',
            'Ten drive.google.com abierto en otra pestaña para acompañar la '
            'apertura.',
        ],
        'recorta': ('Exprés (2:30): las tres ideas, el vídeo y una vuelta de '
                    '«¿lo veis?»; fuera el párrafo del pendrive y el de Drive '
                    'carpeta / Slides editor.'),
        'amplia': 'Pide que alguien comparta pantalla y pulse Nuevo, Google Slides.',
        'siguiente': '«Y ahora la primera decisión: en blanco o con plantilla». Lámina 3.',
        'extra': ', con el vídeo de 34 s que arranca solo',
    },
    {
        'n': 3,
        'clave': 'crear',
        'titulo': 'En blanco o con plantilla',
        'ves': ('Cabecera «2 · CREAR», dos tarjetas con captura —«En blanco» a '
                'la izquierda, «Con plantilla» a la derecha—, aviso «Regla '
                'sencilla» y folio 3 / 9.'),
        'dur': 150,
        'dur_corta': 60,
        'hitos': [],
        'guion': [
            ('di', 'Al pulsar Nuevo, Google Slides, Google nos da a elegir dos '
                   'caminos, y aquí están los dos.'),
            ('di', 'A la izquierda, la presentación en blanco: una hoja vacía '
                   'con un título y un cuadro de texto. Es la opción cuando ya '
                   'sabes qué quieres contar.'),
            ('di', 'A la derecha, la galería de plantillas: diseños ya hechos '
                   'con fondos, títulos y cajas colocadas. Solo hay que '
                   'sustituir el texto.'),
            ('di', 'La regla es sencilla: si vas justo de tiempo, plantilla; si '
                   'tienes claro el contenido, empieza en blanco.'),
            ('di', 'La plantilla no es hacer trampa: es una ayuda de diseño. Lo '
                   'que tiene que ser tuyo es el contenido, el título y la '
                   'idea.'),
            ('di', 'Para la práctica de hoy vale cualquiera de las dos. Si '
                   'alguien se bloquea, que elija una plantilla y cambie solo '
                   'el título: en dos minutos tiene una diapositiva presentable.'),
            ('di', 'Dos consejos de aula: no mezcles en la misma presentación '
                   'plantilla y hoja en blanco, y borra las cajas de la '
                   'plantilla que no uses.'),
        ],
        'hazlo': [
            'Señala primero la captura de la izquierda y después la de la derecha.',
            'Si hay proyector, abre Nuevo, Google Slides y enseña la galería.',
        ],
        'recorta': ('Exprés (1:00): los dos caminos y la regla sencilla; fuera '
                    'los consejos de aula.'),
        'amplia': 'Enseña la galería real desde Nuevo, Google Slides.',
        'siguiente': '«Vamos a lo que se toca: insertar imagen y escribir texto». Lámina 4.',
        'extra': '',
    },
    {
        'n': 4,
        'clave': 'imagen_texto',
        'titulo': 'Insertar una imagen y escribir texto',
        'ves': ('Cabecera «3 · IMAGEN Y TEXTO», captura del editor con tres '
                'marcas numeradas, tarjeta «Los tres clics» (1 Menú Insertar · '
                '2 Herramienta Texto · 3 Lienzo) y aviso «Prueba».'),
        'dur': 240,
        'dur_corta': 150,
        'hitos': [
            (0, 'Los tres clics: Insertar, Texto, Lienzo (1:40).'),
            (100, 'Demostración en directo: Insertar → Imagen → Subir (1:10).'),
            (170, 'Título de seis palabras y arrastrar la imagen (0:45).'),
            (215, 'Regla de oro y cierre de la lámina (0:25).'),
        ],
        'guion': [
            ('di', 'Esta es la lámina del paso a paso, y las tres marcas '
                   'numeradas de la captura son los tres sitios que se tocan.'),
            ('di', 'Uno: el menú Insertar. Ahí están Imagen, cuadro de texto, '
                   'forma y vídeo.'),
            ('di', 'Dos: la herramienta de texto, el icono de la T dentro de un '
                   'cuadrado. Crea un cuadro de texto nuevo.'),
            ('di', 'Tres: el lienzo, la diapositiva en sí. Se arrastra, se mueve '
                   'y se cambia de tamaño.'),
            ('cue', 'DEMOSTRACIÓN EN DIRECTO — Insertar → Imagen → Subir desde el '
                    'ordenador; elige una foto del aula y colócala.'),
            ('di', 'Después el título: Insertar, Cuadro de texto, o doble clic '
                   'en el recuadro que ya existe, y escribimos.'),
            ('di', 'Si la imagen sale enorme, arrastra una esquina con Mayús '
                   'para no deformarla; Ctrl + Z deshace.'),
            ('di', 'La regla de oro: una imagen grande que ayude a entender y '
                   'poco texto alrededor. Si tienes que leer la diapositiva en '
                   'voz alta, hay demasiado texto.'),
            ('di', 'Prueba rápida: busca una foto del equipo, insértala y '
                   'escribe un título de seis palabras. Lo revisamos en la '
                   'práctica.'),
        ],
        'hazlo': [
            'Hazlo tú en pantalla, paso a paso, con una foto del aula.',
            'Antes de pasar, comprueba que la imagen se mueve y que el texto se '
            'lee de lejos.',
        ],
        'recorta': ('Exprés (2:30): la demostración sin explicar los tres '
                    'números; la regla de oro no se quita.'),
        'amplia': 'Pide a alguien del grupo que repita la inserción mientras lo narras.',
        'siguiente': '«Esto ha sido con Insertar; veamos los cuatro menús que de verdad se usan». Lámina 5.',
        'extra': ', la parte práctica más larga',
    },
    {
        'n': 5,
        'clave': 'menus',
        'titulo': 'Los cuatro menús que se usan',
        'ves': ('Cabecera «4 · LOS MENÚS», cuatro tarjetas —Archivo, Editar, '
                'Ver e Insertar— con dos líneas cada una y aviso «Truco: si no '
                'recuerdas dónde está algo, búscalo en Insertar o en Formato».'),
        'dur': 210,
        'dur_corta': 90,
        'hitos': [
            (0, 'Los cuatro menús y un ejemplo de cada uno (1:50).'),
            (110, 'Interacción: que abran Insertar y lean las opciones (1:00).'),
            (170, 'Cierre y frase-puente (0:40).'),
        ],
        'guion': [
            ('di', 'No hace falta memorizar todos los menús de Google Slides: '
                   'con estos cuatro se hace una presentación completa.'),
            ('di', 'Archivo: renombrar la presentación, descargarla en PDF y '
                   'recuperar versiones anteriores. Ahí está también Compartir.'),
            ('di', 'Editar: deshacer, cortar y pegar. Ctrl + Z deshace en '
                   'cualquier ordenador.'),
            ('di', 'Ver: el zoom, la pantalla completa y las notas del orador. '
                   'La pantalla completa es lo que se usa para presentar sin '
                   'salir del editor.'),
            ('di', 'Insertar: imagen, cuadro de texto, forma y vídeo. Es el '
                   'menú de lo multimedia y el que más se usa hoy.'),
            ('di', 'Y el truco de la casa: si no recuerdas dónde está algo, '
                   'búscalo en Insertar o en Formato. Son menús cortos y en '
                   'español: lo que no está en uno suele estar en el de al lado.'),
            ('cue', 'INTERACCIÓN — «Abrid el menú Insertar y decidme en voz alta '
                    'qué opciones veis». Deja un minuto.'),
            ('di', 'Ahora vosotros: mirad la pantalla, abrid el menú Insertar y '
                   'decidme en voz alta qué opciones veis.'),
        ],
        'hazlo': [
            'Abre tú el menú Insertar en el proyector y ve cerrando hojas.',
            'Apunta en la pizarra las opciones que diga el grupo.',
        ],
        'recorta': ('Exprés (1:30): un ejemplo por menú y la interacción; fuera '
                    'la nota de «menús cortos» y la de pantalla completa.'),
        'amplia': 'Pregunta qué hay en Ver que no hay en Editar.',
        'siguiente': '«Y una vez escrito, ¿dónde se guarda?». Lámina 6.',
        'extra': '',
    },
    {
        'n': 6,
        'clave': 'guardar',
        'titulo': 'Se guarda solo y se comparte con un clic',
        'ves': ('Cabecera «5 · GUARDAR Y COMPARTIR», primera fila de tarjetas '
                '(Se guarda solo · Renombrar · Compartir · Descargar), segunda '
                'fila con los permisos (Lector · Comentador · Editor) y aviso '
                '«Ponle nombre antes de compartir».'),
        'dur': 210,
        'dur_corta': 90,
        'hitos': [
            (0, 'Guardado, nombre, compartir y permisos (1:50).'),
            (110, 'Interacción: con qué permiso compartirías (0:40).'),
            (170, 'Cierre y frase-puente (0:40).'),
        ],
        'guion': [
            ('di', 'La pregunta que más se repite en clase: ¿dónde se guarda? '
                   'En Google Slides se guarda solo, en Google Drive. No hay '
                   'botón de Guardar.'),
            ('di', 'El nombre está arriba a la izquierda: se hace clic y se '
                   'cambia por uno reconocible. Es lo primero que se ve cuando '
                   'alguien abre la carpeta.'),
            ('di', 'Para compartir está el botón azul: se elige el permiso y se '
                   'copia el enlace. Ojo con el permiso: como Lector el enlace '
                   'no deja cambiar nada; como Editor, cualquiera que lo tenga '
                   'puede editar.'),
            ('di', 'Tres permisos: Lector solo mira; Comentador mira y deja '
                   'comentarios; Editor escribe y cambia el diseño.'),
            ('di', 'Ejemplos: Lector para quien quiere repasar; Comentador para '
                   'quien aporta ideas; Editor para quien monta la presentación '
                   'contigo.'),
            ('di', 'Y para guardar una copia que no se toque: Archivo, '
                   'Descargar, PDF. El historial de versiones está en Archivo: '
                   'si alguien estropea algo, se recupera la versión anterior.'),
            ('di', 'Regla para clase: el nombre y el permiso se ponen antes de '
                   'compartir, no después; así no hay dos copias con el mismo '
                   'nombre.'),
            ('cue', 'INTERACCIÓN — «¿Con qué permiso compartirías la '
                    'presentación para que la vea tu familia?». Respuesta: '
                    'Lector.'),
        ],
        'hazlo': [
            'Enseña el título de arriba a la izquierda y el botón azul de '
            'Compartir en tu propia presentación.',
            'Nombra los tres permisos señalando la fila de tarjetas.',
        ],
        'recorta': ('Exprés (1:30): guardado, nombre y los tres permisos; fuera '
                    'el historial de versiones y la regla de aula.'),
        'amplia': 'Pregunta al grupo con qué permiso compartiría un trabajo en grupo (Editor).',
        'siguiente': '«Ya sabemos crear y guardar; veamos lo bueno y lo no tan bueno». Lámina 7.',
        'extra': '',
    },
    {
        'n': 7,
        'clave': 'ventajas',
        'titulo': 'Lo bueno y lo que conviene saber',
        'ves': ('Cabecera «6 · VENTAJAS E INCONVENIENTES», tarjeta «Ventajas» '
                'con tres puntos marcados, tarjeta «Inconvenientes» con tres '
                'puntos y su arreglo al lado, y aviso «Conclusión».'),
        'dur': 150,
        'dur_corta': 60,
        'hitos': [
            (0, 'Ventajas e inconvenientes, punto por punto (1:15).'),
            (100, 'Conclusión y pregunta al grupo (0:50).'),
        ],
        'guion': [
            ('di', 'Ventajas: gratis y en el navegador, sin instalar nada; se '
                   'guarda solo y se puede recuperar una versión anterior; se '
                   'comparte con un enlace y cada persona elige su permiso.'),
            ('di', 'Inconvenientes, con su arreglo al lado: sin internet no se '
                   'edita, así que descarga una copia o usa el modo sin '
                   'conexión; hace falta una cuenta de Google; y las plantillas '
                   'se repiten, así que cambia el título y añade una imagen '
                   'propia.'),
            ('di', 'Dos matices: el modo sin conexión se activa en Drive y no '
                   'hace falta para una sesión corta; y dos grupos con la misma '
                   'plantilla se parecen, pero con un título propio y una foto '
                   'vuestra ya son vuestras.'),
            ('di', 'Conclusión: para clase y trabajo en grupo, Google Slides '
                   'funciona; para presentar sin conexión, lleva el PDF como '
                   'copia de seguridad.'),
            ('cue', 'PREGUNTA AL GRUPO — «¿Alguien ha presentado alguna vez sin '
                    'internet? ¿Qué pasó?».'),
        ],
        'hazlo': [
            'Lee los tres puntos de cada tarjeta y señala el arreglo del lado '
            'derecho.',
            'Termina con el aviso «Conclusión» antes de pasar a la práctica.',
        ],
        'recorta': 'Exprés (1:00): los tres puntos de ventajas y la conclusión.',
        'amplia': 'Pregunta al grupo: ¿alguien ha presentado alguna vez sin internet?',
        'siguiente': '«Y ahora lo hacéis vosotros». Lámina 8.',
        'extra': '',
    },
    {
        'n': 8,
        'clave': 'practica',
        'titulo': 'Ahora te toca: crea tu primera diapositiva',
        'ves': ('Cabecera «7 · PRÁCTICA GUIADA», cinco tarjetas numeradas '
                '(1 Entra · 2 Crea · 3 Escribe · 4 Inserta · 5 Presenta), aviso '
                '«Cuando termines: cambia el nombre, comparte el enlace…» y la '
                'banda «cada persona enseña su diapositiva en menos de un minuto».'),
        'dur': 480,
        'dur_corta': 480,
        'hitos': [
            (0, 'Explicar los cinco pasos y el reparto de tiempos.'),
            (60, 'Paso 1 · Entra: drive.google.com con tu cuenta (0:45).'),
            (105, 'Paso 2 · Crea: Nuevo → Google Slides (0:45).'),
            (150, 'Paso 3 · Escribe: título y una idea (2:00).'),
            (270, 'Paso 4 · Inserta: Insertar → Imagen → Subir (2:30).'),
            (420, 'Paso 5 · Presenta y muestra en menos de un minuto (1:00).'),
        ],
        'guion': [
            ('di', 'Ahora te toca a ti: cinco pasos y ocho minutos.'),
            ('di', 'Se hace a la vez y en voz alta, esperando a que todo el '
                   'grupo termine cada paso antes de pasar al siguiente.'),
            ('cue', 'PASO 1 (0:45) — «Abre drive.google.com con tu cuenta». '
                    'PASO 2 (0:45) — «Nuevo, Google Slides».'),
            ('di', 'Paso 1: abre Drive con tu cuenta. Paso 2: Nuevo, Google '
                   'Slides; si te lías, elige una plantilla y cámbiale el '
                   'título.'),
            ('cue', 'PASO 3 (2:00) — «Escribe un título y una sola idea».'),
            ('di', 'Paso 3: escribe un título y una idea; una sola idea, la que '
                   'quieras contar.'),
            ('cue', 'PASO 4 (2:30) — «Insertar, Imagen, Subir».'),
            ('di', 'Paso 4: Insertar, Imagen, Subir, y coloca la foto donde '
                   'ayude a entender.'),
            ('cue', 'PASO 5 (1:00) — «Ponle nombre, Presentar y enséñala».'),
            ('di', 'Paso 5: ponle nombre, pulsa Presentar y comprueba que se lee '
                   'desde el fondo del aula.'),
            ('di', 'Quien no tenga cuenta de Google se sienta junto a un '
                   'compañero y repite los clics en la misma pantalla.'),
            ('di', 'Al terminar, cada persona enseña su diapositiva al grupo en '
                   'menos de un minuto: lo que importa es que se entienda la '
                   'idea, no el diseño.'),
        ],
        'hazlo': [
            'Pon un cronómetro visible: los hitos de arriba son el reloj.',
            'Pasa por las mesas en los pasos 3 y 4; no des más indicaciones si '
            'no te las piden.',
        ],
        'recorta': ('En exprés la práctica sigue siendo de ocho minutos: es la '
                    'única lámina que no se recorta.'),
        'amplia': ('Reto para quien acabe antes: añade una segunda diapositiva '
                   'con una gráfica sencilla.'),
        'siguiente': '«Tiempo. Veamos lo que nos llevamos». Lámina 9.',
        'extra': ', práctica guiada dentro de la sesión de 20–30 min',
    },
    {
        'n': 9,
        'clave': 'cierre',
        'titulo': 'Cierre · Ya sabes crear y presentar',
        'ves': ('Fondo pastel, chip «CIERRE · SESIÓN FORMATIVA», título «Ya '
                'sabes crear y presentar», subtítulo, chips (20–30 MIN · NIVEL '
                'BÁSICO · PREGUNTAS), autoría y pie 9 / 9.'),
        'dur': 60,
        'dur_corta': 60,
        'hitos': [],
        'guion': [
            ('di', 'Resumiendo, tres ideas: una idea por diapositiva, una imagen '
                   'que ayude y probar siempre el modo presentación antes de dar '
                   'la clase por preparada.'),
            ('di', 'La presentación de práctica se queda compartida en Drive: el '
                   'enlace sirve para repasarla en casa.'),
            ('di', 'Turno breve de preguntas. Gracias por la participación.'),
        ],
        'hazlo': [
            'Deja la lámina de cierre puesta durante las preguntas.',
            'Si queda tiempo, reparte el enlace de la presentación de ejemplo.',
        ],
        'recorta': 'Exprés (1:00): las tres ideas y corta; las preguntas, fuera.',
        'amplia': 'Comparte el enlace de la presentación de práctica por el chat del aula.',
        'siguiente': 'Fin de la sesión.',
        'extra': ', cierre y preguntas',
    },
]


def lamina(clave):
    """Devuelve la lámina por su clave (la del generador del deck)."""
    for l in LAMINAS:
        if l['clave'] == clave:
            return l
    raise KeyError('lámina desconocida: %r' % clave)


def mmss(seg):
    seg = int(round(seg))
    return '%d:%02d' % (seg // 60, seg % 60)


def palabras(l):
    """Palabras del guion que se dicen (los «cue» no se leen)."""
    return sum(len(t.split()) for tipo, t in l['guion'] if tipo == 'di')


def pausa_video(l):
    """Segundos de la lámina en que no se habla porque corre el vídeo."""
    return VIDEO_S if l['clave'] == 'que_es' else 0


def presupuesto_s(l, corta=False):
    """Segundos de voz disponibles: el tramo menos el vídeo, si lo lleva."""
    return (l['dur_corta'] if corta else l['dur']) - pausa_video(l)


def habla_s(l):
    """Segundos que se tarda en leer el guion entero a ``PPM`` palabras/min."""
    return palabras(l) * 60.0 / PPM


def margen_s(l):
    """Colchón del tramo completo: lo que sobra entre guion y reloj."""
    return presupuesto_s(l) - habla_s(l)


def cronologia(corta=False):
    """Tramos acumulados de las nueve láminas, empezando en 0."""
    t = 0
    filas = []
    for l in LAMINAS:
        d = l['dur_corta'] if corta else l['dur']
        filas.append({'n': l['n'], 'inicio': t, 'fin': t + d, 'dur': d})
        t += d
    return filas


def tramo(clave, corta=False):
    """(inicio, fin, dur) de una lámina en el reloj pedido."""
    for l, f in zip(LAMINAS, cronologia(corta)):
        if l['clave'] == clave:
            return f['inicio'], f['fin'], f['dur']
    raise KeyError('lámina desconocida: %r' % clave)


def linea_tiempo(clave, corta=False):
    """Primera línea de las notas del orador; la comparten deck y chuleta."""
    l = lamina(clave)
    ini, fin, dur = tramo(clave, corta)
    return 'Tiempo: %s%s (reloj %s–%s, lámina %d / %d).\n' % (
        mmss(dur), l['extra'], mmss(ini), mmss(fin), l['n'], len(LAMINAS))


def notas(clave):
    """Notas del orador de una lámina, listas para el deck.

    La primera línea es la misma que encabeza la chuleta; debajo va el guion en
    su orden —lo que se dice y, en su sitio, los avisos de escena—, lo que hay
    que hacer en pantalla, la frase-puente y el recorte exprés. Así el deck, la
    vista de presentador y la chuleta impresa dicen exactamente lo mismo.
    """
    l = lamina(clave)
    lineas = [linea_tiempo(clave).rstrip('\n')]
    primero = True
    for tipo, texto in l['guion']:
        if tipo == 'di':
            lineas.append(('Qué decir: ' if primero else '') + texto)
            primero = False
        else:
            lineas.append('▶ ' + texto)
    lineas.append('En pantalla:')
    lineas.extend('- ' + x for x in l['hazlo'])
    lineas.append('Siguiente: ' + l['siguiente'])
    lineas.append('Si vas justo: ' + l['recorta'])
    return '\n'.join(lineas)


def check(verbose=False):
    """Valida los relojes y que cada guion cabe en su tramo.

    Devuelve la lista de filas del informe; si algo no cuadra, lanza
    ``SystemExit`` con el detalle, de modo que ni el deck ni la chuleta se
    generen con un reloj imposible.
    """
    errores = []
    if [l['n'] for l in LAMINAS] != list(range(1, len(LAMINAS) + 1)):
        errores.append('los folios no van del 1 al %d en orden' % len(LAMINAS))
    claves = [l['clave'] for l in LAMINAS]
    if len(set(claves)) != len(claves):
        errores.append('hay claves de lámina repetidas: %r' % claves)

    for corta, total in ((False, SESION_S), (True, CORTA_S)):
        suma = sum(f['dur'] for f in cronologia(corta))
        if suma != total:
            errores.append('el reloj %s suma %s y debería sumar %s' % (
                'exprés' if corta else 'completo', mmss(suma), mmss(total)))

    filas = []
    for l, f in zip(LAMINAS, cronologia(False)):
        for seg, _ in l['hitos']:
            if not 0 <= seg < l['dur']:
                errores.append('hito fuera de tramo en la lámina %d: %s'
                               % (l['n'], mmss(seg)))
        if l['hitos'] and [s for s, _ in l['hitos']] != sorted(s for s, _ in l['hitos']):
            errores.append('hitos desordenados en la lámina %d' % l['n'])
        if l['dur_corta'] > l['dur']:
            errores.append('la lámina %d dura más en exprés que en completo'
                           % l['n'])
        if l['dur_corta'] - pausa_video(l) <= 0:
            errores.append('la lámina %d no tiene voz en exprés' % l['n'])
        if habla_s(l) > presupuesto_s(l):
            errores.append(
                'el guion de la lámina %d no cabe: %d palabras = %s a %d ppm, '
                'y el tramo tiene %s de voz (sobran %s)' % (
                    l['n'], palabras(l), mmss(habla_s(l)), PPM,
                    mmss(presupuesto_s(l)), mmss(habla_s(l) - presupuesto_s(l))))
        filas.append({
            'n': l['n'],
            'titulo': l['titulo'],
            'inicio': f['inicio'],
            'fin': f['fin'],
            'dur': f['dur'],
            'palabras': palabras(l),
            'habla': habla_s(l),
            'margen': margen_s(l),
        })

    if errores:
        raise SystemExit('guion_sesion_google_slides: ' + '; '.join(errores))

    if verbose:
        print('%-3s %-7s %-7s %-6s %-6s %-6s %s'
              % ('n', 'inicio', 'fin', 'dur', 'pal.', 'guion', 'margen'))
        for r in filas:
            print('%-3d %-7s %-7s %-6s %-6d %-6s %s'
                  % (r['n'], mmss(r['inicio']), mmss(r['fin']), mmss(r['dur']),
                     r['palabras'], mmss(r['habla']), mmss(r['margen'])))
        print('total %s (%d palabras, %s de voz a %d ppm)'
              % (mmss(SESION_S), sum(r['palabras'] for r in filas),
                 mmss(sum(r['habla'] for r in filas)), PPM))
    return filas


if __name__ == '__main__':
    check(verbose=True)
    sys.exit(0)

