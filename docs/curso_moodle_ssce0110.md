# Publicar el SSCE0110 en el aula: un curso por módulo

Cómo se pasa el material del repositorio al Moodle de `deploy/moodle`, con un **curso por módulo
formativo**, **solo para alumnado matriculado** y **ficheros que el alumnado pueda descargar**
(PDF, y HTML con su CSS dentro de una carpeta). El curso se mueve como **`.mbz`**: se prepara una vez y
se restaura las que haga falta.

Decisiones tomadas el 14/12/2026 (las cuatro preguntas del informe anterior):

| Decisión | Consecuencia técnica |
|---|---|
| **Un curso por módulo** (MF1442_3, MF1443_3, MF1444_3, MF1445_3, MF1446_3) | 5 cursos en una categoría por edición; el `.mbz` es de curso, no de sitio. PRL y MP0353 quedan fuera de esta tanda (apartado 9) |
| **Material para alumnado matriculado** | Curso **oculto** hasta que esté listo, visible después; **Auto-matriculación** como método; **sin acceso de invitados** (la portada ya exige sesión) |
| **Archivos descargables: PDF o HTML+CSS** | PDF → recurso **Archivo**; HTML con estilos → recurso **Carpeta** con el ZIP (o **Página** si se lee en el aula). Un HTML suelto como *Archivo* se descarga roto: sus rutas relativas y su CSS no viajan con él |
| **Se prepara un `.mbz` y se restaura** | `admin/cli/backup.php` lo genera, `admin/cli/restore_backup.php` lo restaura. **No se fabrica a mano**: el formato lo valida Moodle al restaurar |

**Fuentes** (consultadas el 14/12/2026, y verificadas contra la instalación real del VPS): el código
de Moodle en `public/version.php` (5.3.1+, `$version = 2026100501.02`), `admin/cli/backup.php`,
`admin/cli/restore_backup.php`, el script
[`../deploy/moodle/scripts/curso-moodle.sh`](../deploy/moodle/scripts/curso-moodle.sh) y el
despliegue de [`../deploy/moodle/README.md`](../deploy/moodle/README.md).

## 1. Un curso por módulo: nombres y ajustes

Todos van en una categoría por edición, **`SSCE0110 · 2026-2027`**. En Moodle 5.3 **no hay CLI para
categorías**: la vía normal es *Administración del sitio → Cursos → Gestionar cursos y categorías*
(`course/management.php`) y apuntar el **ID**, que es lo que pide `--categoryid` al restaurar.

Si no quieres depender de la interfaz, se crea con la API en un script de un solo uso:

```php
define('CLI_SCRIPT', true);
require('/var/www/html/config.php');
$cat = core_course_category::create([
    'name' => 'SSCE0110 · 2026-2027',
    'idnumber' => 'SSCE0110-2026-2027',
    'parent' => 0,
    'visible' => 1,
]);
echo $cat->id, "\n";
```

```bash
C="docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod"
$C exec -T -u 33:33 web php < crear_categoria.php    # imprime el id: 2
```

**En esta instalación ya está creada**: `id` **2**, `idnumber` `SSCE0110-2026-2027`, visible
(14/12/2026). Es el número que va en `--categoria=2`.

| Curso | `shortname` | `idnumber` | Ventana (CEFI) | Sesiones | Horas |
|---|---|---|---|---:|---:|
| Programación didáctica | `MF1442_3` | `SSCE0110-MF1442_3` | 24/11/2026 → 04/12/2026 | 9 | 60 |
| Materiales y recursos | `MF1443_3` | `SSCE0110-MF1443_3` | 09/12/2026 → 23/12/2026 | 11 | 90 |
| Impartición y tutorización | `MF1444_3` | `SSCE0110-MF1444_3` | 28/12/2026 → 22/01/2027 | 16 | 100 |
| Evaluación del aprendizaje | `MF1445_3` | `SSCE0110-MF1445_3` | 25/01/2027 → 04/02/2027 | 9 | 60 |
| Orientación y calidad | `MF1446_3` | `SSCE0110-MF1446_3` | 12/02/2027 → 18/02/2027 | 5 | 30 |

Ajustes comunes de cada curso (Ajustes → *Editar ajustes*):

| Ajuste | Valor | Por qué |
|---|---|---|
| Nombre completo | `MF1442_3 · Programación didáctica de acciones formativas` | Es el nombre que ve el alumnado en «Mis cursos» |
| Nombre corto | según la tabla | Se usa en la URL y en los comandos (`--curso=MF1442_3`) |
| Formato | **Temas** | Una sección por unidad didáctica |
| Número de secciones | 4–6 | Las UD más «Evaluación» y «Recursos» |
| Idioma | Español (es) | Fuerza los textos del aula en castellano |
| Visibilidad | **Oculto** al crear | Se publica al final (apartado 4) |
| Finalización | Activada | Permite seguimiento sin instalar nada |
| Fechas | Las de la ventana CEFI | Coherentes con el cronograma, no una estimación |

> **La segunda edición no reutiliza los `shortname`.** Moodle los exige únicos en todo el sitio: si
> repites curso en 2027-2028, el `.mbz` se restaura igual, pero el nombre corto se renombra al
> terminar la restauración (por ejemplo, `MF1442_3-2728`).

## 2. Qué va en cada sección

Cada módulo tiene material distinto. Esto es lo que hay **hoy** en el repositorio, mapeado a la
estructura del curso. Los módulos sin teoría propia se quedan en una sección hasta que exista.

### MF1442_3 · Programación didáctica (el único con material completo)

| Sección | Actividades y recursos | Ficheros del repositorio |
|---|---|---|
| **0 · Presentación** | Página «Cómo funciona el módulo» + Archivo PDF | `modulo_MF1442_3.html` |
| **UD 1** | Página con la teoría | `teoria_MF1442_3_UD1.html` |
| **UD 2** | Página + carpeta con las diapositivas | `teoria_MF1442_3_UD2.html`, `MF1442_3/diapositivas_UA2_MF1442_3.pdf`, `.pptx` |
| **UD 3** | Página + carpeta con la lámina y el cuadro de programación | `teoria_MF1442_3_UD3.html`, `MF1442_3/alineacion_constructiva.html`, `MF1442_3/cuadro_programacion_ejemplo.pdf`, `MF1442_3/plan_de_accion_objetivosMF1442_3.html` |
| **UD 4** | Página + Archivo PDF de la ficha de sesión | `teoria_MF1442_3_UD4.html`, `MF1442_3/ficha_sesion_salvaguardas.pdf`, `.html` |
| **Evaluación** | Cuestionario de 40 preguntas + Tarea «Programación didáctica» | Preguntas en `modulo_MF1442_3.html` (4.3); plantilla `MF1442_3/maquetacion_MF1442_3.docx`, `.pdf` |
| **Recursos** | Carpeta con todo lo descargable | `resumen_MF1442_3.html`, `MF1442_3/presentacion_demo_MF1442_3.pdf`, `.pptx`, `MF1442_3/certificados_profesionalidad_elegidos.pdf` |

### MF1443_3 · Materiales y recursos

| Sección | Contenido | Ficheros |
|---|---|---|
| **0 · Presentación** | Página con la ficha | `modulo_MF1443_3.html` |
| **UD 1** | Página + carpeta con el epígrafe ampliado y su presentación | `teoria_MF1443_3_UD1.html`, `MF1443_3/teoria_MF1443_3_1.2.2_parrafo.html`, `MF1443_3/presentacion_MF1443_3_1.2.2_parrafo.pptx`, `.pdf` |
| **UD 2** | Página | `teoria_MF1443_3_UD2.html` |
| **UD 3** | Página + carpeta con la presentación | `teoria_MF1443_3_UD3.html`, `MF1443_3/presentacion_MF1443_3_UD3.pptx`, `.pdf` |
| **Evaluación** | Tarea «Guía didáctica» + Tarea «Screencast» | Pendientes de material |

### MF1444_3, MF1445_3 y MF1446_3

Solo existe la ficha del módulo (`modulo_MF1444_3.html`, `modulo_MF1445_3.html`,
`modulo_MF1446_3.html`). Estructura mínima:

| Sección | Contenido |
|---|---|
| **Materiales** | Página con la ficha del módulo |
| **Evaluación** | Tarea del entregable clave (microclase, prueba con rúbrica, itinerario) |
| **Recursos** | Carpeta para lo que se añada durante el curso |

> Si hay que publicar antes de tener el material, se publica **la estructura con las secciones
> vacías y el curso oculto**. El alumnado no ve un curso a medias y tú no improvisas secciones a
> mitad de módulo.

### Cómo se suben los HTML con CSS

Tres opciones, y no sirven para lo mismo:

| Recurso | Cuándo | Qué pasa con el CSS |
|---|---|---|
| **Página** (`mod_page`) | El alumnado lee en el aula | Se pega el cuerpo y Moodle aplica su tema. Los estilos propios se pierden: sirve para texto, no para maquetas |
| **Carpeta** (`mod_folder`) | **Lo que se necesita: descarga** | Se sube un ZIP y Moodle lo descomprime. El HTML conserva su CSS y sus enlaces relativos. En las opciones de la carpeta: *Mostrar el contenido de la carpeta* → **Forzar descarga** |
| **Archivo** (`mod_resource`) | PDF, PPTX, ZIP de un solo fichero | El alumno descarga el fichero tal cual |

Los HTML del repositorio usan las fuentes del sistema; solo `portfolio.html`, la guía y el diario
tiran de Google Fonts, y sin red caen en las de respaldo. Las carpetas funcionan sin conexión.

## 3. El ciclo del `.mbz`, en orden

```text
autoría en el aula (1 curso)  →  exportar .mbz  →  archivar fuera del repo
                                       ↓
        restaurar en la categoría  →  ajustar la ficha  →  publicar  →  verificar
```

### 3.1 Autoría

Se construye **un** curso completo en la interfaz, con el alumnado matriculado **desactivado** y el
curso oculto. Es la parte que no se automatiza: decide secciones, tipos de actividad, fechas y
finalización, y eso es criterio pedagógico, no configuración.

Ese «oculto» importa después: la restauración copia la visibilidad del original, así que **exportar
desde un curso oculto es lo que hace que las copias nazcan ocultas**.

### 3.2 Exportar

```bash
cd /opt/moodle/deploy/moodle        # en el VPS
bash scripts/curso-moodle.sh exportar --curso=MF1442_3
```

Atajo equivalente, si el equipo donde trabajas trae `make`: `make cursos-exportar CURSO=MF1442_3`
(y `make cursos-listar` para ver ids y nombres cortos sin recordar el comando).

Hace tres cosas que a mano se olvidan: crea el directorio de destino **dentro** del contenedor
(`moodledata/tmp/cursos`, que es donde `www-data` puede escribir), lanza
`admin/cli/backup.php --destination=…`, y trae el `.mbz` al equipo comprobando que es un paquete
Moodle válido —ZIP o tar.gz, por los dos primeros bytes— y que contiene `moodle_backup.xml`.

El equivalente suelto, sin el script:

```bash
C="docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod"
$C exec -T -u 33:33 web mkdir -p /var/www/moodledata/tmp/cursos
$C exec -T -u 33:33 web chown 33:33 /var/www/moodledata/tmp/cursos
$C exec -T -u 33:33 web php admin/cli/backup.php \
  --courseshortname=MF1442_3 --destination=/var/www/moodledata/tmp/cursos
$C cp web:/var/www/moodledata/tmp/cursos/<nombre>.mbz ./MF1442_3.mbz
```

El nombre lo pone Moodle y **no se puede adivinar**. En esta instalación, con el sitio en español,
salió así:

```text
copia_de_seguridad-moodle2-course-3-MF1442_3-20261214-1013.mbz
└──── prefijo ────┘ └─ formato ─┘ └id┘ └ shortname ┘ └ fecha ┘
```

El prefijo es la cadena `backupfilename` traducida al idioma del sitio (en inglés sería `backup-…`) y
la marca final es la fecha y hora del backup: por eso el script recoge el último `.mbz` que aparece
en el destino en lugar de componer el nombre.

**El `.mbz` no es un ZIP con otra extensión.** Moodle empaqueta con `tar` y comprime con gzip salvo
que `$CFG->usezipbackups` esté activo; aquí no lo está, así que el fichero empieza por `1f 8b`, no
por `PK`. El restaurador acepta los dos formatos y la comprobación del script también: `od` para el
*magic number* y `tar -tzf` o `unzip -l` para el contenido.

**El `.mbz` no se versiona.** Va a `deploy/moodle/backups/cursos/`, que está en `.gitignore` junto
al resto de copias: lleva material del curso y, si se exportó con usuarios, datos de personas.

### 3.3 Restaurar

```bash
bash scripts/curso-moodle.sh importar --archivo=backups/cursos/MF1442_3.mbz --categoria=2
```

Con `make`, si está instalado: `make cursos-importar ARCHIVO=backups/cursos/MF1442_3.mbz CATEGORIA=2`.

Copia el `.mbz` al contenedor, se lo asigna a `www-data` (uid 33), lanza
`admin/cli/restore_backup.php --file=… --categoryid=…`, purga cachés y borra el temporal. Antes de
nada valida el fichero igual que al exportar. La salida termina con el id que ha quedado:
`== ID del curso restaurado: 4 ==`.

Sin el script:

```bash
C="docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod"
$C cp ./MF1442_3.mbz web:/tmp/curso.mbz
$C exec -T web chown 33:33 /tmp/curso.mbz
$C exec -T -u 33:33 web php admin/cli/restore_backup.php --file=/tmp/curso.mbz --categoryid=2
$C exec -T -u 33:33 web php admin/cli/purge_caches.php
```

La misma orden con `--courseid=5` restaura una **actividad** dentro de un curso existente.

**Qué trae y qué no trae la restauración.** Comprobado en esta instalación (14/12/2026) con dos
cursos de laboratorio, uno oculto y otro visible:

| Se copia | No se copia |
|---|---|
| Secciones, actividades, recursos y sus archivos | Matrículas, métodos de matriculación y bloques del curso |
| Nombre completo (`… copia 1`), nombre corto (`…_1`), fechas, formato y número de secciones | `idnumber`: la copia lo deja **vacío** |
| **La visibilidad del original**: curso oculto → copia oculta; curso visible → copia visible | Roles de administración y ajustes de sitio |

### 3.4 Ajustar la ficha de la copia

El CLI no deja un «Restaurando curso…» genérico: crea el curso y le aplica la ficha que trae el
`.mbz`. En el laboratorio, un curso `MF1442_3` se restauró como `MF1442_3_1`, con el nombre completo
acabado en «copia 1», las mismas fechas y **la misma visibilidad**.

Aun así hay que entrar en *Curso → Ajustes* y revisar, en este orden:

1. **Nombre completo y nombre corto** de la edición: `MF1442_3` y
   `MF1442_3 · Programación didáctica de acciones formativas`.
2. **`idnumber`** (`SSCE0110-MF1442_3`): se pierde en la restauración y es la clave para cruzar el
   aula con el expediente.
3. **Fechas**: las de la ventana CEFI del módulo, no las que traía el original.
4. **Visibilidad**: heredada del original; si exportaste desde un curso visible, la copia nace
   visible. Ocultar hasta terminar el apartado 4.

La restauración por interfaz (*Administración del sitio → Cursos → Restaurar curso*) sí permite
escribir nombre y categoría en el formulario antes de empezar: si prefieres no renombrar a mano, usa
esa vía y el `.mbz` se sube por el formulario (límite de 2 GB, ya configurado).

## 4. Publicar: visible y matriculable

Un curso oculto y sin método de matriculación es un curso que no existe para el alumnado. Los pasos,
en este orden:

1. **Contenido revisado.** Cada recurso abre, cada tarea tiene fecha, el cuestionario tiene
   intentos y calificación configurados.
2. **Método de matriculación.** *Curso → Participantes → Métodos de matriculación → Añadir método →
   Auto-matriculación*. Rol **Estudiante**; clave de matriculación opcional (si el aula es solo para
   el grupo, una clave evita altas ajenas); fechas del método, las de la ventana CEFI.
3. **Visibilidad.** *Curso → Ajustes → Visibilidad* → **Mostrar**. Antes de esto, el curso no
   aparece ni en «Mis cursos» de quien ya está matriculado.
4. **Invitados fuera.** *Administración del sitio → Plugins → Autenticación → Gestionar
   autenticaciones*: `Acceso de invitados` desactivado. La portada ya exige sesión; esto cierra la
   puerta de dentro.
5. **Categoría visible.** La categoría `SSCE0110 · 2026-2027` también tiene que estar visible, o el
   curso no aparece en la portada aunque el curso lo esté.
6. **Prueba real.** Se entra con una cuenta de alumnado (no con `admin`, que ve todo aunque esté
   oculto) y se comprueba el recorrido completo.

> `admin` **no sirve para probar**: ve cursos ocultos y se salta restricciones de acceso. Crea una
> cuenta de prueba matriculada con el rol Estudiante, o usa *Cambiar rol a…* y no te fíes del todo
> de esa vista.

## 5. Verificar después de publicar

```bash
C="docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod"
$C exec -T -u 33:33 web php admin/cli/purge_caches.php     # siempre tras restaurar
$C ps                                                       # db, web y cron arriba
$C logs --tail=30 cron                                      # sin errores ni bucles
$C exec -T web php -m | grep -Ei '^(zip|gd|intl|mbstring)$' # zip: carpetas; los .mbz van en tar.gz
```

Y en la interfaz, con la cuenta de prueba:

- [ ] El curso aparece en «Mis cursos» y en la portada.
- [ ] Cada PDF se descarga y se abre.
- [ ] Cada carpeta descarga el ZIP completo y el HTML conserva sus estilos.
- [ ] El cuestionario corrige y guarda la nota.
- [ ] La tarea acepta una entrega y el informe de finalización la refleja.
- [ ] Un curso oculto **no** aparece con la cuenta de alumnado.

## 6. Actualizar un módulo que ya está publicado

Aquí está la trampa que cuesta un curso entero: **restaurar sobre un curso existente no reemplaza,
añade**. `restore_backup.php --courseid=N` usa `TARGET_EXISTING_ADDING`, así que las secciones y
actividades se duplican; no hay opción de «reemplazar» en el CLI.

| Qué cambió | Cómo se actualiza |
|---|---|
| Un PDF, un HTML o una presentación | *Editar* el recurso y **reemplazar el archivo**. La actividad conserva su ID, su URL y la finalización del alumnado: es el camino correcto y no toca el `.mbz` |
| Texto de una página o de una tarea | Editar en el aula |
| Estructura (secciones nuevas, actividades nuevas) | Restaurar el `.mbz` nuevo **como curso aparte**, comprobar, y entonces decidir: mover actividades a mano o cambiar la visibilidad de un curso por la del otro |
| Curso entero rehecho | Restaurar como curso nuevo, matriculación al nuevo, ocultar el viejo (no lo borres hasta cerrar el módulo) |

Y una consecuencia del ciclo: **el `.mbz` es una foto, no un enlace**. Un curso ya restaurado no se
entera de que has vuelto a exportar el original.

## 7. Límites de esta instalación y problemas típicos

| Límite | Valor | Qué implica al publicar |
|---|---|---|
| Subida por la web | 2 GB (`upload_max_filesize`, `post_max_size` y `request_body` de Caddy, alineados) | Un `.mbz` mayor solo entra por CLI, que no pasa por la subida de PHP |
| `max_execution_time` | 300 s | Corta la subida y la restauración hechas **por la web**. Por CLI el límite práctico es la memoria, no el tiempo |
| `memory_limit` | 384 MB | Si una restauración muere con *out of memory*, se sube `MOODLE_MEM_LIMIT` y el `memory_limit` del `zz-moodle.ini`, y se recrean `web` y `cron` |
| Disco | 38 GB útiles (40 GB del CAX11), compartidos con Komanda | Sin vídeo propio en `moodledata`. Un screencast se enlaza por URL, no se sube |
| Cron | bucle de 60 s | Sin cron no hay correos, ni finalización, ni tareas programadas: `logs cron` es lo primero que se mira |

| Síntoma | Causa | Arreglo |
|---|---|---|
| `Destination directory does not exists or not writable` | El directorio no existe **dentro** del contenedor o no es de uid 33 | `mkdir -p` + `chown 33:33` (lo hace el script) |
| La copia se llama «… copia 1» y nace visible | La restauración hereda la ficha del original, visibilidad incluida | Renombrar en Ajustes; exportar siempre desde un curso oculto para que las copias nazcan ocultas |
| El `idnumber` desaparece tras restaurar | Moodle lo vacía al crear el curso nuevo (evita duplicados) | Volver a escribirlo en *Ajustes* |
| Restaura pero el alumnado no lo ve | Curso oculto **y** sin método de matriculación; a veces también categoría oculta | Apartado 4, en orden |
| Actividades duplicadas tras restaurar | `TARGET_EXISTING_ADDING` sobre un curso con contenido | Apartado 6: reemplazar el archivo, no restaurar encima |
| La carpeta se abre con el HTML sin estilos | Se subió el HTML como *Archivo* o se abrió desde el aula | Subirlo en **Carpeta** y activar *Forzar descarga* |
| `Sin permiso para escribir en el directorio temporal` | `moodledata` mal montado o permisos cambiados | `docker compose … exec -T web ls -ld /var/www/moodledata/temp` |
| Restauración con `Maximum execution time exceeded` | Se hizo por la web, no por CLI | Repetir con `restore_backup.php` |

## 8. Lo que no se publica

El repositorio es público y esta regla ya está escrita en `.gitignore`; el aula hereda la misma
frontera, porque un `.mbz` con material ajeno lo propaga sin dejar rastro en git:

- **Material del centro**: `MF1442_3/Diapositivas UA2 MF1442.pdf`, los tres PDF de la UA 3 y
  `MF1443_3/Evaluacion_MF1443_3.pdf`. No se suben al aula como propios.
- **Editorial**: manual comercial, muestras y solucionarios (`*muestra*.pdf`, `*.epub`).
- **Fotos y capturas de clase** (`MF1442_3/*.jpg`, `.png`): apuntes, no material.
- **Datos de personas**: nada de listados de alumnado, ni en el curso ni en el `.mbz`. Al exportar,
  deja *Incluir usuarios* desactivado salvo que sepas por qué lo activas.

## 9. Pendientes antes de la primera publicación

1. **PRL** (5 sesiones, 05/02 → 11/02) y **MP0353** (prácticas, 40 h, 25/02 → 12/03): ¿curso propio
   en la misma categoría o secciones dentro de un curso «SSCE0110 · transversal»? No hay material
   propio de ninguno de los dos, así que de momento se quedan fuera de la tanda de cinco.
2. **Clave de matriculación**: si el aula es solo para el grupo de CEFI, conviene una clave por
   curso; si se matricula a mano, no hace falta.
3. **Cuenta de prueba** matriculada como Estudiante, para no validar con `admin`.
4. **Contenido de MF1444_3, MF1445_3 y MF1446_3**: hoy solo existe la ficha. Los cursos se crean con
   la estructura y se publican cuando haya material.
5. **Quién publica**: la visibilidad del curso es un acto administrativo; el rol *Teacher* puede
   editar contenido, pero publicar y matricular debería quedar en *Manager* o administración.
