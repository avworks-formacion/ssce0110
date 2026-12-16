#!/usr/bin/env python3
"""Completa un .pptx exportado por LibreOffice antes de entregarlo.

LibreOffice hace bien el 90 % del trabajo (patrón, notas, metadatos), pero deja
dos huecos que este script cierra sin abrir PowerPoint:

- **Texto alternativo.** El ODP guarda `desc=` en un `.alt.json` gemelo porque
  `soffice` no traslada el `svg:desc` al `descr` de DrawingML.
- **Propiedades del documento.** Fija título, autoría, materia, palabras clave,
  revisión y fecha de modificación, y avisa si falta alguna.

Uso:
    python3 postprocess_pptx.py ../presentacion_MF1443_3_UD2.pptx \
        --alt presentacion_MF1443_3_UD2.alt.json

No toca el contenido: solo atributos de accesibilidad y metadatos. Es idempotente.
"""
import argparse
import datetime as dt
import json
import re
import sys
import zipfile

from lxml import etree

P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
ADEC = 'http://schemas.microsoft.com/office/drawing/2017/decorative'
CP = 'http://schemas.openxmlformats.org/package/2006/metadata/core-properties'
DC = 'http://purl.org/dc/elements/1.1/'
DCTERMS = 'http://purl.org/dc/terms/'
XSI = 'http://www.w3.org/2001/XMLSchema-instance'

CORE = 'docProps/core.xml'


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

    write_zip(args.out or args.pptx, items)

    print('postproceso: %s' % (args.out or args.pptx))
    print('  metadatos: %s' % ('actualizados' if core_ok else 'SIN docProps/core.xml'))
    for k in ('title', 'creator', 'subject'):
        print('  %-9s %s' % (k + ':', props[k] or '⚠ vacío'))
    print('  tipografía: %d marcadores de fin de párrafo normalizados' % marcadores)
    print('  accesibilidad: %d formas declaradas decorativas' % decorativas)
    if args.alt:
        print('  alt text: %d formas marcadas, %d no encontradas' % (applied, missing))
        for linea in detalle:
            print('    ⚠ ' + linea)
    return 0 if core_ok and not missing else 1


if __name__ == '__main__':
    sys.exit(main())
