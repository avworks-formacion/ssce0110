#!/usr/bin/env python3
"""Recompone el GIF de la portada sobre fondo blanco.

La ilustración de partida (el editor de Google Slides con tres diapositivas en
bucle) está dibujada sobre un marco azul noche. Ese marco obligaba a que la
portada y el cierre del deck fueran oscuros, cuando las siete láminas del
medio van sobre blanco. Este script recorta la ventana del editor de cada
fotograma —es lo único que se mueve— y la vuelve a montar sobre blanco, con
las etiquetas en tinta: la animación es la misma y la portada pasa a ser
clara. El pastel de la portada lo pone la lámina (`pastel_bg`), no el GIF.

Uso:
    python3 hacer_gif_portada.py

Entrada: presentacion_MF1443_3_sesion_google_slides/portada_editor_fuente.gif
Salida:  presentacion_MF1443_3_sesion_google_slides/portada_animada.gif
"""
import os

from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE, 'presentacion_MF1443_3_sesion_google_slides')
FUENTE = os.path.join(ASSETS, 'portada_editor_fuente.gif')
SALIDA = os.path.join(ASSETS, 'portada_animada.gif')

W, H = 720, 1095
# Geometría del fotograma de partida: la ventana del editor ocupa (60, 150) a
# (660, 902) y tiene 28 px de radio de esquina; el resto es marco.
VENTANA = (60, 150, 660, 902)
RADIO = 28
ESCALA = 2  # se dibuja al doble y se reduce: así las esquinas salen suaves

# El fondo del GIF es blanco, el mismo de la lámina: así el rectángulo de la
# imagen no se nota y la ilustración flota sobre la portada. Las manchas pastel
# las pone la lámina (`pastel_bg` en theme_canva.py), no el GIF: si el GIF
# llevara las suyas, quedarían cortadas por su propio borde.
PASTEL_BG = (255, 255, 255)      # #FFFFFF
GRIS = (90, 88, 114)             # #5A5872
INDIGO = (59, 52, 199)           # #3B34C7
TEAL = (0, 149, 140)             # #00958C
SOMBRA = (226, 231, 246)         # #E2E7F6

FONT_DIR = '/usr/share/fonts/truetype/liberation'


def _font(bold, size):
    fam = 'LiberationSans-Bold.ttf' if bold else 'LiberationSans-Regular.ttf'
    return ImageFont.truetype(os.path.join(FONT_DIR, fam), size)


def _fondo():
    """Capa fija: fondo blanco, sombra de la ventana y etiquetas.

    Todo va en colores planos (sin degradados ni desenfoques) porque el GIF se
    guarda con una paleta compartida y sin tramado: es lo que mantiene el
    archivo en unos cientos de kB en vez de dos megas.
    """
    k = ESCALA
    lienzo = Image.new('RGB', (W * k, H * k), PASTEL_BG)
    d = ImageDraw.Draw(lienzo)

    # Sombra plana de la ventana (12 px hacia abajo).
    d.rounded_rectangle([VENTANA[0] * k, (VENTANA[1] + 12) * k,
                         VENTANA[2] * k, (VENTANA[3] + 12) * k],
                        radius=RADIO * k, fill=SOMBRA)

    # Etiquetas: las de la ilustración original, pero en tinta sobre pastel.
    d.text((60 * k, 44 * k), 'GOOGLE SLIDES', font=_font(True, 30 * k), fill=TEAL)
    d.text((60 * k, 84 * k), 'SESIÓN FORMATIVA · 20–30 MIN',
           font=_font(False, 21 * k), fill=GRIS)
    d.text((60 * k, 956 * k), 'TEXTO · IMAGEN · GRÁFICA',
           font=_font(True, 24 * k), fill=INDIGO)
    d.text((60 * k, 992 * k), 'Una presentación que se mueve',
           font=_font(False, 21 * k), fill=GRIS)
    return lienzo.resize((W, H), Image.LANCZOS)


def _mascara_ventana():
    """Máscara redondeada de la ventana, 1 px por dentro (sin halo oscuro)."""
    k = ESCALA
    w, h = VENTANA[2] - VENTANA[0], VENTANA[3] - VENTANA[1]
    m = Image.new('L', (w * k, h * k), 0)
    ImageDraw.Draw(m).rounded_rectangle(
        [1 * k, 1 * k, (w - 1) * k, (h - 1) * k], radius=(RADIO - 1) * k, fill=255)
    return m.resize((w, h), Image.LANCZOS)


def main():
    origen = Image.open(FUENTE)
    duracion = origen.info.get('duration', 80)
    mascara = _mascara_ventana()
    fondo = _fondo()

    fotogramas = []
    for i in range(origen.n_frames):
        origen.seek(i)
        capa = fondo.copy()
        capa.paste(origen.convert('RGB').crop(VENTANA),
                   (VENTANA[0], VENTANA[1]), mascara)
        fotogramas.append(capa)

    # Paleta compartida por todos los fotogramas y sin tramado: menos colores
    # por fotograma y, sobre todo, zonas planas que el LZW del GIF comprime.
    paleta = fotogramas[0].quantize(colors=128, method=Image.MEDIANCUT,
                                    dither=Image.NONE)
    # MEDIANCUT redondea el blanco a 252 y el marco de la imagen se notaría
    # sobre la lámina: se fija a blanco exacto la entrada más clara.
    cols = paleta.getpalette()
    i = max(range(len(cols) // 3), key=lambda k: sum(cols[3 * k:3 * k + 3]))
    cols[3 * i:3 * i + 3] = [255, 255, 255]
    paleta.putpalette(cols)
    fotogramas = [f.quantize(palette=paleta, dither=Image.NONE) for f in fotogramas]

    fotogramas[0].save(SALIDA, save_all=True, append_images=fotogramas[1:],
                       duration=duracion, loop=0, optimize=True)
    print('Generado %s (%d fotogramas, %d ms cada uno, %.0f kB)'
          % (SALIDA, len(fotogramas), duracion, os.path.getsize(SALIDA) / 1024.0))


if __name__ == '__main__':
    main()
