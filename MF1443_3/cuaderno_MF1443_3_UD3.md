# Cuaderno · MF1443_3 · UD 3 · Materiales y presentaciones multimedia

Este archivo **no es un entregable**: es el cuaderno de la unidad. Sirve para dos
cosas y solo dos: guardar de dónde sale cada dato (y cuánto fiarse de él) y
recoger las anotaciones del formador que después bajan a
[`fuentes/generar_presentacion_ud3.py`](fuentes/generar_presentacion_ud3.py).

> Repasa `fuentes/README.md` para la cadena de generación y la auditoría; aquí no
> se repite.

## Cómo se anota

Una anotación por línea, con esta forma:

```text
- [DD/MM/AAAA] L10 · 3.2.5 · «Canva cambia de plan cada curso»: añadir aviso de licencias → cambiar la viñeta 2 (pendiente)
```

- `L<n>` es la lámina (de 1 a 13); `T` es la teoría HTML y `G` es general del módulo.
- Entre `«»` va el texto que debe aparecer tal cual; fuera, la orden.
- El estado es lo último entre paréntesis: `(pendiente)`, `(hecho)` o `(descartado)`.
- Si una anotación contradice al manual, **prevalece la anotación** (eres el
  formador), pero se anota aquí en «Decisiones» para que no se pierda el motivo.

Cada vez que pases el cuaderno, se regenera la cadena completa (`generar` →
`soffice` → `postprocess_pptx.py` → `check_deck.py --strict`) y se te dice qué
láminas han cambiado antes y después.

## Estado de las fuentes

| Fuente | Para qué se usó | Estado |
|---|---|---|
| Manual, `MF1443_3 muestra.pdf - sample-9003.pdf`, pp. 85–102 | Índice de la UD 3: numeración y títulos de 3.1 a 3.3 | **Solo índice.** La muestra es un escaneo sin texto extraíble y no trae las páginas desarrolladas: se usó la numeración y los títulos, no el contenido |
| RD 1697/2011, anexo IV | Define el MF1443_3 y sus resultados de aprendizaje | Citado de memoria; sin copia ni enlace en el repositorio |
| RDL 1/1996, art. 32 | Límite docente: ilustrar la enseñanza, no copiar el manual | Enlazado al texto consolidado del BOE (`BOE-A-1996-8930`), comprobado el 16/12/2026 en la lámina 9 y en la teoría HTML |
| LO 1/1982 | Consentimiento para usar la imagen de una persona | Enlazado al texto consolidado del BOE (`BOE-A-1982-11196`), comprobado el 16/12/2026 en la lámina 9 y en la teoría HTML |
| Ley 31/1995 · RD 485/1997 · RD 487/1997 · RD 488/1997 · RD 1215/1997 | Riesgos del puesto: pantalla, iluminación, señalización, trabajo con pantallas de datos | Enlazados al texto consolidado del BOE (`BOE-A-1995-24292`, `BOE-A-1997-8668`, `BOE-A-1997-8670`, `BOE-A-1997-8671`, `BOE-A-1997-17824`), comprobados el 16/12/2026 en la lámina 11 y en la teoría HTML |
| RD 110/2015 (RAEE) | Residuo del equipo al retirarlo | Enlazado al texto consolidado del BOE (`BOE-A-2015-1762`), comprobado el 16/12/2026 en la lámina 11 y en la teoría HTML |
| WCAG 2.2 | Contraste, tamaño de texto, alternativa textual | Citado de memoria; sin copia en el repositorio |
| `notebook.google.com/intl/es-ES` | El producto se llama Gemini Notebook (NotebookLM) desde julio de 2026 | **Consultado el 16/12/2026**; es la FAQ oficial |
| `beautiful.ai` (producto, precios y blog) | Contraste de 3.2.5: cómo funciona una retícula automática, familias de plantillas, planes y exportación | **Consultado el 16/12/2026.** Precios y catálogo son datos de producto y cambian: se citan con fecha en [`../docs/investigacion_presentaciones.md`](../docs/investigacion_presentaciones.md) |
| GitHub: `presenton/presenton`, `hyscaler/HyCanvas`, `mir-ashiq/canvix`, `noah-thing/opentempl`, `slidevjs/slidev`, `hakimel/reveal.js` | Contraste de 3.2.5: familia abierta y autoalojada; licencia (Apache-2.0, MIT, AGPL-3.0), exportación, requisitos y actividad | **Consultados el 16/12/2026** en la API de GitHub y en el `README`/`LICENSE` de cada repositorio. Estrellas, licencias y envíos cambian: se citan con fecha |
| GitHub: `11cafe/jaaz`, `Vija02/TheOpenPresenter`, `aspose-slides/Awesome-Presentations` | Lo que se descarta y por qué: licencia dual que no es abierta (jaaz), herramienta de directo (TheOpenPresenter), lista curada caducada (último envío 2021) | **Consultados el 16/12/2026** |
| Tu cuaderno de NotebookLM (`ee2b71d4-…`) | Fuente potencial de la UD 3 desarrollada | **No accesible**: el enlace exige sesión de Google. Pendiente de enlace público o exportación |

Los datos técnicos de la lámina 4 y 5 (lúmenes orientativos, resoluciones,
contraste 4,5:1, 30 s de prueba) y la regla 6×6 de la lámina 6 son
**orientativos de estudio**: no están en la muestra. Si tu cuaderno trae el
manual desarrollado, es lo primero que se sustituye.

## Mapa epígrafe → lámina

| Epígrafe del manual | Lámina | Tema |
|---|---|---|
| — | 1 | Portada |
| — | 2 | Recorrido: los doce chips y fuente y límites |
| — | 3 | Objetivos (C3, C4) |
| 3.1 y 3.1.1 | 4 | El proyector multimedia: características y finalidad didáctica |
| 3.1.2 y 3.1.3 | 5 | Recomendaciones de uso y ubicación en el espacio |
| 3.2.1 | 6 | Diseño de diapositivas |
| 3.2.2 | 7 | Estructura de la presentación |
| 3.2.3 | 8 | Secuenciación de la presentación |
| 3.2.4 | 9 | Propiedad intelectual |
| 3.2.5 | 10 | Aplicaciones informáticas |
| 3.3 | 11 | Prevención de riesgos laborales y medio ambiente |
| — | 12 | Siete fallos y prueba de tres minutos |
| — | 13 | Cinco ideas, checklist y puente a la UD 4 |

## Decisiones tomadas

1. **Trece láminas con la numeración del índice como esqueleto.** No se añaden
   epígrafes que el manual no traiga; lo que falta de contenidos (normativa,
   ejemplos, checklist) entra en bandas y tarjetas dentro de la lámina que le
   toca.
2. **Material propio, no transcripción.** Las notas del orador citan
   `Índice del manual: 3.x (p. NN)` y nunca texto del libro. Coherente con el
   «Fuentes y límites» de la lámina 2.
3. **Coherencia con la UD 1.** Licencias, fórmula TASL y tabla de riesgos del
   puesto repiten los criterios de la UD 1 para que las dos unidades no se
   contradigan.
4. **Sin animaciones ni transiciones**, por la decisión documentada en
   `fuentes/README.md`. Si hace falta una demo con animación para 3.2.1, va en
   archivo aparte.
5. **Gemini Notebook, no NotebookLM**, con aviso de nombre en la nota de la
   lámina 10: el manual impreso es anterior al cambio de julio de 2026.
6. **Teoría publicada y enlaces al BOE.** La UD 3 tiene página propia,
   `teoria_MF1443_3_UD3.html`, con el mismo esqueleto que la UD 2 (3.1 → 3.3.4)
   y enlazada desde `modulo_MF1443_3.html`, la UD 2, `README.md` y el mapa del
   curso. Las normas de las láminas 9 y 11 se enlazan al texto consolidado del
   el enlace sobrevive a la conversión (ver la decisión 7 de `fuentes/README.md`).
7. **Las herramientas con retícula automática se citan con su límite.** El
   apartado 3.2.5 nombra a Beautiful.ai, Gamma y Canva con IA porque automatizan
   las seis decisiones de 3.2.1, pero se dice lo que no resuelven: plan de pago
   para exportar y para temas propios, plantillas con licencia propia y archivo
   en la nube. El contraste completo está en
   [`../docs/investigacion_presentaciones.md`](../docs/investigacion_presentaciones.md);
   el deck no se toca (la lámina 10 no tiene fila libre y no hacía falta).
8. **La familia abierta se cita con su licencia y su coste de mantenimiento.** El
   apartado 3.2.5 nombra Presenton, Slidev y reveal.js como familia «abierta y
   autoalojada», pide mirar la licencia (MIT, Apache, AGPL), los envíos recientes y
   quién mantiene el proyecto, y avisa de que el modelo de IA sea local: si es de
   nube, los textos salen del centro. Se descarta cambiar nuestro generador de decks
   por una de estas herramientas (no pide Docker ni Postgres y funciona sin conexión)
   y se deja el caso `jaaz` como ejemplo de que «gratis» no es «abierto». El detalle
   está en
   [`../docs/investigacion_presentaciones.md`](../docs/investigacion_presentaciones.md).

## Anotaciones del formador

<!-- Una línea por anotación. Ejemplo:
- [16/12/2026] L4 · 3.1.1 · «Manual p. 89: 3 500 lúmenes en aula con luz natural» → corregir el KPI de la lámina 5 (pendiente)
-->

_(vacío: la primera anotación entra aquí)_

## Preguntas abiertas

- **¿Deck de estudio o lámina de proyección?** La teoría de 3.2.1 pide cuerpo de
  24-28 pt y la regla 6×6; los decks generados usan 10-12 pt (mínimo 8 pt en
  `check_deck.py`) porque en una lámina caben sesenta palabras. Dos salidas:
  declararlo en `fuentes/README.md` y en la lámina 2, o generar además un deck
  ligero de proyección. Sin decidir (abierto el 16/12/2026).
- _(Las dos preguntas anteriores se cerraron el 16/12/2026.)_

- ~~¿Se autoriza `teoria_MF1443_3_UD3.html`?~~ **Hecho.** La página existe con el
  mismo esqueleto que la UD 2 (3.1 → 3.3.4, resumen, checklist y «para seguir») y
  está enlazada desde `modulo_MF1443_3.html`, `teoria_MF1443_3_UD2.html`,
  `README.md` y `docs/curso_moodle_ssce0110.md`; las notas del orador ya tienen
  a qué apuntar.
- ~~¿Se enlaza el PDF del BOE en la lámina 9 y en la 11?~~ **Hecho.** Siete
  enlaces al texto consolidado del BOE en el deck: TRLPI y LO 1/1982 en la lámina
  9, y Ley 31/1995, RD 488/1997, RD 1215/1997, RD 485/1997 y RD 110/2015 en la
  lámina 11. El RD 487/1997 (manipulación manual de cargas) solo se nombra en las
  notas de la lámina 11, así que se enlaza en la teoría HTML, no en la lámina.
  Todos los identificadores se comprobaron en `boe.es` antes de enlazarlos.
