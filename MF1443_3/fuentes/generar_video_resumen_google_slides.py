#!/usr/bin/env python3
"""Genera el vídeo-resumen de Google Slides (≈10 min, 1920×1080, H.264 + AAC).

Lee el guion de ``guion_video_resumen_google_slides.py`` —fuente única de los
textos, los capítulos y los visuales— y produce, sin ffmpeg (no está en esta
máquina) y sin instalar nada, con GStreamer y Google TTS:

    ../video_resumen_google_slides.mp4         1920×1080, 25 fps, H.264 + AAC
    ../video_resumen_google_slides.srt         subtítulos (mismos textos)
    ../video_resumen_google_slides_poster.jpg  miniatura (lámina 1)

Uso:
    python3 generar_video_resumen_google_slides.py               # todo
    python3 generar_video_resumen_google_slides.py --solo-guion   # solo valida
    python3 generar_video_resumen_google_slides.py --refrescar-voz

Cómo se monta:

  1. Las láminas del deck de la sesión se rasterizan a 1080p con ``pdftoppm``
     y los insertos se componen con PIL: captura real + rótulo + pie, con el
     mismo azul y la misma banda pastel que el deck. Todo se recorta a los
     ``ALTO_UTIL`` px de arriba: abajo queda una franja negra fija de
     ``BANDA_SUB`` px para el subtítulo, así el texto blanco no depende del
     fondo de la lámina.
  2. Cada frase del guion se pide a Google TTS (un mp3 cacheado por texto) y
     se decodifica a WAV con GStreamer. Manda la duración **real** del audio: el
     montaje se cuenta en fotogramas enteros de 25 fps, así audio y vídeo no se
     desincronizan.
  3. La voz se pega en un único WAV maestro; el vídeo se empuja por un
     ``appsrc`` (RGB → videoconvert → I420 → x264enc → mp4mux) con el clip real
     de 34 s incrustado en su capítulo y el subtítulo de la frase quemado en la
     franja negra (modo subtítulos). Un capítulo dura lo que dure su voz.
  4. Se escriben el .srt (con los tiempos reales), el póster, y se comprueba
     la salida con ``gst-discoverer-1.0``.

Carpeta de trabajo (``video_resumen_google_slides/``): láminas, insertos,
fotogramas del clip y caché de voz. Se puede borrar sin perder nada: se
regenera sola y la caché de voz evita volver a pedir lo ya pedido.
"""
import argparse
import hashlib
import math
import os
import subprocess
import sys
import time
import urllib.parse
import urllib.request
import wave

from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

import guion_video_resumen_google_slides as guion  # noqa: E402

TRABAJO = os.path.join(BASE, 'video_resumen_google_slides')
SALIDA_MP4 = os.path.join(guion.RAIZ, 'video_resumen_google_slides.mp4')
SALIDA_SRT = os.path.join(guion.RAIZ, 'video_resumen_google_slides.srt')
SALIDA_POSTER = os.path.join(guion.RAIZ,
                             'video_resumen_google_slides_poster.jpg')

W, H, FPS = 1920, 1080, 25          # 16:9 a 1080p
RATE = 48000                        # Hz de la voz maestra
SPF = RATE // FPS                   # muestras por fotograma (1920)

# Paleta y tipografía del deck de la sesión
AZUL = (29, 78, 216)
PASTEL = (232, 238, 255)
TINTA = (17, 24, 39)
GRIS = (71, 85, 105)
BORDE = (203, 213, 225)
ROJO = (217, 48, 37)
NEGRO = (0, 0, 0)
F_BOLD = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
F_REG = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
MARGEN = 115

# Franja de subtítulos incrustados (estilo subtítulo: fondo negro, texto
# blanco). Ocupa los BANDA_SUB px de abajo y queda siempre libre: las láminas,
# los insertos y el clip se componen en los ALTO_UTIL px de arriba, así el
# texto se lee sobre negro y no depende de lo que haya en la lámina.
BANDA_SUB = 120
ALTO_UTIL = H - BANDA_SUB
CAJA_Y = 226                    # hueco de imagen en los marcos de insertos
CAJA_ALTO = 566
PIE_Y = 822                     # banda pastel del pie en esos marcos

TTS = 'https://translate.google.com/translate_tts'
UA = ('Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) '
      'Chrome/120.0 Safari/537.36')


def mmss(seg):
    seg = int(round(seg))
    return '%d:%02d' % (seg // 60, seg % 60)


def _uri(ruta):
    return 'file://' + urllib.parse.quote(os.path.abspath(ruta))


def _fuente(ruta, tam):
    return ImageFont.truetype(ruta, tam)


def _carpeta(*partes):
    ruta = os.path.join(TRABAJO, *partes)
    os.makedirs(ruta, exist_ok=True)
    return ruta


# ---------------------------------------------------------------- imágenes --

def pintar_banda(im):
    """Pinta la franja de subtítulos: negro de punta a punta y filete azul."""
    d = ImageDraw.Draw(im)
    d.rectangle([0, ALTO_UTIL, W, H], fill=NEGRO)
    d.rectangle([0, ALTO_UTIL, W, ALTO_UTIL + 6], fill=AZUL)
    return im


def preparar_laminas():
    """Rasteriza las 9 láminas del deck a 1920×1080 y devuelve sus rutas.

    Cada lámina se recorta a la zona útil (``ALTO_UTIL``): se va el pie y el
    folio del deck, que ya repite el vídeo, y se le añade la franja negra de
    subtítulos. La portada sin recortar se guarda aparte para el póster.
    """
    carpeta = _carpeta('laminas')
    for f in os.listdir(carpeta):
        os.remove(os.path.join(carpeta, f))
    subprocess.run(['pdftoppm', '-r', '144', '-png',
                    '-scale-to-x', str(W), '-scale-to-y', str(H),
                    guion.DECK_PDF, os.path.join(carpeta, 'l')], check=True)
    rutas = {}
    for n in range(1, 10):
        ruta = os.path.join(carpeta, 'l-%d.png' % n)
        if not os.path.isfile(ruta):
            raise SystemExit('no se ha rasterizado la lámina %d: %s'
                             % (n, ruta))
        with Image.open(ruta) as im:
            if im.size != (W, H):
                raise SystemExit('la lámina %d mide %s y se esperaba %s'
                                 % (n, im.size, (W, H)))
            limpia = im.convert('RGB')
        if n == 1:
            limpia.save(os.path.join(carpeta, 'portada.png'))
        lienzo = Image.new('RGB', (W, H), NEGRO)
        lienzo.paste(limpia.crop((0, 0, W, ALTO_UTIL)), (0, 0))
        pintar_banda(lienzo).save(ruta)
        rutas[n] = ruta
    return rutas


def marco(etiqueta, titulo, pie, folio, caja=None):
    """Lienzo 1080p con chip, título, hueco de imagen, pie y franja de subtítulos.

    Devuelve ``(imagen, caja)``; ``caja`` es (x, y, ancho, alto) del hueco
    donde va la captura o el clip (por defecto, la banda completa bajo el
    título). Los ``ALTO_UTIL`` px de arriba llevan el contenido y los de abajo
    quedan negros para el subtítulo incrustado.
    """
    im = Image.new('RGB', (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 14], fill=AZUL)
    f_chip = _fuente(F_BOLD, 26)
    ancho_chip = int(d.textlength(etiqueta, font=f_chip)) + 36
    d.rectangle([MARGEN, 74, MARGEN + ancho_chip, 124], fill=AZUL)
    d.text((MARGEN + 18, 84), etiqueta, font=f_chip, fill=(255, 255, 255))
    d.text((MARGEN, 146), titulo, font=_fuente(F_BOLD, 52), fill=TINTA)

    if caja is None:
        caja = (MARGEN, CAJA_Y, W - 2 * MARGEN, CAJA_ALTO)
    d.rectangle([caja[0], caja[1], caja[0] + caja[2], caja[1] + caja[3]],
                outline=BORDE, width=2)

    y0 = PIE_Y
    d.rectangle([MARGEN, y0, W - MARGEN, y0 + 60], fill=PASTEL)
    d.rectangle([MARGEN, y0, MARGEN + 8, y0 + 60], fill=AZUL)
    ancho = W - 2 * MARGEN - 60
    tam = 26
    while tam > 18:
        f_pie = _fuente(F_REG, tam)
        if d.textlength(pie, font=f_pie) <= ancho:
            break
        tam -= 1
    d.text((MARGEN + 24, y0 + 30 - tam * 0.62), pie, font=f_pie, fill=TINTA)

    f_foot = _fuente(F_REG, 22)
    d.text((MARGEN, 900), 'MF1443_3 · Vídeo-resumen · Google Slides',
           font=f_foot, fill=GRIS)
    texto = '%d / %d' % folio
    d.text((W - MARGEN - d.textlength(texto, font=f_foot), 900), texto,
           font=f_foot, fill=GRIS)
    pintar_banda(im)
    return im, caja


def encajar(im, foto, caja, nitidez=True):
    """Pega ``foto`` centrada en ``caja`` y devuelve la transformación."""
    k = min(caja[2] / foto.width, caja[3] / foto.height)
    w, h = int(round(foto.width * k)), int(round(foto.height * k))
    foto = foto.resize((w, h), Image.LANCZOS)
    if nitidez and k > 1.05:
        foto = foto.filter(ImageFilter.UnsharpMask(radius=2, percent=110,
                                                   threshold=2))
    x = caja[0] + (caja[2] - w) // 2
    y = caja[1] + (caja[3] - h) // 2
    im.paste(foto, (x, y))
    return k, x, y


def preparar_inserto(clave, n, total):
    """Compone el inserto de una captura real y devuelve la ruta del PNG."""
    ficha = guion.inserto(clave)
    with Image.open(ficha['ruta']) as original:
        foto = original.convert('RGB')
    caja_orig = ficha['recorte']
    if caja_orig:
        foto = foto.crop(caja_orig)
    # el marco se ajusta al alto real de la captura, centrado en la banda
    k = min((W - 2 * MARGEN) / foto.width, CAJA_ALTO / foto.height)
    alto = int(round(foto.height * k))
    caja = (MARGEN, CAJA_Y + (CAJA_ALTO - alto) // 2, W - 2 * MARGEN, alto)
    im, caja = marco(ficha['etiqueta'], ficha['titulo'], ficha['pie'],
                     (n, total), caja)
    k, x, y = encajar(im, foto, caja)
    if ficha['marca']:
        r0 = caja_orig or (0, 0)
        m = ficha['marca']
        d = ImageDraw.Draw(im)
        d.rounded_rectangle(
            [x + int((m[0] - r0[0]) * k) - 8, y + int((m[1] - r0[1]) * k) - 8,
             x + int((m[2] - r0[0]) * k) + 8, y + int((m[3] - r0[1]) * k) + 8],
            radius=22, outline=ROJO, width=9)
    ruta = os.path.join(_carpeta('insertos'), clave + '.png')
    im.save(ruta)
    return ruta


def preparar_clip(n, total):
    """Extrae el clip real a JPEG a 25 fps y devuelve (marco, fotogramas).

    El marco es el lienzo fijo (rótulo y pie); los fotogramas se pegan en su
    hueco al codificar, para no tener 857 imágenes de 1080p en memoria.
    """
    carpeta = _carpeta('clip')
    for f in os.listdir(carpeta):
        os.remove(os.path.join(carpeta, f))
    orden = ['gst-launch-1.0', '-q', 'uridecodebin', 'uri=' + _uri(guion.CLIP),
             '!', 'videoconvert', '!', 'videorate', '!',
             'video/x-raw,framerate=%d/1' % FPS, '!', 'jpegenc', 'quality=88',
             '!', 'multifilesink', 'location=' + os.path.join(carpeta, 'c%05d.jpg')]
    subprocess.run(orden, check=True)
    fotogramas = [os.path.join(carpeta, f) for f in sorted(os.listdir(carpeta))
                  if f.endswith('.jpg')]
    if not fotogramas:
        raise SystemExit('no se ha podido extraer el clip: %s' % guion.CLIP)
    plantilla, caja = marco(
        'EJEMPLO REAL · 34 s', 'Abrir Drive y crear una presentación',
        'Drive, Nuevo, Google Slides y el nombre arriba a la izquierda: tres o '
        'cuatro clics.', (n, total))
    return (plantilla, caja), fotogramas


def fotograma_clip(marco_clip, ruta, banda=None):
    """Compone un fotograma del clip dentro de su marco y lo devuelve en RGB.

    ``banda`` es la franja de subtítulo del cue activo (o ``None`` si calla):
    se pega tal cual en la franja negra inferior.
    """
    plantilla, caja = marco_clip
    im = plantilla.copy()
    with Image.open(ruta) as f:
        encajar(im, f.convert('RGB'), caja, nitidez=False)
    if banda is not None:
        im.paste(banda, (0, ALTO_UTIL))
    return im.tobytes()


# -------------------------------------------------------------------- voz --

def _tts(texto):
    """Pide una frase a Google TTS y devuelve el mp3 (con reintentos)."""
    params = {'ie': 'UTF-8', 'q': texto, 'tl': 'es', 'client': 'tw-ob',
              'ttsspeed': '1', 'total': '1', 'idx': '0',
              'textlen': str(len(texto))}
    url = TTS + '?' + urllib.parse.urlencode(params)
    peticion = urllib.request.Request(url, headers={'User-Agent': UA})
    ultimo = None
    for intento in range(4):
        try:
            with urllib.request.urlopen(peticion, timeout=30) as r:
                datos = r.read()
            if len(datos) < 1000 or not (datos[:3] == b'ID3'
                                         or datos[0] == 0xFF):
                raise ValueError('respuesta que no es mp3 (%d bytes)'
                                 % len(datos))
            return datos
        except Exception as exc:                # red, 429, timeout…
            ultimo = exc
            time.sleep(1.5 * (intento + 1))
    raise SystemExit('Google TTS no responde para %r: %s'
                     % (texto[:40], ultimo))


def voz_wav(texto, refrescar=False):
    """WAV 48 kHz mono de una frase; lo pide a Google TTS si no está en caché."""
    clave = hashlib.sha1(texto.encode('utf-8')).hexdigest()[:16]
    carpeta = _carpeta('voz')
    mp3 = os.path.join(carpeta, clave + '.mp3')
    wav = os.path.join(carpeta, clave + '.wav')
    if not refrescar and os.path.isfile(wav) and os.path.getsize(wav) > 1000:
        return wav
    if refrescar or not (os.path.isfile(mp3) and os.path.getsize(mp3) > 1000):
        with open(mp3, 'wb') as f:
            f.write(_tts(texto))
        time.sleep(0.35)                        # cortesía con el endpoint
    subprocess.run(['gst-launch-1.0', '-q',
                    'filesrc', 'location=' + mp3, '!', 'mpegaudioparse', '!',
                    'mpg123audiodec', '!', 'audioconvert', '!',
                    'audioresample', '!',
                    'audio/x-raw,format=S16LE,channels=1,rate=%d' % RATE, '!',
                    'wavenc', '!', 'filesink', 'location=' + wav], check=True)
    return wav


def _muestras(wav):
    """PCM de un WAV de la caché, comprobando que es 48 kHz mono 16 bits."""
    with wave.open(wav, 'rb') as w:
        if (w.getframerate() != RATE or w.getnchannels() != 1
                or w.getsampwidth() != 2):
            raise SystemExit('el WAV no es 48 kHz mono 16 bits: %s' % wav)
        return w.readframes(w.getnframes())


def construir_audio(refrescar=False, clip_frames=0, log=print):
    """Pega la voz en un WAV maestro y devuelve (wav, subtítulos, tramos).

    Todo se cuenta en fotogramas enteros de 25 fps: la voz de una frase ocupa
    los fotogramas que hagan falta y el resto se rellena de silencio, de modo
    que el vídeo —que empuja exactamente esos fotogramas— y el audio van
    clavados. El capítulo del clip se rellena hasta ``clip_frames``.
    """
    maestro = os.path.join(TRABAJO, 'voz_maestra.wav')
    cues, tramos, f = [], [], 0
    with wave.open(maestro, 'wb') as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(RATE)
        for tr in guion.TRAMOS:
            ini = f
            frases = tr['voz']
            for i, frase in enumerate(frases, 1):
                datos = b''.join(_muestras(voz_wav(t, refrescar))
                                 for t in guion.trocear(frase))
                dur_voz = len(datos) / 2.0 / RATE
                n = int(math.ceil((dur_voz + guion.PAUSA_S) * FPS))
                out.writeframes(datos + b'\x00\x00' * (n * SPF - len(datos) // 2))
                cues.append({'ini': f / FPS,
                             'fin': (f + n) / FPS - guion.PAUSA_S,
                             'ini_f': f, 'fin_f': f + n,
                             'texto': frase})
                f += n
                log('  %s  cap. %2d · frase %d/%d · %4.1f s · %s'
                    % (mmss(f / FPS), tr['n'], i, len(frases), dur_voz,
                       frase[:56]))
            n = int(round(guion.PAUSA_TRAMO_S * FPS))
            out.writeframes(b'\x00\x00' * (n * SPF))
            f += n
            if (tr['visual'][0] == 'clip' and clip_frames
                    and f - ini < clip_frames):
                n = clip_frames - (f - ini)
                out.writeframes(b'\x00\x00' * (n * SPF))
                f += n
            tramos.append({'n': tr['n'], 'clave': tr['clave'],
                           'visual': tr['visual'], 'ini': ini, 'fin': f})
    return maestro, cues, tramos


# --------------------------------------------------------------- subtítulos --

def _lineas_px(texto, fuente, ancho_max, medir):
    """Parte ``texto`` en 1 o 2 líneas de como mucho ``ancho_max`` píxeles.

    Con dos líneas busca el corte más equilibrado; si nada cabe, ``None``.
    """
    if medir(texto, fuente) <= ancho_max:
        return [texto]
    palabras = texto.split()
    mejor = None
    for i in range(1, len(palabras)):
        a, b = ' '.join(palabras[:i]), ' '.join(palabras[i:])
        wa, wb = medir(a, fuente), medir(b, fuente)
        if wa <= ancho_max and wb <= ancho_max:
            tope = max(wa, wb)
            if mejor is None or tope < mejor[0]:
                mejor = (tope, [a, b])
    return mejor[1] if mejor else None


def banda_subtitulo(texto):
    """Franja de subtítulo incrustado: fondo negro y texto blanco centrado.

    Es el «modo subtítulos» del vídeo: la banda ocupa los ``BANDA_SUB`` px de
    abajo, con su filete azul, y el texto se ajusta solo (una o dos líneas
    equilibradas; si no cabe, se baja el cuerpo). Devuelve una imagen
    ``W×BANDA_SUB`` lista para pegar en ``y = ALTO_UTIL``.
    """
    banda = Image.new('RGB', (W, BANDA_SUB), NEGRO)
    d = ImageDraw.Draw(banda)
    d.rectangle([0, 0, W, 6], fill=AZUL)

    def medir(t, fuente):
        return d.textlength(t, font=fuente)

    limpio = ' '.join(texto.split())
    lineas, fuente, tam = None, None, 24
    for tam in (46, 44, 42, 40, 38, 36, 34, 32, 30, 28):
        fuente = _fuente(F_BOLD, tam)
        lineas = _lineas_px(limpio, fuente, W - 2 * 140, medir)
        if lineas:
            break
    if not lineas:                          # no debería pasar: una línea
        lineas, tam = [limpio], 24
        fuente = _fuente(F_BOLD, tam)
    alto_linea = int(round(tam * 1.22))
    y = 6 + (BANDA_SUB - 6 - alto_linea * len(lineas)) // 2
    for i, linea in enumerate(lineas):
        w = d.textlength(linea, font=fuente)
        d.text(((W - w) / 2, y + i * alto_linea), linea, font=fuente,
               fill=(255, 255, 255))
    return banda


def _subtramos(ini, fin, bandas):
    """Parte ``[ini, fin)`` en tramos ``(a, b, banda)`` según el cue activo."""
    salida, k = [], ini
    while k < fin:
        banda, b = None, fin
        for a, e, ba in bandas:
            if a <= k < e:
                banda, b = ba, min(fin, e)
                break
        else:
            for a, _e, _ba in bandas:
                if a > k:
                    b = min(fin, a)
                    break
        salida.append((k, b, banda))
        k = b
    return salida


def _lineas(texto, ancho=64):
    """Parte un subtítulo en líneas de como mucho ``ancho`` caracteres."""
    lineas, actual = [], ''
    for p in texto.split():
        if not actual or len(actual) + len(p) + 1 <= ancho:
            actual = (actual + ' ' + p).strip()
        else:
            lineas.append(actual)
            actual = p
    if actual:
        lineas.append(actual)
    return lineas


def _srt_tiempo(seg):
    ms = int(round(seg * 1000))
    return '%02d:%02d:%02d,%03d' % (ms // 3600000, ms // 60000 % 60,
                                    ms // 1000 % 60, ms % 1000)


def escribir_srt(cues, ruta):
    """Escribe el .srt a partir de los tiempos reales del audio."""
    bloques = []
    for i, c in enumerate(cues, 1):
        bloques.append('%d\n%s --> %s\n%s\n'
                       % (i, _srt_tiempo(max(c['ini'], 0)),
                          _srt_tiempo(c['fin']),
                          '\n'.join(_lineas(c['texto']))))
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write('\n'.join(bloques))
    return len(cues)


# ------------------------------------------------------------- montaje mp4 --

def codificar(tramos, laminas, insertos, marco_clip, fotogramas_clip,
              maestro, salida, cues=None, log=print):
    """Codifica el mp4 empujando los fotogramas por ``appsrc`` (patrón pull).

    Un solo pipeline: appsrc(RGB 1080p25) → videoconvert → I420 → x264enc →
    mp4mux, con el WAV maestro (wavparse → AAC) entrando por el otro mux. Los
    tramos fijos reutilizan los mismos bytes; el del clip compone su fotograma
    al vuelo. El subtítulo de cada frase se incrusta en la franja negra de
    abajo, así que cada tramo se parte por cues.

    El empuje va por la señal ``need-data``: solo se entrega un fotograma
    cuando el pipeline lo pide, y la cola de ``appsrc`` está topada a
    ``max-bytes``. Sin eso (push a ciegas, ``block=false`` por defecto) la
    cola crece más rápido de lo que ``x264enc`` consume y el proceso acaba en
    el OOM killer tras varios GB.
    """
    import gi
    gi.require_version('Gst', '1.0')
    from gi.repository import GLib, Gst
    Gst.init(None)

    cola = 4 * W * H * 3                    # bytes: 4 fotogramas, como mucho
    desc = (
        'appsrc name=src format=time is-live=false block=true max-bytes=%d '
        'caps=video/x-raw,format=RGB,width=%d,height=%d,framerate=%d/1 ! '
        'videoconvert ! video/x-raw,format=I420 ! '
        'x264enc tune=stillimage speed-preset=veryfast '
        'quantizer=20 key-int-max=%d ! '
        'mp4mux name=mux faststart=true ! filesink location=%s '
        'filesrc location=%s ! wavparse ! audioconvert ! audioresample ! '
        'audio/x-raw,rate=48000,channels=2 ! avenc_aac bitrate=128000 ! mux.'
        % (cola, W, H, FPS, FPS * 2, salida, maestro))
    pipe = Gst.parse_launch(desc)
    appsrc = pipe.get_by_name('src')
    bus = pipe.get_bus()

    # Una franja por frase; el texto se queda en pantalla hasta que empieza el
    # siguiente cue (sin parpadeo en las pausas) y calla en los cambios de
    # capítulo. Son 53 imágenes de 1920×120 (≈0,7 MB cada una).
    bandas = []
    for i, c in enumerate(cues or []):
        fin = cues[i + 1]['ini_f'] if i + 1 < len(cues) else c['fin_f']
        bandas.append((c['ini_f'], fin, banda_subtitulo(c['texto'])))

    cache = {}

    def datos_fijos(ruta, banda):
        """Bytes RGB de la lámina/inserto con su subtítulo; solo la última."""
        clave = (ruta, id(banda))
        if clave not in cache:
            cache.clear()
            with Image.open(ruta) as im:
                lienzo = im.convert('RGB')
            if banda is not None:
                lienzo.paste(banda, (0, ALTO_UTIL))
            cache[clave] = lienzo.tobytes()
        return cache[clave]

    def fotogramas():
        """Iterador perezoso: un fotograma RGB por paso, nada acumulado."""
        for tr in tramos:
            ini, fin = tr['ini'], tr['fin']
            v = tr['visual']
            if v[0] == 'clip':
                for a, b, banda in _subtramos(ini, fin, bandas):
                    for k in range(a - ini, b - ini):
                        ruta = fotogramas_clip[min(k, len(fotogramas_clip) - 1)]
                        yield fotograma_clip(marco_clip, ruta, banda)
            else:
                ruta = laminas[v[1]] if v[0] == 'lamina' else insertos[v[1]]
                for a, b, banda in _subtramos(ini, fin, bandas):
                    datos = datos_fijos(ruta, banda)
                    for _ in range(b - a):
                        yield datos

    fines, i = {}, 0
    for tr in tramos:
        i += tr['fin'] - tr['ini']
        fines[i] = tr
    total = i

    it = fotogramas()
    hechos = {'i': 0, 't0': time.time()}
    error = {'msg': None}
    loop = GLib.MainLoop()

    def on_need_data(src, _largo):
        try:
            datos = next(it)
        except StopIteration:
            src.emit('end-of-stream')
            return
        k = hechos['i']
        buf = Gst.Buffer.new_allocate(None, len(datos), None)
        buf.fill(0, datos)
        buf.pts = int(k * Gst.SECOND / FPS)
        buf.duration = int(Gst.SECOND / FPS)
        hechos['i'] = k + 1
        if src.emit('push-buffer', buf) != Gst.FlowReturn.OK:
            error['msg'] = 'appsrc no acepta el fotograma %d' % k
            loop.quit()
            return
        tr = fines.get(k + 1)
        if tr is not None:
            log('  %s  ·  fotogramas %d/%d  ·  cap. %2d  ·  %s'
                % (mmss((k + 1) / FPS), k + 1, total, tr['n'], tr['clave']))

    def on_message(_bus, msg):
        if msg.type == Gst.MessageType.EOS:
            loop.quit()
        elif msg.type == Gst.MessageType.ERROR:
            error['msg'] = 'GStreamer no termina el mp4: %s' % (msg.parse_error(),)
            loop.quit()

    appsrc.connect('need-data', on_need_data)
    bus.add_signal_watch()
    bus.connect('message', on_message)
    pipe.set_state(Gst.State.PLAYING)
    loop.run()
    pipe.set_state(Gst.State.NULL)
    bus.remove_signal_watch()
    if error['msg']:
        raise SystemExit(error['msg'])
    if hechos['i'] != total:
        raise SystemExit('se han empujado %d de %d fotogramas'
                         % (hechos['i'], total))
    return hechos['i'], time.time() - hechos['t0']


def _seg_de_dur(texto):
    """«0:10:02.500000000» → 602.5 segundos."""
    partes = texto.split(':')
    seg = 0.0
    for p in partes:
        seg = seg * 60 + float(p)
    return seg


def verificar(salida, esperado_s, log=print):
    """Comprueba el mp4 con gst-discoverer: duración, tamaño y streams."""
    r = subprocess.run(['gst-discoverer-1.0', salida],
                       capture_output=True, text=True)
    texto = r.stdout + r.stderr
    lineas = [x.strip() for x in texto.splitlines()]
    dur = next((x.split(':', 1)[1].strip() for x in lineas
                if x.startswith('Duration')), '')
    if not dur:
        raise SystemExit('gst-discoverer no da duración de %s:\n%s'
                         % (salida, texto[-800:]))
    seg = _seg_de_dur(dur)
    errores = []
    if abs(seg - esperado_s) > 1.0:
        errores.append('dura %.1f s y se esperaban %.1f s' % (seg, esperado_s))
    for aguja in ('H.264', 'AAC', 'Width: %d' % W, 'Height: %d' % H):
        if aguja not in texto:
            errores.append('no aparece «%s» en la salida de gst-discoverer'
                           % aguja)
    if '4:4:4' in texto:
        errores.append('el H.264 sale en 4:4:4 (High 4:4:4 Profile), que no '
                       'tragan todos los reproductores: falta el I420 antes '
                       'de x264enc')
    tam = os.path.getsize(salida)
    if tam < 1024 * 1024:
        errores.append('el mp4 pesa solo %d bytes' % tam)
    if errores:
        raise SystemExit('verificación del vídeo: ' + '; '.join(errores))
    log('  %s · %.1f s · %d fotogramas · %.1f MB · H.264 %d×%d + AAC'
        % (os.path.basename(salida), seg, int(round(seg * FPS)),
           tam / 1e6, W, H))
    return {'seg': seg, 'bytes': tam}


# -------------------------------------------------------------------- main --

def main():
    ap = argparse.ArgumentParser(
        description='Genera el vídeo-resumen de Google Slides (≈10 min).')
    ap.add_argument('--solo-guion', action='store_true',
                    help='valida el guion y sale, sin generar nada')
    ap.add_argument('--refrescar-voz', action='store_true',
                    help='vuelve a pedir toda la voz a Google TTS')
    args = ap.parse_args()

    if args.solo_guion:
        guion.check(verbose=True)
        return 0

    filas = guion.check()           # puerta: si el guion no cuadra, no se sigue
    os.makedirs(TRABAJO, exist_ok=True)
    total_tramos = len(guion.TRAMOS)

    print('1/5 · láminas del deck a 1080p')
    laminas = preparar_laminas()
    print('2/5 · insertos y clip real')
    insertos, marco_clip, fotogramas = {}, None, []
    for tr in guion.TRAMOS:
        v = tr['visual']
        if v[0] == 'inserto' and v[1] not in insertos:
            insertos[v[1]] = preparar_inserto(v[1], tr['n'], total_tramos)
        elif v[0] == 'clip' and not fotogramas:
            marco_clip, fotogramas = preparar_clip(tr['n'], total_tramos)
    print('   %d insertos · clip de %d fotogramas (%.1f s)'
          % (len(insertos), len(fotogramas), len(fotogramas) / FPS))

    print('3/5 · voz de Google TTS y línea de tiempo real')
    maestro, cues, tramos = construir_audio(args.refrescar_voz,
                                            len(fotogramas))
    total_f = sum(t['fin'] - t['ini'] for t in tramos)
    print('   %d frases · %s · %d fotogramas a %d fps'
          % (len(cues), mmss(total_f / FPS), total_f, FPS))
    for t, f in zip(tramos, filas):
        print('   cap. %2d  %s–%s  (%s)  %s'
              % (t['n'], mmss(t['ini'] / FPS), mmss(t['fin'] / FPS),
                 mmss((t['fin'] - t['ini']) / FPS), f['titulo']))

    print('4/5 · codificando el mp4 (H.264 + AAC, subtítulos incrustados)')
    n, seg = codificar(tramos, laminas, insertos, marco_clip, fotogramas,
                       maestro, SALIDA_MP4, cues)
    print('   %d fotogramas en %.0f s' % (n, seg))

    print('5/5 · subtítulos, póster y verificación')
    ncues = escribir_srt(cues, SALIDA_SRT)
    portada = os.path.join(_carpeta('laminas'), 'portada.png')
    with Image.open(portada) as im:
        im.resize((1280, 720), Image.LANCZOS).save(SALIDA_POSTER, quality=88)
    info = verificar(SALIDA_MP4, total_f / FPS)

    print('\nlisto:')
    print('  %s  (%.1f MB, %s)'
          % (SALIDA_MP4, info['bytes'] / 1e6, mmss(info['seg'])))
    print('  %s  (%d subtítulos)' % (SALIDA_SRT, ncues))
    print('  %s' % SALIDA_POSTER)
    return 0


if __name__ == '__main__':
    sys.exit(main())
