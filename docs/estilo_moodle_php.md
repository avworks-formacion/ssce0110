# Estilo PHP de Moodle: la política oficial y cómo la aplicamos

Referencia para el código PHP que toca Moodle en este repositorio —hoy, un solo archivo:
`deploy/moodle/infra/config-local.php`— y para lo que venga después (plugins, tareas, informes).

**Fuente:** [Coding style · Moodle Developer Resources](https://moodledev.io/general/development/policies/codingstyle),
sección *PHP tags* (`…#php-tags`), consultada el 03/12/2026.

> La política lo dice en su primera línea: *«Unless otherwise specified, this Coding Style document will
> defer to PSR-12, and PSR-1 in that order»*. Es decir: manda esta guía, y en lo que no diga, PSR-12 y luego
> PSR-1.

## 1. La regla que trajo el enlace: etiquetas PHP

Literal del documento:

> **Always use "long" php tags. However, to avoid whitespace problems, DO NOT include the closing tag at the
> very end of the file.**

Ejemplo correcto que da la propia política:

```php
<?php require('config.php');
```

Traducido a tres reglas operativas:

| Regla | Correcto | Incorrecto | Por qué |
|---|---|---|---|
| Etiqueta **larga** | `<?php` | `<?` | Las etiquetas cortas dependen de `short_open_tag`, que está apagado por defecto: el archivo se sirve como texto plano y se ve el código fuente |
| **Sin** etiqueta de cierre al final | el archivo termina en la última línea de código | `?>` + salto de línea | Cualquier espacio, tabulador o salto detrás de `?>` se envía como salida HTML: rompe `header()`, `setcookie()`, sesiones y produce *«headers already sent»* |
| Etiqueta de eco larga | `<?php echo $x; ?>` | `<?= $x ?>` | El documento no menciona `<?=`; el comprobador de abajo exige que el archivo **empiece** por `<?php`, que es el caso de todos los nuestros |

**El motivo del `?>`** no es estético: es el fallo clásico que aparece en producción y nunca en local, porque
en local nadie ve el byte de más. Es la razón por la que Moodle prohíbe la etiqueta de cierre en todo su
código.

## 2. Lo que rodea a la regla (File Formatting)

| Regla | Qué dice la política | Consecuencia práctica |
|---|---|---|
| Longitud de línea | apunta a **132** caracteres; **no recomienda pasar de 180** | el límite duro se mide con el script del apartado 5 |
| Indentación | **4 espacios**, nunca tabuladores; las líneas partidas llevan **4 más** | no se alinea a ojo |
| Fin de línea | **solo LF**; `CR` prohibido, suelto o con LF | nada de archivos guardados en Windows |
| Espacios finales | **ninguno**, tampoco dentro de cadenas multilínea (SQL) | los editores deben recortarlos al guardar |
| Fin de archivo | **sin líneas en blanco**; un **único** LF | `\n`, no `\n\n` ni `\n\n\n` |
| Operador de asignación | **uno o más** espacios **antes**, **exactamente uno después** | por eso Moodle alinea los `=` y no es un error de estilo |
| Nombres de archivo | palabras inglesas completas, cortas, **minúsculas**; `.php`, `.html`, `.js`, `.css` o `.xml` | `config-local.php` encaja |
| Clases | minúsculas con guiones bajos (`some_custom_class`); un artefacto por archivo | — |
| Funciones y métodos | minúsculas con guiones bajos; **visibilidad siempre declarada**; la llave **en la misma línea**; **sin espacio** entre el nombre y `(` | `function f($a)` sí, `function f ($a)` no |
| Sobrescritura | `#[\Override]` para marcar métodos que sobrescriben | el *sniff* lo usa para no exigir documentación duplicada |
| Variables | minúsculas y positivas (`allow`, no `prevent`); **sin** camelCase ni guiones bajos; globales en mayúsculas (`$CFG`, `$DB`, `$USER`…) | `$CFG->wwwroot` |
| Arrays | **sintaxis corta** `[]`, con coma final en las multilínea | — |
| Control de flujo | **siempre llaves**, `else if` (nunca `elseif`), espacios alrededor de operadores | — |
| `require` / `include` | `require(__DIR__ . '/config.php')` para el archivo de acceso; `require_once` para librerías; rutas absolutas con `$CFG->dirroot` | nada de `../` |
| Scripts con efectos | `defined('MOODLE_INTERNAL') \|\| die();` en la primera línea útil | protege de ejecuciones directas |
| Comentarios | PHPDoc para archivos, clases, funciones y constantes | ver apartado 3 |

## 3. La cabecera que exige todo archivo con PHP

Literal: *«All files that contain PHP code should contain, without any blank line after the php open tag, a
full GPL copyright statement at the top, plus a SEPARATE docblock right under it»* con `@package`
(**obligatorio**), `@category` (solo si todo el archivo es de una Core API), `@copyright` (**obligatorio**) y
`@license` (**obligatorio**).

Bloque completo, tal cual lo pide (y tal como está ahora en `config-local.php`):

```php
<?php
// This file is part of Moodle - https://moodle.org/
//
// Moodle is free software: you can redistribute it and/or modify
// it under the terms of the GNU General Public License as published by
// the Free Software Foundation, either version 3 of the License, or
// (at your option) any later version.
//
// Moodle is distributed in the hope that it will be useful,
// but WITHOUT ANY WARRANTY; without even the implied warranty of
// MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
// GNU General Public License for more details.
//
// You should have received a copy of the GNU General Public License
// along with Moodle. If not, see <https://www.gnu.org/licenses/>.

/**
 * Ajustes propios del entorno, separados de lo que escribe el instalador.
 *
 * Descripción larga del archivo, si hace falta.
 *
 * @package    moodle
 * @copyright  2026 Aj Fonts
 * @license    https://www.gnu.org/copyleft/gpl.html GNU GPL v3 or later
 */
```

Dos detalles que se olvidan:

- **No hay línea en blanco entre `<?php` y el comentario de licencia.** El comentario va pegado.
- El docblock es **separado**: primero la licencia, luego el bloque de documentación. No se mezclan.

## 4. Checklist mecánico

Lo que se puede comprobar sin ejecutar PHP, en el orden del documento:

1. El archivo empieza exactamente por `<?php`.
2. No hay ninguna etiqueta `?>`.
3. Solo saltos `LF` (ningún `CR`).
4. Termina en **un único** `\n`.
5. Ninguna línea con espacios o tabuladores al final.
6. Indentación con espacios, no tabuladores.
7. Ninguna línea de más de 132 caracteres.
8. Cabecera: bloque GPL + `@package`, `@copyright` y `@license`.

Lo demás (visibilidad de métodos, llaves, `[]`, PHPDoc de parámetros y retornos, tipos) exige el analizador
de verdad: es el apartado 7.

## 5. El comprobador del repositorio

`deploy/moodle/scripts/check-php-style.sh` implementa los ocho puntos anteriores sobre todos los `.php` del
repositorio o sobre uno concreto:

```bash
bash deploy/moodle/scripts/check-php-style.sh                        # todos
bash deploy/moodle/scripts/check-php-style.sh deploy/moodle/infra/config-local.php
```

Resultado actual del único PHP del repositorio:

```text
deploy/moodle/infra/config-local.php
  . etiqueta larga <?php al principio
  . sin etiqueta de cierre ?>
  . saltos de línea LF
  . termina en un solo LF
  . sin espacios al final de línea
  . indentación con espacios
  . ninguna línea supera 132 caracteres
  . cabecera GPL + @package, @copyright y @license

OK: los archivos cumplen las reglas mecánicas de la política de Moodle.
```

Y no es un colador: con un archivo mal escrito devuelve `exit 1` y marca cada fallo (se probó con una etiqueta
corta, un `?>` final, CRLF, espacios finales y sin cabecera).

## 6. Auditoría de `deploy/moodle/infra/config-local.php`

| Regla | Estado | Detalle |
|---|---|---|
| Etiqueta larga y sin cierre | ✅ | `<?php` arriba, sin `?>` |
| LF, un solo LF final, sin espacios finales | ✅ | comprobado byte a byte |
| ≤ 132 caracteres por línea | ✅ | ninguna línea llega |
| Indentación 4 espacios | ✅ | sin tabuladores |
| Asignaciones | ✅ | un espacio después del `=` y alineadas por la izquierda: la política permite **uno o más** espacios antes |
| `defined('MOODLE_INTERNAL') \|\| die()` | ✅ | **Excepción comprobada**: `config-local.php` se carga antes de `lib/setup.php`, así que usa `isset($CFG)`; en el resto de archivos se sigue la regla |
| Cabecera GPL + docblock con etiquetas | ✅ | **añadida el 03/12/2026**: antes solo había docblock y faltaban `@package`, `@copyright` y `@license` |
| Guarda de acceso directo | ✅ | `isset($CFG)` en vez de `defined('MOODLE_INTERNAL')`: el archivo se carga **antes** de `lib/setup.php` (ver aviso) |
| Nombres de archivo y variables | ✅ | `config-local.php`, `$CFG`, `$smtp`, `$noreply` |

**Un aviso que no es de estilo sino de vida o muerte del aula.** El `config-local.php` **tiene que cargarse
antes** de `lib/setup.php`, porque `sslproxy` y `reverseproxy` se usan durante el arranque
(`initialise_fullme()`); si se carga al final, llegan tarde y Moodle redirige en bucle. Y como en ese punto
`MOODLE_INTERNAL` todavía no existe, la guarda no puede ser `defined('MOODLE_INTERNAL')`: se comprueba `$CFG`,
que `config.php` ya ha creado. Las dos cosas se comprobaron en el despliegue del 03/12/2026.

## 7. El analizador oficial (y qué añade sobre el script)

El script del apartado 5 no sustituye al [PHP CodeSniffer de Moodle](https://moodledev.io/general/development/tools/phpcs):
solo mira el texto. El analizador oficial comprueba además visibilidad, PHPDoc, tipos, espacios en
operadores, orden de `use`, longitud de nombres, etc., y **corrige** buena parte de forma automática.

```bash
composer global config minimum-stability dev
composer global require moodlehq/moodle-cs
composer global show -l          # ver si hay actualizaciones
composer global update
```

Moodle publica dos conjuntos de reglas: `moodle` (el estándar) y `moodle-extra` (recomendado para código
nuevo). Para analizar:

```bash
phpcs -n --standard=moodle deploy/moodle/infra/config-local.php   # sin avisos, solo errores
phpcs --report=summary deploy/moodle/infra/config-local.php       # resumen
phpcbf --standard=moodle deploy/moodle/infra/config-local.php     # corrige lo automático
```

Si algún día hay un plugin en el repositorio, junto a su raíz:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ruleset name="MoodleCore">
  <rule ref="moodle" />
  <rule ref="moodle-extra" />
</ruleset>
```

## 8. Estado y pendientes

- [x] Regla de etiquetas PHP verificada en la fuente y documentada (apartado 1).
- [x] Cabecera GPL + docblock con etiquetas en `config-local.php`.
- [x] Comprobador mecánico con los ocho puntos y prueba negativa.
- [ ] Instalar `moodlehq/moodle-cs` en el equipo y pasar `phpcs --standard=moodle` al archivo.
- [ ] Decidir licencia del repositorio: el `@license` de la cabecera dice GPL v3 porque el archivo se monta
  dentro de una instalación Moodle (que ya es GPL). Si el repositorio adopta otra licencia, se cambia **solo
  esa línea**; el resto de la cabecera se queda.
- [ ] Si se escriben plugins, crear su `.phpcs.xml` y ejecutar `phpcs --standard=moodle-extra` en CI.

## Ver también

- [`moodle_redaccion_ui.md`](moodle_redaccion_ui.md): cómo se escriben los textos que lee el usuario (mensajes,
  palabras que se evitan, traducción) y la auditoría de los nuestros.
- [Getting started](https://moodledev.io/general/development/gettingstarted): entorno de desarrollo, mapeado en
  el apartado 1 de esa guía.
