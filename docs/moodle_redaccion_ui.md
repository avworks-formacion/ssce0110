# Textos de Moodle: guía de redacción y aplicación en el repositorio

Tercera pata de la documentación de Moodle que nos toca, después del [estilo PHP](estilo_moodle_php.md) y del
[despliegue](../deploy/moodle/README.md): **qué palabras se usan** en todo lo que lee una persona.

**Fuentes** (consultadas el 03/12/2026):

| Fuente | Para qué sirve | Estado en el repositorio |
|---|---|---|
| [Getting started](https://moodledev.io/general/development/gettingstarted) | Montar el entorno de desarrollo y contribuir | Mapeado en el apartado 2 |
| [Coding style](https://moodledev.io/general/development/policies/codingstyle) | Formato del código PHP | Resuelto en [`estilo_moodle_php.md`](estilo_moodle_php.md) |
| [Product writing guidelines](https://moodledev.io/general/category/product-writing-guidelines) | Textos que ve el usuario: principios, mensajes, accesibilidad | Este documento |
| [Style guide](https://moodledev.io/general/contentguidelines/styleguide) y sus hijas (*Grammar and mechanics*, *Word list*) | Mecánica y vocabulario | Resumido en los apartados 5 y 6 |

> **Aviso de idioma.** La guía de estilo de Moodle está escrita para **inglés australiano** y para el producto.
> Lo que se traslada a nuestro material en español son los **principios**, la **estructura de los mensajes** y
> la **lista de palabras**; la ortografía y la puntuación siguen la norma del español (coma decimal, fechas
> dd/mm/aaaa, «15 km» con espacio duro).

## 1. Del «getting started» a nuestro despliegue

La página pide siete cosas para desarrollar en Moodle. Así estamos:

| Lo que pide | Cómo lo tenemos | Falta |
|---|---|---|
| Cuenta en moodle.org y en GitHub, y Git instalado | Repositorio en GitHub y despliegue por `git` | — |
| Moodle en local con **moodle-docker** o **MDK** | `deploy/moodle/` levanta `moodlehq/moodle-php-apache:8.4-bookworm` + MariaDB con nuestro `docker-compose.prod.yml` y Caddy delante | nada: es equivalente, pero propio |
| Herramienta de base de datos (**adminer**) | MariaDB accesible por `docker compose exec` | adminer como servicio opcional |
| **Debugging** activado mientras se desarrolla | En producción va apagado (`$CFG->debug = 0`), que es lo correcto para el aula | un `config-local` de desarrollo con `$CFG->debug = (E_ALL \| E_STRICT)` y `debugdisplay = 1` |
| **Moodle PHP CodeSniffer** | Comprobador propio de reglas mecánicas (`scripts/check-php-style.sh`) | `composer global require moodlehq/moodle-cs` |
| **Moodle PHPdoc checker** | — | instalarlo |
| **Xdebug** (opcional) | — | opcional |

La página insiste en dos ideas que compartimos: **activar el debugging en desarrollo** y **resolver todos los
avisos**, porque un aviso es código que no hace lo que crees. Y una recomendación práctica: cuando quieras un
plugin, busca uno que ya haga algo parecido, léelo y **cita al autor original**.

## 2. Los cinco principios de redacción

| Principio | En la práctica | Mal → bien |
|---|---|---|
| **Sencillo** | Frases cortas, palabras de todos los días, sin jerga ni referencias culturales | «El módulo de matriculación ha experimentado una incidencia» → «No se ha podido matricular» |
| **Relevante** | Solo lo que la persona necesita para su tarea: ni más ni menos | Un aviso de error de 4 líneas con la traza de PHP → una línea de qué pasó |
| **Positivo** | Di qué **puede** hacer, no lo que no | «No puedes completar la sección hasta entregar la tarea» → «Para completar la sección, entrega la tarea final» |
| **Voz activa** | Sujeto que actúa | «La fecha la fija el profesor» (no «la fecha es fijada por el profesor») |
| **Inclusivo** | Sin estereotipos, sin lenguaje capacitista, sin género innecesario | «lista de comprobación» (no *sanity check*), «permitir» (no *lista blanca*) |

## 3. Cómo se escribe un mensaje

Un mensaje de Moodle tiene hasta tres piezas: **título** (se entiende solo, corto), **descripción** (qué pasó,
por qué y qué puede hacer) y **acción** (botón que resuelve, no que adorne).

Reglas que se llevan al español tal cual:

- **No se culpa a quien usa el sistema.** «La contraseña no puede estar vacía», no «no has escrito la contraseña».
- **Sin jerga ni códigos** salvo que el error lo tenga que resolver un desarrollador.
- **No se inventa la causa.** Si no se sabe, se dice que algo falló y qué hacer.
- **Si hay que reintentar, se concreta cuándo**: «en unos minutos», no «más tarde».
- **El botón repite el verbo** de la acción («Eliminar», no «Aceptar»).

| Situación | Mal | Bien |
|---|---|---|
| Credenciales | «Login failed» | «El usuario o la contraseña no son correctos. Inténtalo otra vez.» |
| Subida | «Couldn't upload file» | «El archivo pesa más de lo permitido (máximo 20 MB). Comprímelo y vuelve a subirlo.» |
| Cuota | «Something went wrong» | «Tu espacio de almacenamiento está lleno. Borra archivos antiguos o pide más espacio a la administración.» |
| Vacío | «No hay resultados» | «No hay resultados para “programación”. Prueba con otra palabra o quita los filtros.» |
| Confirmación | «¿Estás seguro?» | «¿Quieres eliminar el curso “MF1442_3”? Se borrarán sus tareas y calificaciones. Esta acción no se puede deshacer.» |

Los **mensajes de confirmación** se reservan para lo que tiene consecuencias o no se puede deshacer; los de
**éxito** dicen qué se ha hecho («La tarea se ha entregado»), no «Operación realizada con éxito».

## 4. Mecánica que sí se traslada

| Regla de la guía | Cómo se escribe en español |
|---|---|
| Rangos con la palabra «to», nunca con guion: *5 to 11* | «de 5 a 11» — el guion lo leen mal los lectores de pantalla |
| Numerales para casi todo; letras solo al empezar frase | «3 sesiones», «Tres sesiones» al inicio |
| Porcentaje con `%`, no «per cent» | «89 %» |
| Espacio duro entre cifra y unidad: *15 km* | «15 km», «60 h», «20 MB» |
| Cero delante del decimal: *0.75* | «0,75» (coma decimal, que es la norma del español) |
| Millones en palabras | «3 millones de usuarios» |
| Moneda delante | «300 €» |
| Fechas en frase: *3 November 2026*; numérica: *3/5/2026*; sin ordinales | «3 de noviembre de 2026»; «3/5/2026» |
| Horas siempre con minutos: *6:00 pm* | «18:00» en contexto español |
| *Sentence case* en títulos y botones | «Guardar cambios», no «Guardar Cambios» |
| Sin `&` para decir «y», salvo marca | «Rescue & power cycle» se respeta: es el nombre del botón de Hetzner |
| Sin exclamaciones múltiples; emojis con moderación | igual |

## 5. Palabras que hay que evitar

| Término | Por qué | Alternativa |
|---|---|---|
| **invalid** | No es inclusivo y se traduce mal de forma automática | «no válido», «incorrecto», «no son correctos» |
| **please** | Se reserva para lo que supone esfuerzo o cuando la culpa es del producto | Explica el beneficio: «Suscríbete para recibir novedades» |
| **sorry** | Disculparse no arregla nada | Da una salida: «Vuelve a intentarlo en unos minutos» |
| **see** (en la interfaz) | No todo el mundo ve | «ver», «mostrar» |
| **login** como verbo | Es sustantivo | «iniciar sesión» («login», una sola palabra, cuando es sustantivo) |
| **open source** | En inglés va en minúsculas | «código abierto», en español |
| **Moodle** a secas | Se añade el producto | «Moodle LMS», «Moodle Workplace», «MoodleCloud» |

## 6. Traducción: lo que de verdad nos afecta

- Los textos de la interfaz van **en inglés en el código** y se traducen en **AMOS**. No se tocan a mano en el
  servidor: la siguiente actualización los pisa.
- Cada cadena **se entiende sola**: nada de partir una frase en tres trozos para concatenarlos (la política de
  estilo lo prohíbe también en el código: *«Strings should not be designed for UI concatenation»*).
- Sin espacios al principio ni al final: rompen el traductor y la interfaz.
- Los datos variables entran por `{$a}`; el HTML, el mínimo imprescindible.
- El paquete `es` de la comunidad traduce el aula; nuestro material en español (fichas, guías, plantillas) es
  independiente y no se mezcla con él.

## 7. Auditoría de los textos visibles del repositorio

| Texto | Dónde | Veredicto | Acción |
|---|---|---|---|
| «Acceso directo no permitido» | `infra/config-local.php` | Decía qué impedía entrar, no qué hacer | **Cambiado**: «Este archivo se carga desde config.php y no se ejecuta directamente. Revisa el require del final de config.php.» |
| `ERROR: falta infra/.env.prod` | `install-moodle.sh`, `upgrade-moodle.sh` | Dice qué pasa, no cómo arreglarlo | Recomendado añadir la salida («copia `.env.prod.example`»); **no aplicado**: esos mensajes son contrato de los logs y del RUNBOOK |
| Prefijos `ERROR:` y `FALLO` | `scripts/*.sh` | Correctos y buscables en el log y en syslog | Se quedan |
| «Enable & power cycle», «Workers & Pages» | `DEPLOY.md`, `RUNBOOK.md` | `&` legítimo: nombres de botones de terceros | Se quedan |
| «firma inválida» (400) | `RUNBOOK.md` | Texto literal del proveedor, entre comillas | Se queda |
| Fechas `03/12/2026` | Toda la documentación | Formato familiar para el público español | Se quedan |

## 8. Checklist antes de publicar un texto

1. ¿Se entiende en una lectura, sin conocer el sistema?
2. ¿Dice qué puede hacer la persona, y no solo lo que ha fallado?
3. ¿Está en voz activa y sin jerga?
4. ¿Hay un solo mensaje por idea, sin frases concatenadas?
5. ¿Los porcentajes, unidades y fechas siguen el formato del apartado 4?
6. ¿Has evitado «inválido», «por favor» y «lo siento» cuando no toca?
7. ¿El botón repite el verbo de la acción y resuelve algo?
8. ¿Se entiende sin ver la pantalla? (lector de pantalla y traducción)
