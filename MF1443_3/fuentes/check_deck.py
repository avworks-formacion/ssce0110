#!/usr/bin/env python3
"""Auditoría de un .pptx antes de entregarlo: accesibilidad, notas y metadatos.

Es el «checklist de accesibilidad» del módulo, pero ejecutable. Comprueba:

- diapositivas y metadatos del documento;
- notas del orador presentes y con texto;
- texto alternativo: formas sin texto que no declaran `descr` (las decorativas
  se declaran con `descr=""` y la marca nativa `adec:decorative`);
- tipografías usadas y tamaño mínimo de letra;
- enlaces externos.

Uso:
    python3 check_deck.py ../presentacion_MF1443_3_UD2.pptx --strict

Sale con código 1 si hay errores (o avisos, con `--strict`).
"""
import argparse
import re
import sys
import zipfile

from lxml import etree

P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
ADEC = 'http://schemas.microsoft.com/office/drawing/2017/decorative'
CP = 'http://schemas.openxmlformats.org/package/2006/metadata/core-properties'
DC = 'http://purl.org/dc/elements/1.1/'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'

OK, WARN, ERR = '✓', '⚠', '✗'


def slide_number(name):
    m = re.search(r'ppt/slides/slide(\d+)\.xml$', name)
    return int(m.group(1)) if m else None


def text_of(node):
    return ''.join(t.text or '' for t in node.iter('{%s}t' % A)).strip()


def check(path, strict=False):
    problemas, avisos = [], []
    with zipfile.ZipFile(path) as z:
        nombres = z.namelist()
        slides = sorted([n for n in nombres if slide_number(n)], key=slide_number)

        print('Archivo: %s' % path)
        print('Diapositivas: %d' % len(slides))

        # --- metadatos ---
        print('\nMetadatos')
        core = {}
        if 'docProps/core.xml' in nombres:
            root = etree.fromstring(z.read('docProps/core.xml'))
            for key, ns, tag in (
                    ('título', DC, 'title'), ('autoría', DC, 'creator'),
                    ('materia', DC, 'subject'), ('descripción', DC, 'description'),
                    ('palabras clave', CP, 'keywords')):
                node = root.find('{%s}%s' % (ns, tag))
                core[key] = (node.text or '').strip() if node is not None else ''
                if core[key]:
                    print('  %s %s: %s' % (OK, key, core[key]))
                else:
                    print('  %s %s: vacío' % (ERR, key))
                    problemas.append('metadatos: %s vacío' % key)
        else:
            print('  %s sin docProps/core.xml' % ERR)
            problemas.append('sin docProps/core.xml')

        # --- notas ---
        print('\nNotas del orador')
        notas_ok = 0
        for n in range(1, len(slides) + 1):
            nota = 'ppt/notesSlides/notesSlide%d.xml' % n
            if nota in nombres:
                txt = text_of(etree.fromstring(z.read(nota)))
                if len(txt) >= 40:
                    notas_ok += 1
                else:
                    avisos.append('diapositiva %d: nota muy corta' % n)
            else:
                avisos.append('diapositiva %d: sin notas' % n)
        print('  %s %d de %d diapositivas con notas' %
              (OK if notas_ok == len(slides) else WARN, notas_ok, len(slides)))

        # --- texto alternativo ---
        print('\nTexto alternativo')
        sin_alt, decorativas, con_texto, descritas, sin_marca = [], 0, 0, 0, 0
        for n in range(1, len(slides) + 1):
            root = etree.fromstring(z.read('ppt/slides/slide%d.xml' % n))
            for sp in root.iter():
                if sp.tag not in ('{%s}sp' % P, '{%s}pic' % P, '{%s}graphicFrame' % P):
                    continue
                cnvpr = sp.find('.//{%s}cNvPr' % P)
                if cnvpr is None:
                    continue
                descr = cnvpr.get('descr')
                tiene_texto = bool(text_of(sp))
                if descr == '':
                    decorativas += 1
                    if sp.find('.//{%s}decorative' % ADEC) is None:
                        sin_marca += 1
                elif descr:
                    descritas += 1
                elif tiene_texto:
                    con_texto += 1
                else:
                    sin_alt.append('diapositiva %d · %s' % (n, cnvpr.get('name')))
        print('  %s %d formas con descripción' % (OK, descritas))
        print('  %s %d decorativas declaradas' % (OK, decorativas))
        print('  %s %d formas de texto (no necesitan alt)' % (OK, con_texto))
        if sin_marca:
            print('  %s %d decorativas sin marcar con adec (PowerPoint las pedirá)'
                  % (WARN, sin_marca))
            avisos.append('%d decorativas sin marca nativa' % sin_marca)
        if sin_alt:
            print('  %s %d formas sin alt ni declaración:' % (WARN, len(sin_alt)))
            for item in sin_alt[:10]:
                print('    - ' + item)
            avisos.append('%d formas sin texto alternativo' % len(sin_alt))
        else:
            print('  %s todas las formas no textuales están cubiertas' % OK)

        # --- tipografía ---
        print('\nTipografía')
        fuentes, tamanos = set(), []
        for n in range(1, len(slides) + 1):
            root = etree.fromstring(z.read('ppt/slides/slide%d.xml' % n))
            for lat in root.iter('{%s}latin' % A):
                if lat.get('typeface'):
                    fuentes.add(lat.get('typeface'))
            for rpr in root.iter('{%s}rPr' % A):
                if rpr.get('sz'):
                    tamanos.append(int(rpr.get('sz')) / 100.0)
        print('  %s fuentes: %s' % (OK, ', '.join(sorted(fuentes)) or 'sin declarar'))
        if tamanos:
            print('  %s tamaño mínimo: %.1f pt' % (OK, min(tamanos)))
            if min(tamanos) < 8:
                avisos.append('hay texto por debajo de 8 pt')

        # --- enlaces ---
        print('\nEnlaces')
        externos = []
        for n in range(1, len(slides) + 1):
            rels = 'ppt/slides/_rels/slide%d.xml.rels' % n
            if rels not in nombres:
                continue
            for rel in etree.fromstring(z.read(rels)):
                if rel.get('TargetMode') == 'External':
                    externos.append(rel.get('Target'))
        print('  %s %d enlaces externos' % (OK, len(externos)))
        for url in sorted(set(externos)):
            print('    - ' + url)

    print('\nResultado')
    for aviso in avisos:
        print('  %s %s' % (WARN, aviso))
    for problema in problemas:
        print('  %s %s' % (ERR, problema))
    falla = bool(problemas) or (strict and bool(avisos))
    print('  %s' % ('FALLA: corrige lo marcado con ✗' if falla else 'OK: listo para entregar'))
    return 1 if falla else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('pptx')
    ap.add_argument('--strict', action='store_true',
                    help='trata los avisos (notas, alt) como errores')
    args = ap.parse_args(argv)
    return check(args.pptx, args.strict)


if __name__ == '__main__':
    sys.exit(main())
