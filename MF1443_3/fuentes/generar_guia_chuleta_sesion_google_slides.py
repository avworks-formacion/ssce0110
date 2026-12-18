#!/usr/bin/env python3
"""Genera la guía-chuleta de la sesión de Google Slides (HTML + PDF).

Lee el guion y los relojes de ``guion_sesion_google_slides.py`` —la misma
fuente que usan las notas del orador del deck— y escribe:

  · ``../guia_chuleta_sesion_google_slides.html``  (A4 vertical, para pantalla)
  · ``../guia_chuleta_sesion_google_slides.pdf``   (con wkhtmltopdf, si está)

La página 1 es la tabla maestra de relojes (versión completa de 30:00 y versión
exprés de 20:00) con lo que hay que saber de la sincronía con el deck; las nueve
siguientes son una por lámina: qué se ve, guion literal, hitos, qué hacer en
pantalla, qué recortar y frase-puente.

Antes de escribir nada se ejecuta ``G.check()``: si los relojes no suman o algún
guion no cabe en su tramo, no se genera ni el HTML.

Uso:
    python3 generar_guia_chuleta_sesion_google_slides.py            # HTML + PDF
    python3 generar_guia_chuleta_sesion_google_slides.py --sin-pdf  # solo HTML
"""
import html
import os
import shutil
import subprocess
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

import guion_sesion_google_slides as G  # noqa: E402

SALIDA = os.path.abspath(os.path.join(BASE, '..', 'guia_chuleta_sesion_google_slides'))
HTML = SALIDA + '.html'
PDF = SALIDA + '.pdf'
AUTOR = 'Amelia, Antonio Jesús, Jacob y María Gallego'
FECHA = '16/12/2026'

ESTILO = """
* { box-sizing: border-box; }
body { margin: 0; font-family: "Liberation Sans", Arial, sans-serif;
       font-size: 11.4pt; line-height: 1.4; color: #1a2332; }
.hoja { page-break-after: always; }
.hoja.ultima { page-break-after: auto; }
.tag { display: inline-block; background: #eff6ff; color: #1d4ed8; font-size: 8.6pt;
       font-weight: 700; letter-spacing: .4px; text-transform: uppercase;
       padding: 2px 9px; border-radius: 99px; margin: 0 0 6px; }
h1 { font-size: 25pt; line-height: 1.08; margin: 0 0 5px; }
.lead { font-size: 12.6pt; color: #5a6676; margin: 0 0 8px; }
ul.meta { list-style: none; margin: 0; padding: 0; }
ul.meta li { display: inline-block; font-size: 8.6pt; color: #5a6676;
             border: 1px solid #dfe5ec; background: #f6f8fb; border-radius: 99px;
             padding: 2px 8px; margin: 0 4px 4px 0; }
h2 { font-size: 15.5pt; line-height: 1.14; margin: 0 0 2px; }
h3 { font-size: 9.6pt; letter-spacing: .5px; text-transform: uppercase;
     color: #1d4ed8; margin: 11px 0 4px; }
p { margin: 0 0 5px; }
ol, ul { margin: 3px 0 5px; padding-left: 17px; }
li { margin-bottom: 3px; }
table { border-collapse: collapse; width: 100%; }
table.relojes th, table.relojes td { border: 1px solid #dfe5ec; padding: 4px 6px;
       font-size: 10pt; text-align: left; vertical-align: middle; }
table.relojes th { background: #f6f8fb; font-size: 9.4pt; font-weight: 700; }
table.relojes td.n { text-align: center; font-weight: 700; color: #1d4ed8; width: 7mm; }
table.relojes td.c { text-align: center; white-space: nowrap; }
table.relojes td.tit { font-weight: 700; }
table.pasos td { border: 0; padding: 2px 0; vertical-align: top; font-size: 11.2pt; }
table.pasos td.pn { width: 8mm; font-size: 12pt; font-weight: 700; color: #1d4ed8; }
table.cabt td { border: 0; padding: 0; vertical-align: middle; }
table.cabt td.num { width: 20mm; font-size: 33pt; font-weight: 700; color: #1d4ed8;
                    line-height: 1; }
table.cabt td.rel { text-align: right; width: 64mm; white-space: nowrap;
                    font-size: 9pt; color: #5a6676; }
table.cabt td.rel b { display: block; font-size: 18pt; color: #1a2332; }
table.cabt td.rel .exp { display: block; margin-top: 3px; }
.sub { font-size: 9.2pt; color: #5a6676; margin: 0; }
.ves { background: #f6f8fb; border-left: 4px solid #94a3b8; padding: 5px 9px;
       font-size: 10pt; color: #334155; margin: 7px 0 0; }
.ves b { color: #1d4ed8; }
.uso { font-size: 9.4pt; color: #5a6676; margin: 6px 0 3px; }
.bar { background: #e8eef7; border-radius: 99px; height: 6px; margin: 0 0 3px; }
.bar span { display: block; height: 6px; border-radius: 99px; background: #1d4ed8; }
p.di { font-size: 12.6pt; line-height: 1.42; margin: 0 0 6px; }
p.cue { background: #fffbeb; border-left: 4px solid #b45309; color: #7c2d12;
        font-size: 10.2pt; font-weight: 700; padding: 4px 9px; margin: 6px 0; }
table.hitos td { border-bottom: 1px solid #eef2f7; padding: 3px 5px; font-size: 10.4pt;
                 vertical-align: top; }
table.hitos td.t { width: 14mm; font-weight: 700; color: #1d4ed8; white-space: nowrap; }
.dos { display: table; width: 100%; }
.dos .caja { display: table-cell; width: 50%; vertical-align: top; padding: 9px 11px; }
.dos .caja:last-child { padding-right: 11px; }
.caja { border: 1px solid #dfe5ec; border-radius: 8px; }
.caja h3 { margin-top: 0; }
.rec { border-top: 1px solid #dfe5ec; border-bottom: 1px solid #dfe5ec;
       font-size: 10.4pt; padding: 5px 0; margin: 9px 0 7px; }
.rec b { color: #b45309; }
.sig { background: #eff6ff; border: 1px solid #cfe0ff; border-radius: 6px;
       font-size: 11.4pt; padding: 6px 9px; margin: 0; }
.sig b { color: #1d4ed8; }
.pie { font-size: 8.6pt; color: #8a95a5; margin-top: 8px;
       border-top: 1px solid #eef2f7; padding-top: 4px; }
"""


def e(texto):
    """Escapa para HTML dejando la puntuación española tal cual."""
    return html.escape(texto, quote=False)


def pct(parte, todo):
    return max(0, min(100, int(round(100.0 * parte / todo)))) if todo else 0


def fila_indice(l, f, fc):
    """Una fila de la tabla maestra: los dos relojes, uno al lado del otro."""
    palabra = 'palabra' if G.palabras(l) == 1 else 'palabras'
    return (
        '<tr>'
        '<td class="n">%d</td>'
        '<td class="tit">%s</td>'
        '<td class="c">%s–%s</td>'
        '<td class="c">%s</td>'
        '<td class="c">%d %s · %s</td>'
        '<td class="c">%s–%s</td>'
        '<td class="c">%s</td>'
        '</tr>'
    ) % (l['n'], e(l['titulo'].split(' · ')[-1] if l['n'] in (1, 9) else l['titulo']),
         G.mmss(f['inicio']), G.mmss(f['fin']), G.mmss(f['dur']),
         G.palabras(l), palabra, G.mmss(G.habla_s(l)),
         G.mmss(fc['inicio']), G.mmss(fc['fin']), G.mmss(fc['dur']))


def hoja_indice():
    """Página 1: qué es la chuleta, cómo se usa y la tabla maestra de relojes."""
    completa = G.cronologia(False)
    corta = G.cronologia(True)
    filas = '\n'.join(fila_indice(l, f, fc)
                      for l, f, fc in zip(G.LAMINAS, completa, corta))
    total_pal = sum(G.palabras(l) for l in G.LAMINAS)
    total_voz = sum(G.habla_s(l) for l in G.LAMINAS)

    control = ' · '.join('%s lámina %d' % (G.mmss(f['inicio']), f['n'])
                         for f in completa[2:])

    return """<div class="hoja">
<p class="tag">MF1443_3 · SSCE0110 · Sesión formativa · Google Slides</p>
<h1>Guía-chuleta sincronizada</h1>
<p class="lead">El guion literal de las nueve láminas, con el reloj de cada una:
cuándo se entra, cuánto dura, cuánto se tarda en leerlo y qué se recorta para
dejarla en veinte minutos.</p>
<ul class="meta">
  <li>9 láminas · 16:9</li>
  <li>30:00 completos · 20:00 exprés</li>
  <li>Vídeo de 34 s en la lámina 2</li>
  <li>Guion medido a %d palabras/min</li>
  <li>%d palabras · %s de voz</li>
  <li>Revisado el %s</li>
</ul>

<h2>Cómo se usa</h2>
<table class="pasos">
  <tr><td class="pn">1</td><td><b>Imprime a doble cara:</b> la página 1 es la
  tabla de relojes; las nueve siguientes, una por lámina. Se lleva en la mano o
  en la vista de presentador.</td></tr>
  <tr><td class="pn">2</td><td><b>El reloj empieza en 0:00 al entrar en la
  portada.</b> La columna del reloj dice el minuto en que hay que estar entrando
  en cada lámina. Si a las 15:00 no estás en la lámina 5, recorta por «Si vas
  justo».</td></tr>
  <tr><td class="pn">3</td><td><b>El texto en negro se dice</b>, casi literal.
  <b>Los avisos en ámbar</b> (bandas «▶») no se leen: son lo que hay que hacer en
  pantalla (vídeo, demostración, interacción).</td></tr>
  <tr><td class="pn">4</td><td><b>El guion está medido:</b> lo que ocupa la
  columna «Guion» es tiempo de voz a %d palabras/min; el resto del tramo es para
  lo que se hace en pantalla («En pantalla» e «Hitos»). No es tiempo perdido: es
  el que está contado.</td></tr>
</table>

<h2>Tabla maestra de relojes</h2>
<table class="relojes">
  <thead><tr>
    <th>#</th><th>Lámina</th><th>Reloj 30 min</th><th>Dur.</th>
    <th>Guion (voz)</th><th>Reloj 20 min</th><th>Dur.</th>
  </tr></thead>
  <tbody>
%s
  </tbody>
</table>
<p class="uso">La columna «Guion (voz)» es lo que se tarda en decir el texto a
%d palabras/min; la diferencia con «Dur.» es la que ocupan pantalla, vídeo e
interacción. El vídeo de 34 s ya está descontado del guion de la lámina 2.</p>

<div class="dos">
  <div class="caja">
    <h3>Sincronía con el deck</h3>
    <ul>
      <li><b>Portada:</b> el GIF de la derecha va en bucle solo; no hay que pulsar nada.</li>
      <li><b>Lámina 2:</b> el vídeo de práctica (34 s) arranca solo al entrar; su
      tiempo va dentro de los 4:00 del tramo. Si no arranca, pulsa el póster.</li>
      <li><b>Cambio de lámina:</b> cortinilla de 0,8 s en las nueve; va dentro del
      tramo de la lámina que entra, no se suma aparte.</li>
      <li><b>Pie:</b> cada lámina lleva «n / 9»; sirve para cantar el número si
      alguien pregunta por dónde vamos.</li>
      <li><b>Notas del orador:</b> su primera línea lleva este mismo reloj; sale
      de este mismo archivo (<code>guion_sesion_google_slides.py</code>).</li>
    </ul>
  </div>
  <div class="caja">
    <h3>Reloj de control y versión exprés</h3>
    <p>Si el reloj marca… %s.</p>
    <p><b>Versión exprés (20:00):</b> mismo orden y mismas nueve láminas; se
    recortan las explicaciones según «Si vas justo» de cada página. La práctica
    de la lámina 8 sigue siendo de ocho minutos, como anuncia la propia lámina.</p>
    <p class="uso">Hora de inicio de la sesión: ______ : ______</p>
  </div>
</div>
<p class="pie">%s · %s · Guion y relojes: <code>guion_sesion_google_slides.py</code> ·
generado con <code>generar_guia_chuleta_sesion_google_slides.py</code> · página 1 de %d</p>
</div>""" % (G.PPM, total_pal, G.mmss(total_voz), FECHA, G.PPM, filas, G.PPM,
             control, AUTOR, FECHA, len(G.LAMINAS) + 1)


def hoja_lamina(l, f, fc, ultima, pagina):
    """Una página por lámina: qué se ve, guion, hitos, pantalla y recursos."""
    ini, fin, dur = f['inicio'], f['fin'], f['dur']
    voz = G.presupuesto_s(l)
    habla = G.habla_s(l)
    margen = voz - habla
    palabras = G.palabras(l)
    extra = ''
    if l['clave'] == 'que_es':
        extra = ' · vídeo de %d s dentro del tramo' % G.VIDEO_S

    tramos = []
    for tipo, texto in l['guion']:
        if tipo == 'di':
            tramos.append('<p class="di">%s</p>' % e(texto))
        else:
            tramos.append('<p class="cue">▶ %s</p>' % e(texto))

    hitos = ''
    if l['hitos']:
        filas = '\n'.join(
            '<tr><td class="t">%s</td><td>%s</td></tr>' % (G.mmss(seg), e(que))
            for seg, que in l['hitos'])
        hitos = ('<h3>Hitos · reloj interno de la lámina</h3>\n'
                 '<table class="hitos">\n%s\n</table>\n' % filas)

    en_pantalla = '\n'.join('<li>%s</li>' % e(x) for x in l['hazlo'])

    return """<div class="hoja{ultima}">
<table class="cabt"><tr>
  <td class="num">{n}</td>
  <td><h2>{titulo}</h2>
      <p class="sub">Lámina {n} / {total} · pie «{n} / {total}»{extra}</p></td>
  <td class="rel"><b>{ini}–{fin}</b>{dur} de tramo
      <span class="exp">Exprés {cini}–{cfin} · {cdur}</span></td>
</tr></table>

<p class="ves"><b>QUÉ SE VE</b> {ves}</p>
<p class="uso">Guion: {palabras} palabras = {habla} a {ppm} palabras/min, de un
tramo con {voz} de voz: quedan <b>{margen}</b> para pantalla e interacción.</p>
<div class="bar"><span style="width:{pct}%"></span></div>

<h3>Guion · lo que se dice</h3>
{guion}

{hitos}<h3>En pantalla</h3>
<ul>
{en_pantalla}
</ul>

<p class="rec"><b>Si vas justo:</b> {recorta}<br>
<b>Si te sobra:</b> {amplia}</p>
<p class="sig"><b>Siguiente →</b> {siguiente}</p>
<p class="pie">Guía-chuleta · MF1443_3 · Sesión formativa de Google Slides · lámina
{n} / {total} · página {pagina} de {paginas}</p>
</div>""".format(
        ultima=' ultima' if ultima else '',
        pagina=pagina, paginas=len(G.LAMINAS) + 1,
        n=l['n'], total=len(G.LAMINAS), titulo=e(l['titulo']), extra=extra,
        ini=G.mmss(ini), fin=G.mmss(fin), dur=G.mmss(dur),
        cini=G.mmss(fc['inicio']), cfin=G.mmss(fc['fin']),
        cdur=G.mmss(fc['dur']),
        ves=e(l['ves']), palabras=palabras, habla=G.mmss(habla), ppm=G.PPM,
        voz=G.mmss(voz), margen=G.mmss(margen), pct=pct(habla, voz),
        guion='\n'.join(tramos), hitos=hitos, en_pantalla=en_pantalla,
        recorta=e(l['recorta']), amplia=e(l['amplia']),
        siguiente=e(l['siguiente']))


def documento():
    """HTML completo: índice + una página por lámina."""
    completa = G.cronologia(False)
    corta = G.cronologia(True)
    hojas = [hoja_indice()]
    for i, (l, f, fc) in enumerate(zip(G.LAMINAS, completa, corta)):
        hojas.append(hoja_lamina(l, f, fc, i == len(G.LAMINAS) - 1, i + 2))
    return """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Guía-chuleta · Sesión formativa de Google Slides · MF1443_3</title>
<style>%s</style>
</head>
<body>
%s
</body>
</html>
""" % (ESTILO, '\n'.join(hojas))


def a_pdf():
    """Convierte el HTML a PDF con wkhtmltopdf (A4 vertical, márgenes de 10 mm)."""
    wk = shutil.which('wkhtmltopdf')
    if not wk:
        raise SystemExit('no está wkhtmltopdf en el PATH: se ha generado solo '
                         'el HTML (%s)' % HTML)
    subprocess.check_call([
        wk, '--enable-local-file-access', '-q',
        '--page-size', 'A4',
        '-T', '10mm', '-B', '10mm', '-L', '11mm', '-R', '11mm',
        HTML, PDF,
    ])


def main(argv):
    G.check()
    with open(HTML, 'w', encoding='utf-8') as fh:
        fh.write(documento())
    print('escrito %s' % HTML)
    if '--sin-pdf' not in argv:
        a_pdf()
        print('escrito %s' % PDF)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
