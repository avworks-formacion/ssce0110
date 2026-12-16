# Investigación · herramientas y reglas para presentaciones (Beautiful.ai)

Nota interna, no entregable. Se consultó la web pública de **Beautiful.ai** el
**16/12/2026** para decidir qué entra en el apartado 3.2.5 de
[`../teoria_MF1443_3_UD3.html`](../teoria_MF1443_3_UD3.html) y para contrastar las
reglas de diseño que ya enseña el módulo. Precios, catálogo y planes cambian: lo
que sigue vale con la fecha puesta.

## Qué es y por qué interesa

SaaS de presentaciones que no vende plantillas sino **retícula que se recalcula**:
se escribe el contenido y el programa recoloca, alinea y redimensiona. Su público
es equipo con identidad de marca (temas bloqueados, biblioteca de recursos,
analítica de visualizaciones) y también docencia y formación.

Lo interesante para el módulo no es la herramienta: es que **pone por escrito, y
automatiza, las mismas reglas que enseña la UD 3**. Convierte el «criterio» en una
propiedad del programa.

## Cómo funciona: *Smart Slides*

| Lo que la herramienta automatiza | Regla que ya enseña la teoría |
|---|---|
| Recolocar y redimensionar el texto al editarlo, sin cajas desbordadas | 3.2.1 · composición y texto |
| Mantener jerarquía visual (tamaño y peso del titular frente al cuerpo) | 3.2.1 · jerarquía |
| Espaciado y márgenes constantes; aire entre bloques | 3.2.1 · composición |
| Un tema único: color, tipografía, logotipo, iconos, pie | 3.2.1 · color · 3.2.5 |
| Rejillas de datos, comparaciones, líneas de tiempo y mapas de proceso listos | 3.2.1 · imagen fija y gráficos |
| Exportación a `.pptx` y `.pdf`; importación de `.pptx` | 3.2.5 · criterios para elegir |

Catálogo declarado: **más de 300 diseños** («Smart Slide layouts») en ocho
familias: impacto (portadas, cifras grandes, cuenta atrás, nube de palabras),
estructurales (agenda, separadores, títulos), datos y gráficos, comparación
(DAFO, Venn, tablas comparativas), diagramas y líneas de tiempo (flujogramas,
embudos, recorridos), esenciales (texto, listas, tablas), producto y cliente, y
personas (equipos, organigramas, citas).

> Lectura didáctica: esa taxonomía es un **recetario de secuencia**. Elegir
> «impacto» para abrir, «estructural» para ordenar, «datos» o «comparación» para
> demostrar y «esencial» para cerrar es la misma lógica de introducción-desarrollo-
> conclusión que ya está en 3.2.2.

## Reglas que publican en su blog

Extraídas de los artículos citados abajo; coinciden con la tabla de 3.2.1 salvo en
un punto (abajo, «lo que destapa»).

- **Una idea por lámina.** El detalle y el contexto van a las **notas del orador**;
  si no cabe, son dos láminas.
- **Jerarquía primero**: si todo destaca, nada destaca. Tamaño y peso dicen dónde
  mirar.
- **Dos tipografías como máximo**; una sola es más limpio todavía.
- **De tres a cinco colores**: un dominante (fondo), uno o dos secundarios y un
  acento. El acento se gasta, no se reparte.
- **Contraste y prueba en el proyector** real, no solo en el monitor.
- **Los gráficos empiezan en cero**, llevan unidad, título con la cifra que
  importa y la leyenda solo si hace falta. Una diapositiva, un mensaje.
- **Cada imagen tiene un trabajo**: si no explica más rápido que el texto, sobra.
- **La animación marca orden o foco**; nunca decora ni retrasa.
- **Consistencia y flujo**: la presentación se lee como una historia, no como una
  colección de láminas.
- **La IA acelera, no firma**: genera una primera versión y el diseño lo siguen
  gobernando reglas.

## Precios, exportación y letra pequeña (consultado el 16/12/2026)

| Punto | Dato |
|---|---|
| Plan individual (Pro) | 14,50 USD/mes con facturación anual |
| Equipos | 40 USD/mes por usuario en anual (50 en mensual) |
| Prueba | 14 días, con tarjeta: al terminar se cobra si no se cancela |
| Estudiantes | Un año gratuito con correo `.edu` |
| Exportación | `.pptx` y `.pdf` en los planes de pago; importa `.pptx` |
| Dónde vive el archivo | En la nube: sin conexión no hay edición; el PDF descargado es la copia segura |

Consecuencia para el aula: una herramienta de estas **no sustituye** las preguntas
de la 3.2.5 («¿funciona sin internet?», «¿qué me deja exportar?»); añade una
nueva: **¿cuánto cuesta al año y qué pasa con mis láminas si dejo de pagar?**

## Qué se ha adoptado en el material

- Fila nueva en la tabla de familias de 3.2.5: «Con retícula automática».
- *Callout* «Qué hace por ti una retícula automática» (qué automatiza, qué no hace
  y las tres comprobaciones: plan de pago, fidelidad de la exportación, licencia de
  las plantillas).
- Quinto criterio para elegir herramienta: coste anual y portabilidad de lo hecho.
- Párrafo en 3.2.1 que avisa de que una plantilla también puede imponer sus reglas
  al contenido, y mención en el *callout* de la IA como apoyo.
- Fila en la tabla de fuentes de [`../MF1443_3/cuaderno_MF1443_3_UD3.md`](../MF1443_3/cuaderno_MF1443_3_UD3.md).

**No** se ha adoptado: copiar sus plantillas o su estética (licencia propia y
dependencia de suscripción) ni las animaciones automáticas, que en este módulo son
justamente lo que se enseña a no poner.

## Lo que destapa en nuestro propio material

| Regla | Teoría 3.2.1 | Nuestros decks (`.pptx` generados) |
|---|---|---|
| Cuerpo de texto | 24-28 pt | 10-12 pt, mínimo 8 pt en `check_deck.py` |
| Tipografías | 1-2 | 1 (Arial, con Liberation Sans como métrica) ✔ |
| Colores | 3-5 | tinta, gris, línea, papel y tarjeta + indigo, teal, magenta y ámbar (nueve en el tema) |
| Una idea por lámina | Sí | Sí: 13 láminas en 90 min, con notas del orador ✔ |
| Contraste y alternativa textual | 4,5:1 | Alt text y decorativas marcadas; el contraste no se mide |

Los decks son **material de estudio**, no láminas para leer desde la última fila:
por eso el cuerpo es pequeño (cabrían 60 palabras en una lámina). Queda anotado
como pregunta abierta en el cuaderno: o se declara eso mismo en el material, o se
prepara un deck de proyección ligera (6×6 de verdad, cuerpo ≥ 24 pt) separado del
deck-documento.

## Fuentes

| Fuente | Para qué | Fecha |
|---|---|---|
| [`beautiful.ai`](https://www.beautiful.ai/) · [`/smart-slides`](https://www.beautiful.ai/smart-slides) · [`/templates`](https://www.beautiful.ai/templates) | Qué es, qué automatiza, familias de plantillas | 16/12/2026 |
| [`/pricing`](https://www.beautiful.ai/pricing) | Planes, prueba, exportación, plan de estudiantes | 16/12/2026 |
| [`/blog/ai-can-build-slides-fast--but-great-presentations-still-need-design-rules`](https://www.beautiful.ai/blog/ai-can-build-slides-fast--but-great-presentations-still-need-design-rules) | Jerarquía, visuales con función, flujo | 16/12/2026 |
| [`/blog/presentation-mistakes-to-leave-behind-in-2025`](https://www.beautiful.ai/blog/presentation-mistakes-to-leave-behind-in-2025) | Errores: leer la lámina, inconsistencia, no ensayar | 16/12/2026 |
| [`/blog/10-steps-to-cleaner-presentation-design`](https://www.beautiful.ai/blog/10-steps-to-cleaner-presentation-design) | Dos tipografías como máximo, plantilla antes que lienzo | 16/12/2026 |
| [`/blog/how-to-choose-a-color-scheme-for-your-presentation`](https://www.beautiful.ai/blog/how-to-choose-a-color-scheme-for-your-presentation) | 3-5 colores, contraste, probar en proyector | 16/12/2026 |
| [`/blog/5-design-tips-for-more-impactful-charts-graphs`](https://www.beautiful.ai/blog/5-design-tips-for-more-impactful-charts-graphs) | Gráficos: un mensaje, título con la cifra, color con criterio | 16/12/2026 |
| [`/blog/best-fonts-for-presentations-powerpoint-or-otherwise`](https://www.beautiful.ai/blog/best-fonts-for-presentations-powerpoint-or-otherwise) | Tipografía como parte de la marca | 16/12/2026 |

Las cifras de precio y el recuento de plantillas son **datos de producto, no
norma**: se citan con fecha y no se usan para calificar ninguna otra herramienta.

