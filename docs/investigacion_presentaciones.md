# Investigación · herramientas y reglas para presentaciones (Beautiful.ai y alternativas abiertas)

Nota interna, no entregable. Se consultó la web pública de **Beautiful.ai** el
**16/12/2026** para decidir qué entra en el apartado 3.2.5 de
[`../teoria_MF1443_3_UD3.html`](../teoria_MF1443_3_UD3.html) y para contrastar las
reglas de diseño que ya enseña el módulo. El mismo día se hizo una segunda ronda,
ésta en **GitHub**, para ver las alternativas de código abierto y autoalojadas
(sección propia más abajo). Precios, catálogo, planes, licencias y actividad de los
repositorios cambian: lo que sigue vale con la fecha puesta.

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

Y de la ronda de GitHub:

- Fila nueva en la misma tabla de 3.2.5: «Abierta y autoalojada» (Presenton, Slidev,
  reveal.js).
- Sexto criterio: si es de código abierto, qué licencia trae (MIT, Apache, AGPL) y
  cuánta gente lo mantiene.
- *Callout* «Autoalojar no es «gratis»»: dónde se va el coste, que la licencia se lee
  en `LICENSE`, que el proyecto tenga envíos recientes y que el modelo de IA sea local
  y no de nube de pago.

**No** se ha adoptado: copiar sus plantillas o su estética (licencia propia y
dependencia de suscripción), las animaciones automáticas —en este módulo son
justamente lo que se enseña a no poner—, ni cambiar nuestro generador de decks por
una de estas herramientas: el nuestro no pide Docker ni Postgres y funciona sin
conexión.

## Lo que destapa en nuestro propio material

| Regla | Teoría 3.2.1 | Nuestros decks (`.pptx` generados) |
|---|---|---|
| Cuerpo de texto | 24-28 pt | 10-12 pt, mínimo 8 pt en `check_deck.py` |
| Tipografías | 1-2 | 1 (Arial, con Liberation Sans como métrica) ✔ |
| Colores | 3-5 | tinta, gris, línea, papel y tarjeta + indigo, teal, magenta y ámbar (nueve en el tema) |
| Una idea por lámina | Sí | Sí: 13 láminas en 90 min, con notas del orador ✔ |
| Contraste y alternativa textual | 4,5:1 | Alt text y decorativas marcadas; el contraste no se mide |

Los decks son **material de estudio**, no láminas para leer desde la última fila:
por eso el cuerpo es pequeño (cabrían 60 palabras en una lámina). La respuesta a
esa pregunta abierta está al final de este documento: el 1.2.2 ya tiene un deck de
proyección ligera (cuerpo ≥ 24 pt) separado del deck-documento, y la entrega se
hizo con Google Slides.

## Alternativas abiertas y autoalojadas (ronda de GitHub, 16/12/2026)

La ronda anterior miró producto comercial. Ésta mira la otra vía que el módulo debe
conocer: programas que se descargan o se instalan en un servidor del centro y no
cobran cuota. Todo lo que sigue está comprobado en la API de GitHub y en el
`README`/`LICENSE` de cada proyecto el 16/12/2026; estrellas, licencias y último
envío cambian cada semana y se citan con fecha.

| Proyecto | Licencia · actividad | Qué hace de verdad | Veredicto para el aula |
|---|---|---|---|
| [`presenton/presenton`](https://github.com/presenton/presenton) | Apache-2.0 · 12.329 ★ · último envío 16/12/2026 | Genera desde un texto o un documento y exporta **.pptx editable y .pdf**; Docker o app de escritorio; modelo local con **Ollama** o de nube (OpenAI, Gemini, Anthropic…) | La más cercana a Beautiful.ai/Gamma sin cuota: retícula automática en tu servidor. Con modelo en nube, los textos salen; con Ollama, no |
| [`hyscaler/HyCanvas`](https://github.com/hyscaler/HyCanvas) | AGPL-3.0 · 399 ★ · 14/12/2026 | Canva autoalojado: diapositivas, carteles, vídeo, pizarra y documentos; 140 plantillas; exporta PDF, PPTX, PNG y MP4 **sin marca**; modo presentador con vista de ponente | Completo y serio, pero en producción pide Postgres, proxy TLS y almacenamiento S3: para un centro con informático, no para la mochila del docente |
| [`mir-ashiq/canvix`](https://github.com/mir-ashiq/canvix) | MIT · 1.015 ★ · 16/12/2026 | Editor de arrastrar y soltar con plantillas; exporta PNG, PDF, PPTX, vídeo y GIF **sin marca de agua y gratis**; autoalojado con Node 20+ y Postgres | La licencia más permisiva (MIT) y comunidad viva; en obras: va por la v0.4 y presume de «Magic Suite». Probar antes de citar |
| [`noah-thing/opentempl`](https://github.com/noah-thing/opentempl) | MIT · 63 ★ · 21/11/2026 | 337 plantillas en 34 estilos (12 decks completos); exporta PNG, JPG, PDF, SVG, PowerPoint y GIF; **funciona sin conexión y sin cuenta** | El más fácil de usar en casa: app de escritorio. Avisos: lo mantiene una sola persona, el instalador no está firmado y envía métricas anónimas (se pueden desactivar) |
| [`slidevjs/slidev`](https://github.com/slidevjs/slidev) | MIT · 49.867 ★ · 16/12/2026 | Diapositivas web escritas en **Markdown**; exporta PDF, PNG y PPTX; graba vídeo, dibuja sobre la lámina y admite diagramas animados | Público: profesorado técnico. No es para quien acaba de conocer el proyector |
| [`hakimel/reveal.js`](https://github.com/hakimel/reveal.js) | MIT · 72.778 ★ · 30/09/2026 | Framework HTML: navegación no lineal, Auto-Animate, vídeo y Markdown dentro | Máximo control y mínima dependencia; se paga en editar HTML y CSS |
| [`Vija02/TheOpenPresenter`](https://github.com/Vija02/TheOpenPresenter) | AGPL-3.0 · 49 ★ · 65 incidencias abiertas | No hace láminas: controla pantallas y vídeo en eventos (alternativa a ProPresenter) | Joven y para directo; no es herramienta de aula |
| [`11cafe/jaaz`](https://github.com/11cafe/jaaz) | Licencia **dual propia** · 6.774 ★ | Imagen y vídeo con IA en local; no genera diapositivas | **No es código abierto**: su `LICENSE` sólo autoriza a las organizaciones el uso sin modificar y no comercial; un centro necesitaría licencia comercial |
| [`aspose-slides/Awesome-Presentations`](https://github.com/aspose-slides/Awesome-Presentations) | MIT · último envío 24/12/2021 | Lista curada de herramientas gratuitas y bancos de recursos | Sirve para rastrear, no para citar como vigente: una lista de 2021 está caducada |

### Cómo se lee

- **«Gratis» no es «abierto».** `jaaz` es el caso perfecto para 3.2.4: se presenta como
  alternativa abierta, tiene miles de estrellas y su licencia deja a una organización
  en evaluación sin modificar y no comercial. La licencia se lee en el archivo
  `LICENSE`, no en la descripción del repositorio.
- **La licencia decide qué puedes hacer.** MIT y Apache permiten casi todo (usar,
  modificar, cerrar el código); AGPL obliga a publicar los cambios si dejas el
  programa funcionando para otros. HyCanvas lo explica en su propio `README`: para
  mantener cambios privados vende una licencia comercial. Es material de 3.2.4, no
  de 3.2.5.
- **Autoalojar cambia el coste de sitio, no lo quita.** Se ahorra la cuota y se paga
  en instalación, actualizaciones, copias y en alguien que responda cuando falla:
  Postgres, TLS y S3 en HyCanvas; Node 20 y Postgres en Canvix. Encaja en un centro
  con informático; para un docente solo, no.
- **Estrellas no es madurez.** Mirar el último envío, las incidencias abiertas y
  cuántos lo mantienen. `TheOpenPresenter` tiene 49 estrellas y 65 incidencias
  abiertas; `OpenTempl` lo dice sin adornos: «un solo mantenedor».
- **Privacidad en dos capas.** Autoalojar el programa no basta si el modelo de IA
  está en la nube: Presenton con OpenAI o Gemini saca los textos del centro; con
  Ollama, no. Y OpenTempl cuenta copias y exportaciones de forma anónima
  (desactivable desde el menú).
- **Lo que cambia en 3.2.5.** No son dos mundos (nube de pago frente a escritorio):
  hay un tercero, la herramienta abierta y autoalojada, y se juzga con los mismos
  criterios: ¿sin conexión?, ¿exporta `.pptx` y `.pdf`?, ¿qué licencia?, ¿quién la
  mantiene?

## Entrega del deck de aula (16/12/2026)

La pregunta abierta de arriba ya tiene respuesta. El epígrafe 1.2.2 tiene dos
decks del mismo motor y con el mismo contenido: el de 23 láminas (9–12 pt) es el
material de lectura y el de 13 (`presentacion_MF1443_3_1.2.2_parrafo_aula.pptx`)
es el de proyección, con cuerpo de 22–28 pt, seis líneas por lámina como máximo y
notas del orador en las trece. No se ha cambiado el deck de estudio: se le ha
puesto al lado la versión de aula, que es lo que pedía el 3.2.5.

| Paso | Con qué se hace | Por qué así |
|---|---|---|
| 1. Subir el `.pptx` a Drive | Google Drive | El archivo entra en su formato original; forzar el tipo de Google Slides en la subida devuelve un 400 `invalidContentType` |
| 2. Convertirlo a Slides | «Abrir con → Google Slides» o copia con el tipo `application/vnd.google-apps.presentation` | Las diapositivas quedan editables en la nube y las notas del orador sobreviven a la conversión |
| 3. Presentar | Botón «Presentar» y vista de presentador | Un solo clic; las notas se leen en la pantalla del ponente y no en la proyectada |
| 4. Copia sin conexión | El `.pdf` de la misma carpeta | Si falla la wifi o el navegador, el PDF se proyecta igual |
| 5. Reparto | Enlace de la carpeta de Drive con permiso de lectura para cualquiera con el enlace | Los compañeros abren sin cuenta, sin instalar nada y sin tocar el repositorio |

El reparto se hizo por **enlace a una carpeta de Drive** («MF1443_3 · 1.2.2 El
párrafo») y no como material de Classroom: la cuenta con la que se hizo la prueba
(`crujeink@gmail.com`) está matriculada **como alumna** en `CEFI.SSCE0110`, así que
Classroom responde 403 al crear material. La vía de entrega que funciona sin
pedir permisos a nadie es el enlace de Drive y, si el centro lo prefiere, la
profesora pega ese mismo enlace en el aula virtual.

Los pasos completos, para quien monte o imparta el epígrafe, están en la guía
del formador:
[`MF1443_3/guia_formador_1.2.2.html`](../MF1443_3/guia_formador_1.2.2.html),
publicada en
<https://avworks-formacion.github.io/ssce0110/MF1443_3/guia_formador_1.2.2.html>.
Recorre lo que no se ve del material: cuenta y rol, creación de la carpeta,
subida de los originales, conversión a Slides, permisos, presentación en aula,
publicación en Classroom, regeneración del deck y comprobaciones. Empieza
diciendo lo que no hay que instalar (ni complementos del Marketplace ni Drive de
escritorio) y por qué los complementos no viajan con el enlace.

Para el aula importa que la herramienta **no se convierta en el tema**: el objetivo
del 3.2.5 es que la presentación se lea, no que el ponente sepa de licencias o de
Docker. Por eso la entrega es Google Slides (un navegador, un botón) y no una de
las alternativas abiertas de la ronda anterior, que siguen citadas arriba como lo
que son: la opción de quien quiere el material en su propio servidor, con
Presenton como la más cercana si algún día hace falta generar desde texto.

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
| [`presenton/presenton`](https://github.com/presenton/presenton) · [`hyscaler/HyCanvas`](https://github.com/hyscaler/HyCanvas) · [`mir-ashiq/canvix`](https://github.com/mir-ashiq/canvix) | Generadores y editores abiertos: licencia, exportación, qué piden para instalarse | 16/12/2026 |
| [`noah-thing/opentempl`](https://github.com/noah-thing/opentempl) · [`slidevjs/slidev`](https://github.com/slidevjs/slidev) · [`hakimel/reveal.js`](https://github.com/hakimel/reveal.js) | Plantillas sin conexión, Markdown y framework HTML | 16/12/2026 |
| [`Vija02/TheOpenPresenter`](https://github.com/Vija02/TheOpenPresenter) · [`11cafe/jaaz`](https://github.com/11cafe/jaaz) · [`aspose-slides/Awesome-Presentations`](https://github.com/aspose-slides/Awesome-Presentations) | Lo que no es para el aula: directo, licencia restrictiva, lista caducada | 16/12/2026 |

Las cifras de precio y el recuento de plantillas son **datos de producto, no
norma**: se citan con fecha y no se usan para calificar ninguna otra herramienta.
Lo mismo vale para las estrellas, licencias y últimos envíos de la ronda de GitHub:
son datos con fecha, no una recomendación.

