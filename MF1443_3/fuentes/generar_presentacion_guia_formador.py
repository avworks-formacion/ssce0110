#!/usr/bin/env python3
"""Genera el deck-guía del formador (19 láminas) a partir de `guia_formador_1.2.2.html`.

No es el deck de clase (ese es `generar_presentacion_112_aula.py`): es la guía en
formato presentación, para quien monta o imparte el epígrafe 1.2.2 en Google
Workspace. Mismo contenido y mismo orden que la guía HTML, con la composición del
tema `theme_canva.py` (bloques a sangre, cifras gigantes, tarjetas numeradas).

Uso:
    python3 generar_presentacion_guia_formador.py
    soffice --headless --convert-to pptx --outdir .. presentacion_MF1443_3_guia_formador_1.2.2.fodp
    soffice --headless --convert-to pdf  --outdir .. presentacion_MF1443_3_guia_formador_1.2.2.fodp
    python3 postprocess_pptx.py ../presentacion_MF1443_3_guia_formador_1.2.2.pptx \\
            --alt presentacion_MF1443_3_guia_formador_1.2.2.alt.json
    python3 check_deck.py ../presentacion_MF1443_3_guia_formador_1.2.2.pptx --strict
"""
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

from deck import Slide  # noqa: E402
from theme_canva import (  # noqa: E402
    build, head, cards, numcards, callout, chip, chips, dark_bg,
    footer_dark, linklist, tile,
)

SRC = os.path.join(BASE, 'presentacion_MF1443_3_guia_formador_1.2.2')
AUTOR = 'Aj Fonts · CEFI Formación (Almonte)'
PIE = 'MF1443_3 · 1.2.2 · Guía del formador · Google Workspace'
GUIA = 'https://avworks-formacion.github.io/ssce0110/MF1443_3/guia_formador_1.2.2.html'
GUIA_TXT = 'avworks-formacion.github.io/ssce0110/MF1443_3/guia_formador_1.2.2.html'

d = build()
d.meta(
    title='Guía del formador · montar el 1.2.2 en Google Workspace · MF1443_3',
    author=AUTOR,
    subject='SSCE0110 · MF1443_3 · guía del formador · Drive, Slides, Classroom',
    description=('Diecinueve láminas para quien monta o imparte el epígrafe 1.2.2: '
                 'qué piezas hay, por qué no hace falta ningún complemento, cuenta y '
                 'rol, carpeta de Drive, subida, conversión a Slides, permisos, '
                 'presentación en aula, Classroom, regeneración y lista de comprobación.'),
    keywords=('SSCE0110, MF1443_3, 1.2.2, guía del formador, Google Drive, Google Slides, '
              'Classroom, permisos, presentador'),
)

# ---------- 1 · PORTADA ----------
s = Slide(d, 'Portada')
dark_bg(s)
chip(s, 2.3, 2.6, 'GUÍA DEL FORMADOR · MF1443_3', 'BtnTeal')
s.text(2.3, 4.05, 28.6, 4.9,
       [{'s': 'TitleD', 'r': [('Montar el 1.2.2 en Google Workspace', None)]}],
       name='titulo')
s.text(2.3, 9.3, 26.6, 3.2,
       [{'s': 'SubLD', 'r': [('De los archivos del repositorio a la carpeta que abre el '
                              'alumnado: subir, convertir, compartir, presentar y '
                              'regenerar. Sin instalar nada.', None)]}],
       name='subtitulo')
chips(s, 2.3, 13.0, [('0 COMPLEMENTOS', 'BtnTeal'), ('13 LÁMINAS · 16:9', 'BtnMagenta'),
                     ('DRIVE + SLIDES', 'BtnAmber')])
footer_dark(s, 'SSCE0110 · Aj Fonts · CEFI Formación (Almonte) · revisado el 16/12/2026', '1')
s.notes('Qué decir: esta guía no repite el contenido del epígrafe (el párrafo y sus tipos están en la teoría y en los decks).\n'
        'Explica el envoltorio: qué archivos hay, dónde se publican, con qué permisos y cómo se regeneran.\n'
        'La idea que hay que llevarse: se hace todo desde el navegador, con una cuenta de Google y cero instalaciones.')

# ---------- 2 · QUÉ ES Y PARA QUIÉN ----------
s = Slide(d, 'QueEs')
y = head(s, 'LA GUÍA', 'Qué es esta guía y para quién',
         'El envoltorio: archivos, publicación y permisos. El contenido no se repite.')
b = cards(s, y, [
    ('Para quién', [{'s': 'CardBodyG', 'r': [('Quien monta o imparte: formador o profesor del módulo.', None)]}]),
    ('Qué explica', [{'s': 'CardBodyG', 'r': [('El envoltorio: archivos que se entregan, dónde se publican y con qué permisos.', None)]}],
     'PillTeal'),
    ('Qué no repite', [{'s': 'CardBodyG', 'r': [('El contenido del epígrafe: está en la teoría y en los decks.', None)]}],
     'PillMagenta'),
])
callout(s, b + 0.5, 'ok',
        [{'s': 'BodySG', 'r': [('Al alumnado no se le entrega esta guía: ', None),
                               ('se le entrega un solo enlace, el de la carpeta de Drive.', 'AccentSpanG')]}])
s.footer(PIE, '2')
s.notes('Qué decir: la guía es para quien monta o imparte, no para el grupo. Al alumnado se le manda un enlace.\n'
        'Si alguien pregunta por los contenidos de tipografía, párrafo o sangría, se le remite a la teoría y a los decks; aquí solo se monta la entrega.')

# ---------- 3 · LAS PIEZAS ----------
s = Slide(d, 'Piezas')
y = head(s, 'LAS PIEZAS', 'Cuatro piezas, dos decks',
         'El repositorio guarda el origen; Drive guarda lo que abre el alumnado.')
b = s.grid(2.0, y, [14.2, 15.6], [
    [('Pieza y archivo', 'CellHeadG'), ('Para qué sirve', 'CellHeadG')],
    [('Deck de proyección (13) · presentacion_…_parrafo_aula.pptx', 'CellBigG'),
     ('Se proyecta en clase: cuerpo 24–28 pt, seis líneas por lámina y notas en las trece.', 'CellSmG')],
    [('Deck de estudio (23) · presentacion_…_parrafo.pptx', 'CellBigG'),
     ('Material de lectura con el test de diez preguntas. No se proyecta.', 'CellSmG')],
    [('Generadores y auditoría · MF1443_3/fuentes/', 'CellBigG'),
     ('Regenerar los decks sin PowerPoint y comprobar que caben (sección 8).', 'CellSmG')],
    [('Entrega en la nube · carpeta «MF1443_3 · 1.2.2 El párrafo»', 'CellBigG'),
     ('Dos presentaciones nativas de Slides (13 y 23) y el PDF, compartidas por enlace.', 'CellSmG')],
], row_h=1.95, head_h=1.05, name='piezas')
callout(s, b + 0.45, 'info',
        [{'s': 'BodySG', 'r': [('En la carpeta compartida quedan tres archivos: ', None),
                               ('Slides de 13, Slides de 23 y el PDF.', 'AccentSpanG')]}])
s.footer(PIE, '3')
s.notes('Qué decir: la tabla distingue el origen (repositorio) de la entrega (Drive). Son dos decks del mismo contenido: 13 láminas para proyectar y 23 para leer.\n'
        'En la carpeta compartida solo hay tres archivos: las dos presentaciones nativas y el PDF de respaldo.')

# ---------- 4 · CERO COMPLEMENTOS ----------
s = Slide(d, 'CeroComplementos')
dark_bg(s)
s.text(2.3, 2.55, 20.0, 0.9, [{'s': 'KickerDark', 'r': [('LO PRIMERO', None)]}],
       name='antetitulo')
s.text(2.4, 4.0, 13.0, 7.7, [{'s': 'Mega', 'r': [('0', None)]}], name='cifra')
s.text(2.8, 11.3, 13.0, 2.7,
       [{'s': 'MegaLabel', 'r': [('complementos', None)]},
        {'s': 'MegaLabel', 'r': [('que instalar', None)]}], name='etiqueta')
yy = 5.6
for text in ('Solo un navegador y una cuenta de Google.',
             'Ni Drive para escritorio, ni plantillas, ni complementos del Marketplace.',
             'Si alguien dice que hace falta un complemento, no es cierto.'):
    yy = tile(s, 17.4, yy, 14.4, text) + 0.4
footer_dark(s, PIE, '4')
s.notes('Qué decir: Drive y Slides se usan desde el navegador con una cuenta de Google. No hay que descargar Drive para escritorio ni instalar complementos.\n'
        'Si alguien ha oído que hace falta un complemento del Marketplace para presentar, se le dice con claridad que no es cierto.')

# ---------- 5 · POR QUÉ NO HACE FALTA ----------
s = Slide(d, 'SinComplementos')
y = head(s, 'LA PREGUNTA', 'Por qué no hace falta',
         'Cuatro razones; ninguna depende de instalar nada en ningún equipo.')
b = cards(s, y, [
    ('Las notas viajan dentro',
     [{'s': 'CardBodyG', 'r': [('Las 13 láminas llevan notesSlide y sobreviven a la conversión a Slides.', None)]}]),
    ('La vista de presentador es nativa',
     [{'s': 'CardBodyG', 'r': [('En el desplegable de Presentar: notas y cronómetro en otra ventana.', None)]}],
     'PillTeal'),
], w=14.3, gap=1.2)
b = cards(s, b + 0.45, [
    ('Los complementos no viajan',
     [{'s': 'CardBodyG', 'r': [('Se instalan en cada cuenta, no en el archivo: quien reciba el enlace no los tendría.', None)]}],
     'PillMagenta'),
    ('Y piden permisos',
     [{'s': 'CardBodyG', 'r': [('Acceso a tus archivos de Drive para proyectar trece láminas: riesgo gratuito.', None)]}],
     'PillAmber'),
], w=14.3, gap=1.2)
s.footer(PIE, '5')
s.notes('Qué decir: las cuatro razones se resumen en una: lo que hace falta ya está en el archivo o en el navegador.\n'
        'La más contundente para el aula es la tercera: los complementos se instalan por cuenta, así que quien reciba el enlace no vería lo mismo.\n'
        'Para la vista de presentador hay que permitir ventanas emergentes de docs.google.com.')

# ---------- 6 · COMPLEMENTOS OPCIONALES ----------
s = Slide(d, 'ComplementosOpcionales')
y = head(s, 'SI AUN ASÍ SE QUIEREN', 'Opcionales y de quien prepara',
         'Son opcionales y de quien prepara: ninguno es necesario para lo que hay montado.')
b = s.grid(2.0, y, [8.0, 8.2, 13.6], [
    [('Complemento', 'CellHeadG'), ('Para qué', 'CellHeadG'), ('Aviso', 'CellHeadG')],
    [('Remote for Slides', 'CellBigG'), ('Pasar láminas desde el móvil', 'CellSmG'),
     ('Pide acceso a tus presentaciones; con un mando USB no hace falta.', 'CellSmG')],
    [('Slides Timer', 'CellBigG'), ('Cronómetro visible en la lámina', 'CellSmG'),
     ('Se instala por cuenta; el público no lo ve si no está en el aula.', 'CellSmG')],
    [('Unsplash Photos', 'CellBigG'), ('Fotos con licencia libre', 'CellSmG'),
     ('Pide permiso de lectura; el deck no usa fotos.', 'CellSmG')],
    [('Slides Toolbox', 'CellBigG'), ('Alinear y limpiar formas', 'CellSmG'),
     ('Útil para editar; estorba en clase.', 'CellSmG')],
    [('Pear Deck / Nearpod', 'CellBigG'), ('Preguntas en directo', 'CellSmG'),
     ('Cambia el deck y pide cuenta de centro; es otro modelo de clase.', 'CellSmG')],
], row_h=1.85, head_h=0.95, name='opcionales')
s.footer(PIE, '6')
s.notes('Qué decir: si se instala uno, se hace en el equipo desde el que se presenta, se comprueba antes de clase y se desinstala al terminar si no se va a usar más.\n'
        'El aviso que importa es el de los permisos: casi todos piden acceso a las presentaciones o a la cuenta. Para proyectar trece láminas no compensa.')

# ---------- 7 · PASO 1: CUENTA, ROL Y NAVEGADOR ----------
s = Slide(d, 'CuentaRol')
y = head(s, 'PASO 1 · CUENTA', 'Cuenta, rol y navegador',
         'Lo único imprescindible: una cuenta de Google y un navegador actualizado.', 'Teal')
b = cards(s, y, [
    ('Cuenta personal o del centro',
     [{'s': 'CardBodyG', 'r': [('Con Workspace del centro, el administrador puede bloquear el enlace público.', None)]}]),
    ('La cuenta no puede caducar',
     [{'s': 'CardBodyG', 'r': [('Si es de alumno o temporal, el enlace deja de funcionar cuando se cierra.', None)]}],
     'PillTeal'),
], w=14.3, gap=1.2)
b = cards(s, b + 0.45, [
    ('Rol en Classroom',
     [{'s': 'CardBodyG', 'r': [('Matriculada como alumna no se puede crear material: la API responde 403.', None)]}],
     'PillMagenta'),
    ('Navegador',
     [{'s': 'CardBodyG', 'r': [('Permitir ventanas emergentes de docs.google.com. No hay que instalar nada.', None)]}],
     'PillAmber'),
], w=14.3, gap=1.2)
s.footer(PIE, '7')
s.notes('Qué decir: la cuenta de prueba de la entrega fue crujeink@gmail.com, una cuenta personal: nadie más decide los permisos de compartir. Con cuenta del centro, el administrador puede bloquear «cualquiera con el enlace».\n'
        'Ojo con usar la cuenta temporal del aula: cuando se cierra, los enlaces dejan de funcionar. Para material de curso, cuenta del centro o cuenta propia.')

# ---------- 8 · PASO 2: CARPETA EN DRIVE ----------
s = Slide(d, 'CarpetaDrive')
y = head(s, 'PASO 2 · CARPETA', 'Preparar la carpeta en Drive',
         'Una carpeta, un enlace: lo que se comparte es la carpeta, no cada archivo.', 'Teal')
b = numcards(s, y, [
    ('1', 'Crear la carpeta',
     [{'s': 'CardBodyG', 'r': [('En Mi unidad, con nombre estable: MF1443_3 · 1.2.2 El párrafo.', None)]}]),
    ('2', 'El nombre importa',
     [{'s': 'CardBodyG', 'r': [('Es lo primero que ve quien abre el enlace y lo que se cita en Classroom.', None)]}],
     'BtnTeal'),
    ('3', 'Mejor en unidad compartida',
     [{'s': 'CardBodyG', 'r': [('El material sobrevive a cambios de profesorado; las reglas las fija el administrador.', None)]}],
     'BtnMagenta'),
], w=9.6)
callout(s, b + 0.35, 'ok',
        [{'s': 'BodySG', 'r': [('Una sola carpeta y no una por archivo: ', None),
                               ('se comparte un enlace, no tres; si se sustituye el PDF, el enlace sigue valiendo.', 'AccentSpanG')]}])
s.footer(PIE, '8')
s.notes('Qué decir: la carpeta que está en uso se llama «MF1443_3 · 1.2.2 El párrafo» y vive dentro de «CEFI.SSCE0110 HABILITACIÓN DOCENTE».\n'
        'El nombre no es decorativo: es lo primero que ve quien recibe el enlace y lo que se cita en Classroom. Módulo, epígrafe y título, en ese orden.')

# ---------- 9 · PASO 3: SUBIR LOS ORIGINALES ----------
s = Slide(d, 'SubirOriginales')
y = head(s, 'PASO 3 · SUBIR', 'Subir los originales, sin forzar el formato',
         'Tal como salen del repositorio: los dos .pptx y el PDF de proyección.', 'Teal')
b = cards(s, y, [
    ('Qué se sube',
     [{'s': 'CardBodyG', 'r': [('El .pptx de 13, el .pptx de 23 y el .pdf de proyección.', None)]}]),
    ('Cómo se sube',
     [{'s': 'CardBodyG', 'r': [('Arrastrar a la carpeta o Nuevo → Subir archivos.', None)]}],
     'PillTeal'),
], w=14.3, gap=1.2)
b = callout(s, b + 0.5, 'warn',
            [{'s': 'BodySG', 'r': [('No se fuerza el tipo «Presentación de Google» en la subida: ', None),
                                   ('por API, Drive devuelve HTTP 400 invalidContentType', 'AccentSpanG'),
                                   ('; en la interfaz, subir un .pptx solo lo guarda.', None)]}])
callout(s, b + 0.45, 'info',
        [{'s': 'BodySG', 'r': [('No activar «Convertir los archivos subidos a formato de Google»: ', None),
                               ('es global y hace perder el original .pptx sin avisar.', 'AccentSpanG')]}])
s.footer(PIE, '9')
s.notes('Qué decir: se suben los originales sin tocar el tipo. Si se pide por API que entre ya como presentación de Google, Drive responde 400 invalidContentType.\n'
        'Tampoco se activa la conversión automática de Drive: es global para todas las subidas y se queda sin el .pptx original. La conversión se hace copiando, en el paso siguiente.')

# ---------- 10 · PASO 4: CONVERTIR A SLIDES ----------
s = Slide(d, 'ConvertirSlides')
y = head(s, 'PASO 4 · CONVERTIR', 'Convertir a presentación de Google',
         'Una copia nativa en la misma carpeta; el .pptx original se queda donde estaba.', 'Teal')
b = numcards(s, y, [
    ('1', 'Abrir el .pptx',
     [{'s': 'CardBodyG', 'r': [('Doble clic o Abrir con → Presentaciones de Google.', None)]}]),
    ('2', 'Guardar como…',
     [{'s': 'CardBodyG', 'r': [('Archivo → Guardar como presentación de Google.', None)]}],
     'BtnTeal'),
    ('3', 'Renombrar la copia',
     [{'s': 'CardBodyG', 'r': [('«1.2.2 El párrafo · proyección (13 láminas)».', None)]}],
     'BtnMagenta'),
    ('4', 'Comprobar y limpiar',
     [{'s': 'CardBodyG', 'r': [('13 diapositivas, 16:9 y notas; borrar los .pptx de la carpeta.', None)]}],
     'BtnAmber'),
], w=7.05, gap=0.4)
callout(s, b + 0.3, 'warn',
        [{'s': 'BodySG', 'r': [('La conversión congela una foto del archivo: ', None),
                               ('si se regenera el .pptx hay que volver a subir, convertir y sustituir.', 'AccentSpanG')]}])
s.footer(PIE, '10')
s.notes('Qué decir: la copia nativa se renombra con el nombre que verá el alumnado; la de 23 láminas se llama «1.2.2 El párrafo · estudio (23 láminas)».\n'
        'Antes de borrar nada se comprueban las 13 diapositivas, el 16:9 y las notas (Ver → Mostrar notas del orador). Después se borran los .pptx intermedios para que queden tres archivos.\n'
        'Por API, la conversión es una copia con tipo google-apps.presentation y el borrado del .pptx; lo que se edite en Slides no vuelve al repositorio.')

# ---------- 11 · PASO 5: COMPARTIR LA CARPETA ----------
s = Slide(d, 'CompartirCarpeta')
y = head(s, 'PASO 5 · COMPARTIR', 'Compartir la carpeta: lector, por enlace',
         'El alumnado abre sin cuenta, sin instalar nada y sin tocar el repositorio.', 'Teal')
b = numcards(s, y, [
    ('1', 'Clic derecho en la carpeta',
     [{'s': 'CardBodyG', 'r': [('Compartir → Compartir con otros.', None)]}]),
    ('2', 'Cambiar el acceso',
     [{'s': 'CardBodyG', 'r': [('De «Restringido» a «Cualquier persona que tenga el enlace», rol Lector.', None)]}],
     'BtnTeal'),
    ('3', 'Probar sin sesión',
     [{'s': 'CardBodyG', 'r': [('En una ventana privada se ve la carpeta, sus tres archivos y la presentación.', None)]}],
     'BtnMagenta'),
], w=9.6)
callout(s, b + 0.4, 'warn',
        [{'s': 'BodySG', 'r': [('El permiso se hereda: ', None),
                               ('si un archivo restringe, el enlace de la carpeta puede no abrirlo; el candado debe estar en «Compartir con la carpeta».', 'AccentSpanG')]}])
s.footer(PIE, '11')
s.notes('Qué decir: el permiso está puesto en la carpeta, no en los archivos sueltos. Si alguien restringe un archivo concreto, deja de heredar y el enlace de la carpeta puede fallar.\n'
        'Dejar activado que se pueda descargar, imprimir y copiar: si se desactiva, el PDF de respaldo no se puede bajar y se pierde la copia sin conexión.\n'
        'Por API el permiso activo es anyoneWithLink, role reader y allowFileDiscovery false.')

# ---------- 12 · PASO 5: ROLES ----------
s = Slide(d, 'Roles')
y = head(s, 'PASO 5 · ROLES', 'Qué rol para quién',
         'El que está puesto es Lector; Editor nunca para el grupo entero.', 'Teal')
b = s.grid(2.0, y, [6.0, 12.0, 11.8], [
    [('Rol', 'CellHeadG'), ('Qué puede hacer', 'CellHeadG'), ('Cuándo usarlo', 'CellHeadG')],
    [('Lector', 'CellBigG'),
     ('Ver, presentar y (si está permitido) descargar, imprimir y copiar.', 'CellSmG'),
     ('El que está puesto: es el que necesita el alumnado.', 'CellSmG')],
    [('Comentador', 'CellBigG'), ('Además, dejar comentarios.', 'CellSmG'),
     ('Para devolver observaciones sobre el material, si interesa.', 'CellSmG')],
    [('Editor', 'CellBigG'),
     ('Cambiar el archivo para todo el grupo: un cambio lo ven todos.', 'CellSmG'),
     ('Nunca: quien edita descuadra el diseño que el generador ha medido.', 'CellSmG')],
], row_h=2.2, head_h=0.95, name='roles')
callout(s, b + 0.45, 'info',
        [{'s': 'BodySG', 'r': [('Por API: anyoneWithLink, role reader, allowFileDiscovery false: ', None),
                               ('se abre con el enlace, pero no aparece en búsquedas ni en el Drive de nadie.', 'AccentSpanG')]}])
s.footer(PIE, '12')
s.notes('Qué decir: el enlace se abre, pero con allowFileDiscovery en false no aparece en las búsquedas de Google ni en el Drive de nadie: solo llega quien tiene el enlace.\n'
        'Editor para el grupo entero es un error: cualquiera descuadra las tarjetas, que están medidas para ese texto exacto.')

# ---------- 13 · PASO 6: ANTES DE ENTRAR ----------
s = Slide(d, 'AntesDeEntrar')
y = head(s, 'PASO 6 · ANTES', 'Antes de entrar en clase',
         'Cuatro comprobaciones que se hacen una vez, antes de que llegue el grupo.', 'Magenta')
b = numcards(s, y, [
    ('1', '13 láminas',
     [{'s': 'CardBodyG', 'r': [('Abrir la de proyección y confirmar que arriba pone 13.', None)]}]),
    ('2', 'Ventanas emergentes',
     [{'s': 'CardBodyG', 'r': [('Permitir las de docs.google.com y probar la vista de presentador.', None)]}],
     'BtnTeal'),
    ('3', 'Proyector',
     [{'s': 'CardBodyG', 'r': [('Silenciar notificaciones; comprobar que el proyector está en 16:9.', None)]}],
     'BtnMagenta'),
    ('4', 'Respaldo',
     [{'s': 'CardBodyG', 'r': [('Tener la pestaña del PDF abierta por si falla la red.', None)]}],
     'BtnAmber'),
], w=7.05, gap=0.4)
callout(s, b + 0.35, 'warn',
        [{'s': 'BodySG', 'r': [('El PDF es respaldo de la imagen, no del guion: ', None),
                               ('tiene las mismas 13 láminas a 16:9, pero no lleva las notas del orador.', 'AccentSpanG')]}])
s.footer(PIE, '13')
s.notes('Qué decir: se abre la presentación de 13 láminas, no la de 23, y se confirma que arriba pone 13.\n'
        'La vista de presentador se prueba una vez antes de clase: hay que permitir ventanas emergentes de docs.google.com.\n'
        'Si cae la red y se proyecta el PDF, hay que llevar las notas impresas o en el cuaderno: el PDF no las tiene.')

# ---------- 14 · PASO 6: EN CLASE ----------
s = Slide(d, 'EnClase')
y = head(s, 'PASO 6 · EN CLASE', 'Presentar sin instalar nada',
         'Las notas y el cronómetro salen en una ventana aparte que se queda en tu pantalla.', 'Magenta')
b = cards(s, y, [
    ('Presentar', [
        {'s': 'CardBodyG', 'r': [('Botón Presentar arriba a la derecha; la vista de presentador abre las notas y el cronómetro.', None)]},
        {'s': 'CardBodyG', 'r': [('Esa ventana se queda en tu pantalla, no en el proyector.', None)]},
    ]),
    ('Teclas', [
        {'s': 'CardBodyG', 'r': [('→ o espacio avanzan; ← retrocede; B deja la pantalla en negro.', None)]},
        {'s': 'CardBodyG', 'r': [('S muestra u oculta las notas; Esc sale de la presentación.', None)]},
    ], 'PillTeal'),
], w=14.3, gap=1.2)
b = callout(s, b + 0.3, 'info',
            [{'s': 'BodySG', 'r': [('No se edita en clase: es un archivo compartido. Para anotar, ', None),
                                   ('Archivo → Crear una copia', 'AccentSpanG'),
                                   (' y trabajar sobre ella.', None)]},
             {'s': 'BodySG', 'r': [('Si sale en el proyector, ', None),
                                   ('mueve su ventana', 'AccentSpanG'),
                                   (': la de notas se queda.', None)]}])
s.footer(PIE, '14')
s.notes('Qué decir: un clic en Presentar y la vista de presentador se abre en otra ventana. Las teclas son las de siempre: flechas, B para negro, S para las notas, Esc para salir.\n'
        'No se toca el texto en clase: el archivo es compartido y un cambio lo ven todos. Para anotar, se crea una copia propia.')

# ---------- 15 · PASO 7: CLASSROOM ----------
s = Slide(d, 'Classroom')
y = head(s, 'PASO 7 · CLASSROOM', 'Publicar en Classroom',
         'Hace falta rol de profesor en el curso: con cuenta de alumno, la API responde 403.', 'Amber')
b = numcards(s, y, [
    ('1', 'Entrar como profesor',
     [{'s': 'CardBodyG', 'r': [('classroom.google.com con cuenta profesora del curso.', None)]}]),
    ('2', 'Crear material',
     [{'s': 'CardBodyG', 'r': [('Trabajo en clase → Crear → Material.', None)]}],
     'BtnTeal'),
    ('3', 'Añadir el enlace',
     [{'s': 'CardBodyG', 'r': [('Añadir → Google Drive o Enlace (la carpeta).', None)]}],
     'BtnMagenta'),
    ('4', 'Publicar',
     [{'s': 'CardBodyG', 'r': [('Apunta al archivo: se ve la misma presentación, no una copia.', None)]}],
     'BtnAmber'),
], w=7.05, gap=0.4)
b = callout(s, b + 0.4, 'warn',
            [{'s': 'BodySG', 'r': [('Con cuenta de alumno no se puede: ', None),
                                   ('la API devuelve 403', 'AccentSpanG'),
                                   ('. Salidas: que la profesora pegue el enlace en el aula o crear un curso propio.', None)]}])
s.footer(PIE, '15')
s.notes('Qué decir: la cuenta con la que se probó la entrega, crujeink@gmail.com, está matriculada como alumna en CEFI.SSCE0110, así que crear material devuelve 403.\n'
        'Por eso la entrega se hizo con un enlace a la carpeta de Drive. Si se quiere publicar en Classroom, lo hace la profesora del curso o se crea un curso propio.\n'
        'El material apunta al archivo compartido: el alumnado ve la misma presentación, no una copia.\n'
        'Para que cada estudiante tenga su copia y pueda anotar, se publica como Tarea con la opción de crear copia para cada estudiante; el original de la carpeta no se toca.')

# ---------- 16 · PASO 8: REGENERAR ----------
s = Slide(d, 'Regenerar')
y = head(s, 'PASO 8 · REGENERAR', 'El deck no se edita a mano',
         'Se escribe con un generador y se convierte con LibreOffice; el .fodp es origen generado.', 'Amber')
s.rect('CodeBg', 2.0, y, 29.8, 6.2, name='bloque-codigo', desc='')
s.text(2.5, y + 0.25, 28.8, 5.7, [
    {'s': 'CodeG', 'r': [('cd MF1443_3/fuentes', None)]},
    {'s': 'CodeG', 'r': [('python3 generar_presentacion_112_aula.py', None)]},
    {'s': 'CodeG', 'r': [('soffice --headless --convert-to pptx --outdir .. presentacion_MF1443_3_1.2.2_parrafo_aula.fodp', None)]},
    {'s': 'CodeG', 'r': [('soffice --headless --convert-to pdf  --outdir .. presentacion_MF1443_3_1.2.2_parrafo_aula.fodp', None)]},
    {'s': 'CodeG', 'r': [('python3 postprocess_pptx.py ../presentacion_MF1443_3_1.2.2_parrafo_aula.pptx --alt presentacion_MF1443_3_1.2.2_parrafo_aula.alt.json', None)]},
    {'s': 'CodeG', 'r': [('python3 check_deck.py ../presentacion_MF1443_3_1.2.2_parrafo_aula.pptx --strict', None)]},
], name='codigo')
b = callout(s, y + 6.7, 'info',
            [{'s': 'BodySG', 'r': [('El orden importa: ', None),
                                   ('generar → convertir → posprocesar → auditar', 'AccentSpanG'),
                                   ('; la auditoría comprueba justo lo que arregla el posproceso.', None)]}])
s.text(2.3, b + 0.4, 29.2, 1.2,
       [{'s': 'SmallG', 'r': [('Requisitos: Python 3.9+, lxml, LibreOffice 7+, poppler-utils, Pillow y fonts-liberation.', None)]}],
       name='requisitos')
s.footer(PIE, '16')
s.notes('Qué decir: los decks no se editan a mano; se escribe el generador, se convierte con LibreOffice y se posprocesa el .pptx.\n'
        'El orden no se puede cambiar: postprocess_pptx.py arregla metadatos, alt text y decorativas; check_deck.py comprueba eso mismo al final.\n'
        'Después de regenerar hay que volver a subir el .pptx a Drive, convertirlo y sustituir la presentación de Slides: el enlace de la carpeta no cambia, el del archivo sí.\n'
        'Salida esperada del deck de aula: 13 diapositivas, 13 con notas, 119 decorativas marcadas, una sola tipografía y 12 pt de mínimo. Si se añade texto, se revisan las láminas en imagen antes de dar nada por bueno.')

# ---------- 17 · LISTA DE COMPROBACIÓN ----------
s = Slide(d, 'Checklist')
y = head(s, 'CHECKLIST', 'Lista de comprobación final',
         'Siete cosas que deben cumplirse antes de dar la entrega por buena.', 'Amber')
b = cards(s, y, [
    ('La entrega', [
        {'s': 'CardBodyG', 'r': [('1 · La carpeta tiene tres archivos: Slides de 13, Slides de 23 y el PDF.', None)]},
        {'s': 'CardBodyG', 'r': [('2 · Permiso «cualquiera con el enlace → Lector», probado sin sesión.', None)]},
        {'s': 'CardBodyG', 'r': [('3 · La de 13 tiene 13 diapositivas, 16:9 y notas en todas.', None)]},
        {'s': 'CardBodyG', 'r': [('4 · El PDF se descarga sin cuenta.', None)]},
    ]),
    ('El aula', [
        {'s': 'CardBodyG', 'r': [('5 · Ventanas emergentes y vista de presentador probadas en el aula.', None)]},
        {'s': 'CardBodyG', 'r': [('6 · Enlace publicado en Classroom o entregado a quien imparte.', None)]},
        {'s': 'CardBodyG', 'r': [('7 · Nada instalado: ni complementos, ni Drive para escritorio.', None)]},
    ], 'PillTeal'),
], w=14.3, gap=1.2)
callout(s, b + 0.35, 'ok',
        [{'s': 'BodySG', 'r': [('Con esto, quien imparte tiene todo lo que hace falta; ', None),
                               ('el alumnado, un solo enlace.', 'AccentSpanG')]}])
s.footer(PIE, '17')
s.notes('Qué decir: la lista se repasa en un minuto y evita los tres fallos típicos: dejar los .pptx intermedios en la carpeta, dejar el permiso restringido o desactivar la descarga.\n'
        'La descarga sin cuenta se garantiza dejando activo que se pueda descargar, imprimir y copiar en la configuración de uso compartido.\n'
        'La prueba de fuego es abrir el enlace en una ventana privada, sin sesión de Google: se ve la carpeta con sus tres archivos y la presentación se abre.')

# ---------- 18 · DÓNDE ESTÁ CADA COSA ----------
s = Slide(d, 'Enlaces')
y = head(s, 'ENLACES', 'Dónde está cada cosa',
         'Los enlaces vivos del material; los de archivo cambian si se regenera el deck.', 'Amber')
linklist(s, y, [
    [('Carpeta compartida · ', None),
     ('drive.google.com/drive/folders/1OlQdBRh9vNvGv-v44Ag8iVKIRSa0E5v0', 'LinkG',
      'https://drive.google.com/drive/folders/1OlQdBRh9vNvGv-v44Ag8iVKIRSa0E5v0')],
    [('Presentación de 13 láminas · ', None),
     ('docs.google.com/presentation/d/1LsNUPLKbGz88E4Z56mgB2zwJeOpablHo5dVN0BVDLDc', 'LinkG',
      'https://docs.google.com/presentation/d/1LsNUPLKbGz88E4Z56mgB2zwJeOpablHo5dVN0BVDLDc')],
    [('Presentación de 23 láminas · ', None),
     ('docs.google.com/presentation/d/1aK4WT-6OkY_BDSeY7DdjZKfVGqVACqY1IuE5VoVFkC4', 'LinkG',
      'https://docs.google.com/presentation/d/1aK4WT-6OkY_BDSeY7DdjZKfVGqVACqY1IuE5VoVFkC4')],
    [('PDF de proyección · ', None),
     ('drive.google.com/file/d/1XgETU7qdvgO1YTqvJgnFsR9nJ8W4qPg-/view', 'LinkG',
      'https://drive.google.com/file/d/1XgETU7qdvgO1YTqvJgnFsR9nJ8W4qPg-/view')],
    [('Generadores y tema · ', None),
     ('github.com/avworks-formacion/ssce0110/tree/main/MF1443_3/fuentes', 'LinkG',
      'https://github.com/avworks-formacion/ssce0110/tree/main/MF1443_3/fuentes')],
    [('Esta guía · ', None),
     (GUIA_TXT, 'LinkG', GUIA)],
])
s.footer(PIE, '18')
s.notes('Qué decir: si un enlace de archivo deja de funcionar después de regenerar el deck, se debe a que sustituir el archivo cambia su enlace; el enlace de la carpeta no cambia.\n'
        'La guía del formador y el README de fuentes se publican con GitHub Pages: se edita, se hace commit y push, y en un minuto está.')

# ---------- 19 · CIERRE ----------
s = Slide(d, 'Cierre')
dark_bg(s)
chip(s, 2.3, 2.6, 'MF1443_3 · 1.2.2 EL PÁRRAFO', 'BtnTeal')
s.text(2.3, 4.05, 28.6, 4.9,
       [{'s': 'TitleD', 'r': [('Tres archivos, un enlace', None)]}], name='titulo')
s.text(2.3, 9.3, 26.6, 2.6,
       [{'s': 'SubLD', 'r': [('Subir, convertir, compartir, presentar y regenerar: '
                              'todo desde el navegador.', None)]}], name='subtitulo')
chips(s, 2.3, 12.3, [('0 COMPLEMENTOS', 'BtnTeal'), ('13 LÁMINAS · 16:9', 'BtnMagenta'),
                     ('1 ENLACE PARA EL ALUMNADO', 'BtnAmber')])
s.text(2.3, 14.2, 29.2, 1.7,
       [{'s': 'BodySLight', 'r': [('Guía del formador · ', None), (GUIA_TXT, 'LinkDarkG', GUIA)]}],
       name='enlace-guia')
footer_dark(s, 'SSCE0110 · Aj Fonts · CEFI Formación (Almonte) · revisado el 16/12/2026', '19')
s.notes('Cierre: tres archivos en la carpeta (Slides de 13, Slides de 23 y el PDF), un enlace para el alumnado y cero complementos.\n'
        'La guía del formador queda publicada en GitHub Pages; el detalle de la entrega y de las decisiones está en docs/investigacion_presentaciones.md.\n'
        'Si hay que regenerar, se repite la cadena del paso 8 y se sustituye la presentación en Drive.')

d.save(SRC + '.fodp')
d.save_alt(SRC + '.alt.json')
print('Generado %s.fodp (%d láminas) y %s.alt.json' % (SRC, Slide.n, SRC))
