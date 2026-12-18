# Retoques finales de la presentación (PowerPoint / Google Slides)

`presentacion_MF1443_3_UD2.pptx` está generado, auditado y listo para
proyectar. Lo que sigue es el 20 % que ninguna herramienta automática cierra:
lo que solo se ve al abrir el archivo en el programa donde lo va a usar el
alumnado. Son diez minutos si se hace en orden.

> Repasa primero `fuentes/README.md` para saber qué se ha comprobado ya desde
> línea de comandos; aquí no se repite.

## Antes de tocar nada

| Ya está resuelto | Dónde se comprueba |
|---|---|
| Metadatos (título, autoría, materia, palabras clave) | Archivo → Información |
| Notas del orador en las 10 láminas | Vista → Notas |
| Formas decorativas marcadas (136) | Revisar → Comprobar accesibilidad |
| Una sola tipografía, cuerpo mínimo 9 pt | check_deck.py |
| Sin enlaces externos que puedan romperse | check_deck.py |

## Los diez retoques

1. **Fuentes.** Abre el archivo en el equipo donde vayas a exponer. Arial es
   estándar en Windows y Mac; si el equipo es Linux, PowerPoint puede sustituirla
   (LibreOffice usa Liberation Sans, métricamente idéntica). Si aparece un aviso
   de fuente sustituida, no aceptes la sustitución: instala la fuente o exporta a
   PDF antes de proyectar.
2. **Panel de accesibilidad.** Revisar → Comprobar accesibilidad. Debe salir sin
   errores. Si PowerPoint pide texto alternativo en alguna forma, es que se ha
   añadido un objeto nuevo: márcalo como decorativo o descríbelo.
3. **Notas del orador.** Vista → Notas, una por lámina. Comprueba que se leen
   bien en el monitor del ponente: son el guion de la sesión, no un resumen de la
   lámina.
4. **Desbordes al 100 %.** Vista → Presentación con diapositivas y recorre las
   diez. Los textos están medidos para 16:9, pero si cambias una palabra de una
   celda de la tabla, el salto puede caer en otro sitio.
5. **Tablas.** En el `.pptx` la rejilla está compuesta por formas (una caja por
   celda), no por una tabla nativa. Se ve y se proyecta igual, y se exporta bien a
   PDF; pero si necesitas editar filas o columnas de golpe:
   - **Opción A (rápida):** edita cada celda como caja de texto.
   - **Opción B (limpia):** Insertar → Tabla con el mismo número de filas y
     columnas, pega el contenido y aplica relleno `#161428` a la cabecera, texto
     blanco en negrita y filas alternas `#F4F3FA`.
   Después de cualquiera de las dos, vuelve a pasar el comprobador.
6. **Transiciones.** No hay ninguna, a propósito. Si añades una, que sea
   «Aparecer» o «Desvanecer» y solo si la sesión lo justifica: la unidad enseña
   precisamente lo contrario del espectáculo. La única excepción en la carpeta es
   `presentacion_MF1443_3_sesion_google_slides.pptx` (otro deck, de 9 láminas),
   que lleva una «cortinilla» nativa (`wipe` desde la izquierda, 0,8 s) en todas
   las láminas. Se añade al regenerar con
   `python3 postprocess_pptx.py ../presentacion_MF1443_3_sesion_google_slides.pptx --alt presentacion_MF1443_3_sesion_google_slides.alt.json --transition 1-9=wipe:l:800 --video 2:poster-video=presentacion_MF1443_3_sesion_google_slides/video_sesion_google_slides.mp4`;
   no se toca a mano en PowerPoint, porque la siguiente conversión la borraría.
   El `--video` hace lo mismo con el vídeo de práctica: Impress no exporta medios,
   así que el posproceso incrusta el mp4 en la imagen del póster (lámina 2) y le
   añade la reproducción automática.
7. **Presentador.** Si vas a usar la vista del moderador, comprueba que el
   proyector está en 16:9 y que las notas se ven en tu pantalla, no en la pared.
8. **Exportar el PDF definitivo.** Archivo → Exportar → Crear PDF. El PDF que hay
   en la carpeta se generó en Linux con Liberation Sans; el que exportes tú desde
   PowerPoint incrustará Arial y pesará algo más. Sustituye
   `presentacion_MF1443_3_UD2.pdf` solo si quieres que la vista previa publicada
   sea exactamente la de tu equipo.
9. **Google Slides (si es el destino).** Importa el `.pptx` y revisa: las notas
   se conservan, el alt text se conserva y las formas decorativas también. Lo que
   cambia es la tabla (misma situación del punto 5) y los saltos de línea, que
   Slides recalcula. No edites el original: trabaja sobre una copia.
10. **Licencias y atribución.** Las capturas y fotografías que añadas van con su
    licencia anotada en la ficha de recursos de la unidad. Arial no es libre: si
    el material se va a distribuir como plantilla editable, cambia la tipografía
    a Liberation Sans o Inter (ambas de licencia abierta) y regenera.

## Después de tocar

Si has cambiado el `.pptx` a mano, no vuelvas a lanzar
`generar_presentacion_ud2.py`: sobrescribe el archivo. Los cambios manuales se
pierden. Dos caminos:

- **Cambio de contenido** (textos, una lámina nueva): edítalo en
  `generar_presentacion_ud2.py` y regenera la cadena completa. Es lo que mantiene
  las diez láminas coherentes.
- **Cambio de presentación** (tabla nativa, fuente, animación): hazlo en el
  `.pptx` y anótalo aquí, para que la próxima regeneración no lo borre por
  sorpresa.

## Comprobación final

```
[ ] Se abre sin avisos de fuentes
[ ] Comprobar accesibilidad: 0 errores
[ ] 10 láminas, 10 con notas
[ ] Ningún texto se sale de su caja al proyectar
[ ] El PDF de la carpeta coincide con lo que vas a proyectar
[ ] Las imágenes añadidas tienen licencia y atribución
```
