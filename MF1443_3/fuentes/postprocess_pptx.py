#!/usr/bin/env python3
"""Completa un .pptx exportado por LibreOffice antes de entregarlo.

LibreOffice hace bien el 90 % del trabajo (patrón, notas, metadatos), pero deja
cuatro huecos que este script cierra sin abrir PowerPoint:

- **Texto alternativo.** El ODP guarda `desc=` en un `.alt.json` gemelo porque
  `soffice` no traslada el `svg:desc` al `descr` de DrawingML.
- **Propiedades del documento.** Fija título, autoría, materia, palabras clave,
  revisión y fecha de modificación, y avisa si falta alguna.
- **Transiciones.** Impress exporta el `<p:transition>` vacío, así que el `.pptx`
  sale sin efecto al pasar de lámina. Con `--transition` se rellena ese nodo (o
  se añade donde manda el esquema) con un efecto nativo de PowerPoint; la
  «cortinilla» es `wipe`.
- **Animaciones.** Impress no exporta las animaciones de entrada declaradas en
  el `.fodp`. Con `--animate` se lee el `.anim.json` gemelo (`Slide.animate`) y
  se escribe el `p:timing` nativo de PowerPoint (fade, wipes y fade-up), con
  retardo y duración por forma.
- **Vídeo.** El .pptx exportado no lleva el mp4 ni sabe que la imagen del póster
  es un vídeo. Con `--video` se incrusta el archivo en esa imagen y se le pone
  la reproducción automática (`p:timing`), con la misma estructura que escribe
  PowerPoint.

Uso:
    python3 postprocess_pptx.py ../presentacion_MF1443_3_UD2.pptx \
        --alt presentacion_MF1443_3_UD2.alt.json
    python3 postprocess_pptx.py ../presentacion_MF1443_3_sesion_google_slides.pptx \
        --alt presentacion_MF1443_3_sesion_google_slides.alt.json \
        --transition 1-9=wipe:l:800 \\
        --video 2:poster-video=presentacion_MF1443_3_sesion_google_slides/video_sesion_google_slides.mp4
    python3 postprocess_pptx.py ../presentacion_MF1443_3_UD4.pptx \
        --alt presentacion_MF1443_3_UD4.alt.json \
        --animate presentacion_MF1443_3_UD4.anim.json \
        --transition 1=fade --transition 2=push:u:700

No toca el contenido: solo atributos de accesibilidad, metadatos y, si se pide,
la transición de lámina o el vídeo. Es idempotente.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import zipfile

from lxml import etree

P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
ADEC = 'http://schemas.microsoft.com/office/drawing/2017/decorative'
MC = 'http://schemas.openxmlformats.org/markup-compatibility/2006'
P14 = 'http://schemas.microsoft.com/office/powerpoint/2010/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
CP = 'http://schemas.openxmlformats.org/package/2006/metadata/core-properties'
DC = 'http://purl.org/dc/elements/1.1/'
DCTERMS = 'http://purl.org/dc/terms/'
XSI = 'http://www.w3.org/2001/XMLSchema-instance'

CORE = 'docProps/core.xml'

# Efectos de transición admitidos: etiqueta DrawingML y direcciones válidas.
# Son los cuatro que trae la ficha «Transiciones» de PowerPoint y los que
# LibreOffice vuelve a leer al importar; «cortinilla» es `wipe`.
TRANS = {'wipe': ('wipe', ('l', 'r', 'u', 'd')),
         'push': ('push', ('l', 'r', 'u', 'd')),
         'cover': ('cover', ('l', 'r', 'u', 'd')),
         'fade': ('fade', ()),
         'split': ('split', ('vert-out', 'vert-in', 'horz-out', 'horz-in'))}


def read_zip(path):
    with zipfile.ZipFile(path) as z:
        return [(info, z.read(info.filename)) for info in z.infolist()]


def write_zip(path, items):
    with zipfile.ZipFile(path, 'w') as z:
        for info, data in items:
            z.writestr(info, data)


def set_core_props(items, **props):
    """Escribe las propiedades en docProps/core.xml y devuelve el XML nuevo."""
    for i, (info, data) in enumerate(items):
        if info.filename != CORE:
            continue
        root = etree.fromstring(data)

        def put(ns, tag, value, attrs=None):
            node = root.find('{%s}%s' % (ns, tag))
            if node is None:
                node = etree.SubElement(root, '{%s}%s' % (ns, tag))
            node.text = value
            for k, v in (attrs or {}).items():
                node.set(k, v)

        campos = {
            'title': (DC, 'title'),
            'creator': (DC, 'creator'),
            'subject': (DC, 'subject'),
            'description': (DC, 'description'),
            'keywords': (CP, 'keywords'),
            'last_modified_by': (CP, 'lastModifiedBy'),
            'revision': (CP, 'revision'),
        }
        for key, (ns, tag) in campos.items():
            if props.get(key):
                put(ns, tag, str(props[key]))
        put(DCTERMS, 'modified', props['modified'],
            {'{%s}type' % XSI: 'dcterms:W3CDTF'})
        items[i] = (info, etree.tostring(root, xml_declaration=True,
                                        encoding='UTF-8', standalone=True))
        return items, True
    return items, False


def read_core_props(data):
    root = etree.fromstring(data)
    out = {}
    for key, (ns, tag) in {
            'title': (DC, 'title'), 'creator': (DC, 'creator'),
            'subject': (DC, 'subject'), 'description': (DC, 'description'),
            'keywords': (CP, 'keywords'), 'revision': (CP, 'revision')}.items():
        node = root.find('{%s}%s' % (ns, tag))
        out[key] = (node.text or '').strip() if node is not None else ''
    return out


def apply_alt(items, alt_path):
    """Inyecta `descr` en los `p:cNvPr` cuyo nombre coincide con el .alt.json."""
    with open(alt_path, encoding='utf-8') as f:
        alt = json.load(f)
    applied = missing = 0
    detalle = []
    for idx, slide in enumerate(alt.get('slides', []), start=1):
        target = 'ppt/slides/slide%d.xml' % idx
        for i, (info, data) in enumerate(items):
            if info.filename != target:
                continue
            root = etree.fromstring(data)
            shapes = slide.get('shapes', {})
            encontrados = set()
            for cnvpr in root.iter('{%s}cNvPr' % P):
                nombre = cnvpr.get('name')
                if nombre in shapes:
                    cnvpr.set('descr', shapes[nombre])
                    encontrados.add(nombre)
                    applied += 1
            faltan = sorted(set(shapes) - encontrados)
            missing += len(faltan)
            if faltan:
                detalle.append('diapositiva %d: %s' % (idx, ', '.join(faltan)))
            items[i] = (info, etree.tostring(root, xml_declaration=True,
                                            encoding='UTF-8', standalone=True))
            break
    return items, applied, missing, detalle


def normalize_end_fonts(items, font='Arial'):
    """Corrige la fuente del marcador de fin de párrafo.

    LibreOffice escribe `a:endParaRPr` con Times New Roman aunque el texto vaya
    en Arial. No se ve en pantalla, pero aparece al escribir al final de un
    párrafo y ensucia cualquier auditoría tipográfica. Es un atributo, no
    contenido: se puede cambiar sin tocar el diseño.
    """
    changed = 0
    pat = re.compile(r'ppt/slides/slide\d+\.xml$')
    for i, (info, data) in enumerate(items):
        if not pat.match(info.filename):
            continue
        root = etree.fromstring(data)
        for epr in root.iter('{%s}endParaRPr' % A):
            lat = epr.find('{%s}latin' % A)
            if lat is None:
                lat = etree.SubElement(epr, '{%s}latin' % A)
            if lat.get('typeface') != font:
                lat.set('typeface', font)
                changed += 1
        items[i] = (info, etree.tostring(root, xml_declaration=True,
                                        encoding='UTF-8', standalone=True))
    return items, changed


def mark_decorative(items):
    """Marca como decorativas las formas con `descr=""`.

    PowerPoint no considera accesible una forma por tener la descripción vacía:
    espera la extensión `adec:decorative`. Se añade aquí para que el
    comprobador de accesibilidad de PowerPoint no las marque como pendientes.
    """
    changed = 0
    pat = re.compile(r'ppt/slides/slide\d+\.xml$')
    for i, (info, data) in enumerate(items):
        if not pat.match(info.filename):
            continue
        root = etree.fromstring(data)
        for cnvpr in root.iter('{%s}cNvPr' % P):
            if cnvpr.get('descr') != '':
                continue
            if cnvpr.find('.//{%s}decorative' % ADEC) is not None:
                continue
            ext_lst = etree.SubElement(cnvpr, '{%s}extLst' % P)
            ext = etree.SubElement(ext_lst, '{%s}ext' % P)
            ext.set('uri', '{C183D7F6-B498-43B3-948B-1728B52AA6E4}')
            dec = etree.SubElement(ext, '{%s}decorative' % ADEC)
            dec.set('val', '1')
            changed += 1
        items[i] = (info, etree.tostring(root, xml_declaration=True,
                                        encoding='UTF-8', standalone=True))
    return items, changed


def parse_slides(spec, total):
    """«all», «1-9», «2,4,7» o una mezcla → lista ordenada de índices (1..total)."""
    if spec.strip().lower() in ('all', 'todas'):
        return list(range(1, total + 1))
    out = []
    for part in spec.split(','):
        part = part.strip()
        if not part:
            continue
        if '-' in part:
            a, b = part.split('-', 1)
            out.extend(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    fuera = [n for n in out if not 1 <= n <= total]
    if fuera:
        raise SystemExit('láminas fuera de rango (1..%d): %s'
                         % (total, ', '.join(str(n) for n in fuera)))
    return sorted(set(out))


def parse_transition(spec, total):
    """«2-9=wipe:l:800» → [(2..9), 'wipe', 'l', 800]."""
    if '=' not in spec:
        raise SystemExit('transición mal escrita: %r (se espera '
                         'LÁMINAS=EFECTO[:DIRECCIÓN][:MS])' % spec)
    slides_txt, eff_txt = spec.split('=', 1)
    parts = eff_txt.split(':')
    effect = parts[0].strip().lower()
    if effect not in TRANS:
        raise SystemExit('efecto desconocido: %s (usa %s)'
                         % (effect, ', '.join(sorted(TRANS))))
    _, dirs = TRANS[effect]
    direction = parts[1].strip().lower() if len(parts) > 1 and parts[1] else ''
    if dirs:
        direction = direction or dirs[0]
        if direction not in dirs:
            raise SystemExit('dirección no válida para %s: %r (usa %s)'
                             % (effect, direction, ', '.join(dirs)))
    ms = int(parts[2]) if len(parts) > 2 and parts[2] else 800
    return [parse_slides(slides_txt, total), effect, direction, ms]


def transition_effect(effect, direction, ms):
    """`<p:wipe dir="l"/>` y la velocidad heredada que acompaña al `spd`."""
    tag, dirs = TRANS[effect]
    el = etree.Element('{%s}%s' % (P, tag))
    if effect == 'split':
        orient, direc = direction.split('-', 1)
        el.set('orient', orient)
        el.set('dir', direc)
    elif dirs:
        el.set('dir', direction)
    spd = 'fast' if ms <= 500 else ('med' if ms <= 1000 else 'slow')
    return el, spd


def apply_transitions(items, specs):
    """Pone una transición nativa a las láminas indicadas.

    Impress exporta un `<p:transition>` vacío dentro de `mc:AlternateContent` al
    final de `<p:sld>`: si existe se rellena, y a la rama `mc:Choice` se le pone
    además `p14:dur`, que es lo que lee PowerPoint 2010 o posterior (la duración
    de la rama `Fallback` es la de `spd`). Si la lámina no trae ninguno, se
    inserta detrás de `cSld` y `clrMapOvr`, que es donde lo pide el esquema.
    Devuelve la lista de (lámina, efecto, dirección, ms) aplicados.
    """
    puestas = []
    for slides, effect, direction, ms in specs:
        for idx in slides:
            target = 'ppt/slides/slide%d.xml' % idx
            for i, (info, data) in enumerate(items):
                if info.filename != target:
                    continue
                root = etree.fromstring(data)
                olds = list(root.iter('{%s}transition' % P))
                for old in olds:
                    choice = old.getparent()
                    old.clear()
                    el, spd = transition_effect(effect, direction, ms)
                    old.set('spd', spd)
                    if choice.tag == '{%s}Choice' % MC:
                        old.set('{%s}dur' % P14, str(ms))
                    old.append(el)
                if not olds:
                    el, spd = transition_effect(effect, direction, ms)
                    tr = etree.Element('{%s}transition' % P)
                    tr.set('spd', spd)
                    tr.append(el)
                    pos = 1
                    for j, kid in enumerate(root):
                        if kid.tag in ('{%s}cSld' % P, '{%s}clrMapOvr' % P):
                            pos = j + 1
                    root.insert(pos, tr)
                items[i] = (info, etree.tostring(root, xml_declaration=True,
                                                encoding='UTF-8', standalone=True))
                puestas.append((idx, effect, direction, ms))
                break
    return items, puestas


# ---------- animaciones de entrada ----------
# Impress no exporta al .pptx las animaciones del .fodp. Con `--animate` se lee
# el `.anim.json` gemelo (lo escribe `Slide.animate`) y se escribe el árbol
# `p:timing` que usa PowerPoint: una secuencia principal con un grupo que
# arranca solo al entrar en la lámina (delay 0) y, dentro, un `p:par` por forma
# con su `p:animEffect` y su retardo. `fade-up` añade un `p:anim` sobre `ppt_y`
# para que la forma suba mientras aparece. Es idempotente: si la lámina ya
# tenía animaciones (sin vídeo) se sustituyen; si tiene vídeo, se añaden al
# grupo principal para no pisar el `playFrom`.
ANIM = {
    'fade':       ('fade', 10, 0, None),
    'fade-up':    ('fade', 10, 0, 'up'),
    'wipe-up':    ('wipe(up)', 22, 4, None),
    'wipe-down':  ('wipe(down)', 22, 8, None),
    'wipe-left':  ('wipe(left)', 22, 2, None),
    'wipe-right': ('wipe(right)', 22, 1, None),
}


def _anim_effect(parent, start_id, spid, effect, delay, dur):
    """Un `p:par` de entrada; devuelve el siguiente id libre."""
    filt, preset, subtype, motion = ANIM[effect]
    q = lambda tag: '{%s}%s' % (P, tag)  # noqa: E731
    nid = start_id
    par = _sub(parent, q('par'))
    ctn = _sub(par, q('cTn'), id=nid, presetID=preset, presetClass='entr',
               presetSubtype=subtype, fill='hold', grpId='0',
               nodeType='withEffect')
    nid += 1
    _sub(_sub(ctn, q('stCondLst')), q('cond'), delay=delay)
    inner = _sub(_sub(ctn, q('childTnLst')), q('par'))
    ctn2 = _sub(inner, q('cTn'), id=nid, dur=dur, fill='hold')
    nid += 1
    _sub(_sub(ctn2, q('stCondLst')), q('cond'), delay='0')
    lst = _sub(ctn2, q('childTnLst'))
    eff = _sub(lst, q('animEffect'), transition='in', filter=filt)
    beh = _sub(eff, q('cBhvr'))
    _sub(beh, q('cTn'), id=nid, dur=dur, fill='hold')
    nid += 1
    _sub(_sub(beh, q('tgtEl')), q('spTgt'), spid=spid)
    if motion == 'up':
        anim = _sub(lst, q('anim'), calcmode='lin', valueType='num')
        cbhvr = _sub(anim, q('cBhvr'), additive='base')
        _sub(cbhvr, q('cTn'), id=nid, dur=dur, fill='hold')
        nid += 1
        _sub(_sub(cbhvr, q('tgtEl')), q('spTgt'), spid=spid)
        names = _sub(cbhvr, q('attrNameLst'))
        _sub(names, q('attrName')).text = 'ppt_y'
        tavs = _sub(anim, q('tavLst'))
        t0 = _sub(tavs, q('tav'), tm='0')
        _sub(_sub(t0, q('val')), q('strVal'), val='#ppt_y+0.06')
        t1 = _sub(tavs, q('tav'), tm='100000')
        _sub(_sub(t1, q('val')), q('strVal'), val='#ppt_y')
    return nid


def animation_timing(effects):
    """`p:timing` completo; `effects` = [(spid, efecto, retardo_ms, dur_ms)]."""
    q = lambda tag: '{%s}%s' % (P, tag)  # noqa: E731
    timing = etree.Element(q('timing'))
    raiz = _sub(_sub(_sub(timing, q('tnLst')), q('par')), q('cTn'), id='1',
                dur='indefinite', restart='never', nodeType='tmRoot')
    seq = _sub(_sub(raiz, q('childTnLst')), q('seq'), concurrent='1',
               nextAc='seek')
    main = _sub(seq, q('cTn'), id='2', dur='indefinite', nodeType='mainSeq')
    gctn = _sub(_sub(_sub(main, q('childTnLst')), q('par')), q('cTn'), id='3',
                fill='hold')
    _sub(_sub(gctn, q('stCondLst')), q('cond'), delay='0')
    lst = _sub(gctn, q('childTnLst'))
    nid = 4
    for spid, effect, delay, dur in effects:
        nid = _anim_effect(lst, nid, spid, effect, delay, dur)
    for tag, evt in (('prevCondLst', 'onPrev'), ('nextCondLst', 'onNext')):
        cond = _sub(_sub(seq, q(tag)), q('cond'), evt=evt, delay='0')
        _sub(_sub(cond, q('tgtEl')), q('sldTgt'))
    return timing


def apply_animations(items, path):
    """Inyecta las animaciones de entrada del `.anim.json` en sus láminas."""
    with open(path, encoding='utf-8') as f:
        data = json.load(f)
    puestas, faltan = [], []
    for order, slide in enumerate(data.get('slides', []), start=1):
        effects = slide.get('effects') or []
        if not effects:
            continue
        idx = int(slide.get('slide', order))
        target = 'ppt/slides/slide%d.xml' % idx
        pos = next((i for i, (info, _) in enumerate(items)
                    if info.filename == target), None)
        if pos is None:
            faltan.append('diapositiva %d: no existe' % idx)
            continue
        root = etree.fromstring(items[pos][1])
        ids = {}
        for cnvpr in root.iter('{%s}cNvPr' % P):
            ids.setdefault(cnvpr.get('name'), cnvpr.get('id'))
        resueltas = []
        for ef in effects:
            spid = ids.get(ef.get('name'))
            if spid is None:
                faltan.append('diapositiva %d: forma %s' % (idx, ef.get('name')))
                continue
            effect = ef.get('effect', 'fade')
            if effect not in ANIM:
                raise SystemExit('animación desconocida: %s (usa %s)'
                                 % (effect, ', '.join(sorted(ANIM))))
            resueltas.append((spid, effect, int(ef.get('delay', 0)),
                              int(ef.get('dur', 500))))
        if not resueltas:
            continue
        actual = root.find('{%s}timing' % P)
        con_media = actual is not None and any(
            (c.get('cmd') or '').startswith('playFrom')
            for c in actual.iter('{%s}cmd' % P))
        main = None
        if con_media:
            for ctn in actual.iter('{%s}cTn' % P):
                if ctn.get('nodeType') == 'mainSeq':
                    main = ctn
                    break
        if con_media and main is not None:
            par = main.find('{%s}childTnLst/{%s}par/{%s}cTn' % (P, P, P))
            lst = par.find('{%s}childTnLst' % P)
            nid = max(int(c.get('id')) for c in actual.iter('{%s}cTn' % P)
                      if (c.get('id') or '').isdigit()) + 1
            for spid, effect, delay, dur in resueltas:
                nid = _anim_effect(lst, nid, spid, effect, delay, dur)
        else:
            for old in root.findall('{%s}timing' % P):
                root.remove(old)
            timing = animation_timing(resueltas)
            # Orden del esquema: cSld, clrMapOvr, transition, timing, extLst
            ext = root.find('{%s}extLst' % P)
            if ext is not None:
                root.insert(list(root).index(ext), timing)
            else:
                root.append(timing)
        items[pos] = (items[pos][0], etree.tostring(
            root, xml_declaration=True, encoding='UTF-8', standalone=True))
        puestas.append((idx, resueltas))
    return items, puestas, faltan


# ---------- vídeo incrustado ----------
# Impress no exporta vídeo: el .pptx que genera no lleva el mp4 en `ppt/media`,
# ni la relación, ni el nodo `p:timing`. Se añade aquí, con la misma estructura
# que escribe PowerPoint: relación `video` (`a:videoFile r:link`), relación
# `media` (`p14:media r:embed`), tipo de contenido del mp4 y un `p:timing` con
# `playFrom(0.0)` para que arranque solo al entrar en la diapositiva. El
# fotograma que ya había (el póster, en `p:blipFill`) queda como miniatura.
REL_NS = 'http://schemas.openxmlformats.org/package/2006/relationships'
REL_VIDEO = ('http://schemas.openxmlformats.org/officeDocument/2006/'
             'relationships/video')
REL_MEDIA = ('http://schemas.openxmlformats.org/officeDocument/2006/'
             'relationships/media')
MEDIA_EXT = '{DAA4B4D4-6D71-4841-9C94-3DE7FCFB9230}'


def parse_video(spec):
    """«2:poster-video=vídeo.mp4» → (2, 'poster-video', 'vídeo.mp4')."""
    if '=' not in spec or ':' not in spec.split('=', 1)[0]:
        raise SystemExit('vídeo mal escrito: %r (se espera '
                         'LÁMINA:FORMA=RUTA_DEL_MP4)' % spec)
    sitio, ruta = spec.split('=', 1)
    lamina, forma = sitio.split(':', 1)
    return int(lamina), forma.strip(), ruta.strip()


def _sub(parent, tag, **attrs):
    node = etree.SubElement(parent, tag)
    for k, v in attrs.items():
        node.set(k, str(v))
    return node


def video_timing(spid):
    """`p:timing` de un vídeo que arranca solo: playFrom(0.0) al entrar.

    Es el árbol que genera PowerPoint para «Iniciar: automáticamente»: la
    llamada al reproductor (`p:cmd type="call"`) va dentro de la secuencia
    principal, con `delay="0"`, y apunta a la forma por su `spid`.
    """
    def q(tag):
        return '{%s}%s' % (P, tag)

    def hijo(parent, tag):
        return etree.SubElement(parent, q(tag))

    timing = etree.Element(q('timing'))
    raiz = _sub(hijo(hijo(timing, 'tnLst'), 'par'), q('cTn'), id='1',
                dur='indefinite', restart='never', nodeType='tmRoot')
    seq = _sub(hijo(raiz, 'childTnLst'), q('seq'),
               concurrent='1', nextAc='seek')
    principal = _sub(seq, q('cTn'), id='2', dur='indefinite',
                     nodeType='mainSeq')
    # Tres niveles de `par` anidados (grupo · «after previous» · el medio) y,
    # dentro del último, la llamada al reproductor.
    ctn3 = _sub(hijo(hijo(principal, 'childTnLst'), 'par'), q('cTn'), id='3',
                fill='hold')
    _sub(_sub(ctn3, q('stCondLst')), q('cond'), delay='indefinite')
    ctn4 = _sub(hijo(hijo(ctn3, 'childTnLst'), 'par'), q('cTn'), id='4',
                fill='hold')
    _sub(_sub(ctn4, q('stCondLst')), q('cond'), delay='0')
    ctn5 = _sub(hijo(hijo(ctn4, 'childTnLst'), 'par'), q('cTn'), id='5',
                presetID='1', presetClass='mediacall', presetSubtype='0',
                fill='hold', nodeType='afterEffect')
    _sub(_sub(ctn5, q('stCondLst')), q('cond'), delay='0')
    cmd = _sub(hijo(ctn5, 'childTnLst'), q('cmd'), type='call',
               cmd='playFrom(0.0)')
    beh = _sub(cmd, q('cBhvr'))
    _sub(beh, q('cTn'), id='6', dur='1', fill='hold')
    _sub(_sub(beh, q('tgtEl')), q('spTgt'), spid=str(spid))
    for tag, evt in (('prevCondLst', 'onPrev'), ('nextCondLst', 'onNext')):
        cond = _sub(_sub(seq, q(tag)), q('cond'), evt=evt, delay='0')
        hijo(hijo(cond, 'tgtEl'), 'sldTgt')
    return timing


def embed_video(items, spec):
    """Incrusta un mp4 en la forma indicada de una lámina. Devuelve un resumen.

    La forma tiene que ser un `p:pic` (el póster del vídeo): es lo que espera
    PowerPoint —el marco con su `p:blipFill` de miniatura y, en el `p:nvPr`, el
    `a:videoFile` con el `p14:media`—. Si ya lleva vídeo no se toca: el script
    sigue siendo idempotente.
    """
    lamina, forma, ruta = parse_video(spec)
    if not os.path.exists(ruta):
        raise SystemExit('no existe el vídeo: %s' % ruta)
    with open(ruta, 'rb') as fh:
        datos = fh.read()
    nombre = os.path.basename(ruta)
    medio = 'ppt/media/' + re.sub(r'[^A-Za-z0-9_.-]', '_', nombre)

    idx = next((i for i, (info, _) in enumerate(items)
                if info.filename == 'ppt/slides/slide%d.xml' % lamina), None)
    if idx is None:
        raise SystemExit('no hay lámina %d en el .pptx' % lamina)
    root = etree.fromstring(items[idx][1])
    pic = None
    for cand in root.iter('{%s}pic' % P):
        cnvpr = cand.find('.//{%s}cNvPr' % P)
        if cnvpr is not None and cnvpr.get('name') == forma:
            pic = cand
            break
    if pic is None:
        raise SystemExit('la lámina %d no tiene una imagen llamada %s'
                         % (lamina, forma))
    nvpr = pic.find('.//{%s}nvPr' % P)
    if nvpr.find('{%s}videoFile' % A) is not None:
        return 'ya estaba', lamina, forma, medio, len(datos)
    spid = pic.find('.//{%s}cNvPr' % P).get('id')

    # 1) relaciones de la lámina: una para `a:videoFile` y otra para `p14:media`
    rels_name = 'ppt/slides/_rels/slide%d.xml.rels' % lamina
    ridx = next(i for i, (info, _) in enumerate(items)
                if info.filename == rels_name)
    rels = etree.fromstring(items[ridx][1])
    usados = {r.get('Id') for r in rels}
    libres = [n for n in range(1, len(usados) + 3) if 'rId%d' % n not in usados]
    rid_video, rid_media = 'rId%d' % libres[0], 'rId%d' % libres[1]
    for rid, rel in ((rid_video, REL_VIDEO), (rid_media, REL_MEDIA)):
        _sub(rels, '{%s}Relationship' % REL_NS, Id=rid, Type=rel,
             Target='../media/' + os.path.basename(medio))
    items[ridx] = (items[ridx][0], etree.tostring(
        rels, xml_declaration=True, encoding='UTF-8', standalone=True))

    # 2) la forma: marco de vídeo con el póster que ya traía
    ext_lst = _sub(nvpr, '{%s}extLst' % P)
    media = _sub(_sub(ext_lst, '{%s}ext' % P, uri=MEDIA_EXT),
                 '{%s}media' % P14)
    media.set('{%s}embed' % R, rid_media)
    video = etree.Element('{%s}videoFile' % A)
    video.set('{%s}link' % R, rid_video)
    nvpr.insert(list(nvpr).index(ext_lst), video)

    # 3) arranque automático al entrar en la lámina
    if root.find('{%s}timing' % P) is None:
        root.append(video_timing(spid))
    items[idx] = (items[idx][0], etree.tostring(
        root, xml_declaration=True, encoding='UTF-8', standalone=True))

    # 4) el mp4 como parte del paquete y su tipo de contenido
    if not any(info.filename == medio for info, _ in items):
        zi = zipfile.ZipInfo(medio, date_time=time.localtime()[:6])
        zi.compress_type = zipfile.ZIP_DEFLATED
        items.append((zi, datos))
    cidx = next(i for i, (info, _) in enumerate(items)
                if info.filename == '[Content_Types].xml')
    ct = etree.fromstring(items[cidx][1])
    extension = medio.rsplit('.', 1)[-1].lower()
    if not any(d.get('Extension', '').lower() == extension for d in ct
               if d.tag.endswith('}Default')):
        ctype = 'video/mp4' if extension == 'mp4' else 'video/' + extension
        ct.insert(0, etree.Element('{%s}Default' % ct.nsmap[None],
                                   Extension=extension, ContentType=ctype))
    items[cidx] = (items[cidx][0], etree.tostring(
        ct, xml_declaration=True, encoding='UTF-8', standalone=True))
    return 'incrustado', lamina, forma, medio, len(datos)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('pptx')
    ap.add_argument('--alt', help='JSON con el mapa de texto alternativo')
    ap.add_argument('--title')
    ap.add_argument('--author')
    ap.add_argument('--subject')
    ap.add_argument('--description')
    ap.add_argument('--keywords')
    ap.add_argument('--revision', default='1')
    ap.add_argument('--transition', action='append', default=[],
                    metavar='LÁMINAS=EFECTO[:DIR][:MS]',
                    help='transición nativa, p. ej. 1-9=wipe:l:800 (efectos: %s; '
                         '«all» = todas las láminas)' % ', '.join(sorted(TRANS)))
    ap.add_argument('--video', action='append', default=[],
                    metavar='LÁMINA:FORMA=RUTA.mp4',
                    help='incrusta un mp4 en esa imagen de la lámina (el póster '
                         'queda de miniatura) y lo deja en reproducción '
                         'automática, p. ej. 2:poster-video=practica.mp4')
    ap.add_argument('--animate', metavar='ARCHIVO.anim.json',
                    help='añade las animaciones de entrada del .anim.json '
                         'gemelo (lo escribe Slide.animate; efectos: %s)'
                         % ', '.join(sorted(ANIM)))
    ap.add_argument('--out', help='archivo de salida (por defecto, in situ)')
    args = ap.parse_args(argv)

    items = read_zip(args.pptx)

    core_actual = {}
    for info, data in items:
        if info.filename == CORE:
            core_actual = read_core_props(data)

    props = {
        'title': args.title or core_actual.get('title'),
        'creator': args.author or core_actual.get('creator'),
        'subject': args.subject or core_actual.get('subject'),
        'description': args.description or core_actual.get('description'),
        'keywords': args.keywords or core_actual.get('keywords'),
        'last_modified_by': args.author or core_actual.get('creator'),
        'revision': args.revision,
        'modified': dt.datetime.now().astimezone().replace(microsecond=0).isoformat(),
    }
    items, core_ok = set_core_props(items, **props)

    applied = missing = 0
    detalle = []
    if args.alt:
        items, applied, missing, detalle = apply_alt(items, args.alt)

    items, marcadores = normalize_end_fonts(items)
    items, decorativas = mark_decorative(items)

    puestas = []
    if args.transition:
        total = sum(1 for info, _ in items
                    if re.match(r'ppt/slides/slide\d+\.xml$', info.filename))
        specs = [parse_transition(t, total) for t in args.transition]
        items, puestas = apply_transitions(items, specs)

    videos = [embed_video(items, v) for v in args.video]

    anims, anim_faltan = [], []
    if args.animate:
        items, anims, anim_faltan = apply_animations(items, args.animate)

    write_zip(args.out or args.pptx, items)

    print('postproceso: %s' % (args.out or args.pptx))
    print('  metadatos: %s' % ('actualizados' if core_ok else 'SIN docProps/core.xml'))
    for k in ('title', 'creator', 'subject'):
        print('  %-9s %s' % (k + ':', props[k] or '⚠ vacío'))
    print('  tipografía: %d marcadores de fin de párrafo normalizados' % marcadores)
    print('  accesibilidad: %d formas declaradas decorativas' % decorativas)
    for estado, lamina, forma, medio, bytes_ in videos:
        print('  vídeo: lámina %d · %s → %s (%s, %.1f MB)' % (
            lamina, forma, medio, estado, bytes_ / 1024.0 / 1024.0))
    if puestas:
        resumen = {}
        for _, effect, direction, ms in puestas:
            clave = '%s%s a %d ms' % (effect, ':' + direction if direction else '', ms)
            resumen[clave] = resumen.get(clave, 0) + 1
        print('  transiciones: %d láminas — %s' % (
            len(puestas), '; '.join('%s × %d' % (k, v) for k, v in sorted(resumen.items()))))
    if args.animate:
        efectos = sum(len(fx) for _, fx in anims)
        resumen = {}
        for _, fx in anims:
            for _, effect, _, _ in fx:
                resumen[effect] = resumen.get(effect, 0) + 1
        print('  animaciones: %d láminas, %d efectos — %s' % (
            len(anims), efectos, '; '.join('%s × %d' % (k, v)
                                           for k, v in sorted(resumen.items()))))
        for linea in anim_faltan:
            print('    ⚠ animación sin forma: ' + linea)
    if args.alt:
        print('  alt text: %d formas marcadas, %d no encontradas' % (applied, missing))
        for linea in detalle:
            print('    ⚠ ' + linea)
    return 0 if core_ok and not missing and not anim_faltan else 1


if __name__ == '__main__':
    sys.exit(main())
