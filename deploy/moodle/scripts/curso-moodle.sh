#!/usr/bin/env bash
# Curso a curso: listar, exportar a .mbz y restaurar desde .mbz.
#
# Por qué existe: `admin/cli/backup.php` y `admin/cli/restore_backup.php` son la
# vía repetible para mover un curso entre aulas, pero entre medias hay tres
# detalles que se olvidan y hacen perder media hora: el directorio de destino
# tiene que existir DENTRO del contenedor, el fichero lo escribe www-data (uid 33)
# y el nombre que genera Moodle lleva la fecha, así que no se puede adivinar.
# Esto lo hace en un paso y verifica el .mbz antes de darlo por bueno.
#
# El .mbz no es un ZIP con otra extensión: Moodle empaqueta en tar.gz salvo que
# $CFG->usezipbackups esté activo. El script acepta y comprueba los dos formatos.
#
# Uso:
#   bash scripts/curso-moodle.sh listar
#   bash scripts/curso-moodle.sh exportar --curso=MF1442_3
#   bash scripts/curso-moodle.sh exportar --curso=7 --salida=/tmp
#   bash scripts/curso-moodle.sh importar --archivo=backups/cursos/x.mbz --categoria=2
#   bash scripts/curso-moodle.sh importar --archivo=x.mbz --curso=5     (una actividad)
#
# Con DRY=1 imprime los comandos y no toca nada:
#   DRY=1 bash scripts/curso-moodle.sh listar
#
# Destino por defecto: deploy/moodle/backups/cursos (gitignored, junto al resto
# de copias). Los .mbz NO se versionan: llevan material del curso y, si se
# exportaron con usuarios, datos de personas.
set -uo pipefail

BASE="$(cd "$(dirname "$0")/.." 2>/dev/null && pwd || true)"
[ -n "${BASE:-}" ] && [ -f "$BASE/infra/.env.prod" ] || BASE="${MOODLE_BASE:-/opt/moodle/deploy/moodle}"
[ -f "$BASE/infra/.env.prod" ] || { echo "ERROR: no encuentro $BASE/infra/.env.prod"; exit 1; }
set -a; . "$BASE/infra/.env.prod"; set +a

COMPOSE=(docker compose -f "$BASE/infra/docker-compose.prod.yml" --env-file "$BASE/infra/.env.prod")
DEST="${MOODLE_CURSO_DIR:-$BASE/backups/cursos}"

# Dentro del contenedor: moodledata está montado ahí y es el único sitio donde
# uid 33 puede escribir sin pelearse con los permisos de la imagen.
DATADIR=/var/www/moodledata
EXPORT="$DATADIR/tmp/cursos"
IMPORT=/tmp/curso-moodle.mbz

say() { printf '%s\n' "$*"; }
die() { printf 'ERROR: %s\n' "$*" >&2; exit 1; }
run() {
    if [ "${DRY:-0}" = "1" ]; then
        local a
        printf '  +'
        for a in "$@"; do
            case "$a" in
                *[[:space:]]*) printf " '%s'" "$a" ;;
                *)             printf ' %s' "$a" ;;
            esac
        done
        printf '\n'
        return 0
    fi
    "$@"
}

# Moodle rechaza el backup si el destino no existe o no es de uid 33.
preparar_export() {
    run "${COMPOSE[@]}" exec -T web mkdir -p "$EXPORT" || die "no puedo crear $EXPORT"
    run "${COMPOSE[@]}" exec -T web chown 33:33 "$EXPORT" || die "no puedo dar $EXPORT a www-data"
}

# Un .mbz es un paquete de Moodle: ZIP si $CFG->usezipbackups está activo y
# tar.gz en el resto de los casos (el que usa esta instalación). Se detecta por
# los dos primeros bytes y se comprueba que lleve el moodle_backup.xml que
# espera el restaurador.
verificar_mbz() {
    local f="$1" marca tam tipo=""
    [ -f "$f" ] || die "no existe $f"
    tam=$(stat -c%s "$f")
    [ "$tam" -gt 1000 ] || die "$f pesa $tam bytes: está vacío o truncado"
    marca=$(od -An -tx1 -N2 "$f" | tr -d ' \n')
    case "$marca" in
        504b) tipo="zip" ;;
        1f8b) tipo="tar.gz" ;;
        *)    die "$f no es un .mbz: empieza por 0x$marca (esperaba 504b ZIP o 1f8b gzip)" ;;
    esac
    if [ "$tipo" = "zip" ]; then
        if command -v unzip >/dev/null 2>&1; then
            unzip -l "$f" 2>/dev/null | grep -q 'moodle_backup.xml' \
                || die "$f no contiene moodle_backup.xml: no es un backup de curso"
        fi
    elif command -v tar >/dev/null 2>&1; then
        tar -tzf "$f" 2>/dev/null | grep -q 'moodle_backup.xml' \
            || die "$f no contiene moodle_backup.xml: no es un backup de curso"
    fi
    say "OK: $(basename "$f") · $(numfmt --to=iec "$tam") · $tipo"
}

ayuda() {
    # Imprime el bloque «Uso:» de la cabecera sin depender de números de línea.
    awk '/^# Uso:/{p=1; next} p && /^# *$/{exit} p{sub(/^# ?/, ""); print}' "$0"
    cat <<'EOL'

Subcomandos:
    listar                          cursos con id, categoría, visibilidad y nombre
    exportar --curso=SHORTNAME|ID   crea el .mbz y lo trae al equipo
             [--salida=DIR]         destino local (por defecto backups/cursos)
    importar --archivo=RUTA         restaura un .mbz
             --categoria=ID         como curso nuevo en esa categoría
             --curso=ID             o como actividad dentro de ese curso
EOL
}

cmd_listar() {
    # El código PHP va entre comillas simples a propósito: `$DB` lo expande PHP.
    # shellcheck disable=SC2016
    run "${COMPOSE[@]}" exec -T -u 33:33 web php -r '
define("CLI_SCRIPT", true);
require("/var/www/html/config.php");
$rows = $DB->get_records("course", null, "category ASC, sortorder ASC",
    "id, category, shortname, fullname, visible");
printf("%-5s %-5s %-4s %s\n", "ID", "CAT", "VIS", "CURSO");
foreach ($rows as $r) {
    printf("%-5d %-5d %-4s %s\n", $r->id, $r->category,
        empty($r->visible) ? "no" : "si", $r->shortname . " · " . $r->fullname);
}'
}

cmd_exportar() {
    local curso="" salida="$DEST" flag nuevo nombre
    for arg in "$@"; do
        case "$arg" in
            --curso=*)  curso="${arg#*=}" ;;
            --salida=*) salida="${arg#*=}" ;;
            *) die "opción no reconocida: $arg" ;;
        esac
    done
    [ -n "$curso" ] || die "falta --curso=SHORTNAME o --curso=ID"
    # 7 es un id; MF1442_3 no lo es.
    case "$curso" in
        ''|*[!0-9]*) flag="--courseshortname=$curso" ;;
        *)           flag="--courseid=$curso" ;;
    esac

    run mkdir -p "$salida" || die "no puedo crear $salida"
    say "Exportando $curso a .mbz"
    preparar_export
    run "${COMPOSE[@]}" exec -T -u 33:33 web \
        php admin/cli/backup.php "$flag" "--destination=$EXPORT" \
        || die "el backup falló; revisa la salida de arriba"

    if [ "${DRY:-0}" = "1" ]; then
        say "  (dry) se copiaría el .mbz más reciente de $EXPORT a $salida"
        return 0
    fi

    nuevo=$("${COMPOSE[@]}" exec -T web sh -c "ls -t $EXPORT/*.mbz 2>/dev/null | head -1" | tr -d '\r')
    [ -n "$nuevo" ] || die "no hay ningún .mbz en $EXPORT; el backup no llegó a escribirlo"
    nombre=$(basename "$nuevo")

    run "${COMPOSE[@]}" cp "web:$nuevo" "$salida/$nombre" || die "no puedo copiar $nuevo al equipo"
    verificar_mbz "$salida/$nombre"
    # moodledata crece con cada export: el .mbz ya está fuera, aquí no hace falta.
    run "${COMPOSE[@]}" exec -T -u 33:33 web rm -f "$nuevo"
    say "Guardado en $salida/$nombre"
}

cmd_importar() {
    local archivo="" categoria="" curso=""
    local -a args
    for arg in "$@"; do
        case "$arg" in
            --archivo=*)   archivo="${arg#*=}" ;;
            --categoria=*) categoria="${arg#*=}" ;;
            --curso=*)     curso="${arg#*=}" ;;
            *) die "opción no reconocida: $arg" ;;
        esac
    done
    [ -n "$archivo" ] || die "falta --archivo=RUTA"
    [ -f "$archivo" ] || die "no existe $archivo"
    [ -n "$categoria" ] || [ -n "$curso" ] \
        || die "falta --categoria=ID (curso nuevo) o --curso=ID (actividad dentro de un curso)"

    verificar_mbz "$archivo"
    args=(--file="$IMPORT")
    [ -n "$categoria" ] && args+=(--categoryid="$categoria")
    [ -n "$curso" ] && args+=(--courseid="$curso")

    say "Copiando $(basename "$archivo") al contenedor"
    run "${COMPOSE[@]}" cp "$archivo" "web:$IMPORT" || die "no puedo copiar el .mbz al contenedor"
    run "${COMPOSE[@]}" exec -T web chown 33:33 "$IMPORT" || die "no puedo dar el .mbz a www-data"

    say "Restaurando"
    run "${COMPOSE[@]}" exec -T -u 33:33 web php admin/cli/restore_backup.php "${args[@]}" \
        || die "la restauración falló; revisa la salida de arriba"
    run "${COMPOSE[@]}" exec -T -u 33:33 web php admin/cli/purge_caches.php
    run "${COMPOSE[@]}" exec -T web rm -f "$IMPORT"

    cat <<'EOL'

El curso restaurado no llega en blanco: hereda la ficha del original y le añade
sufijo («… copia 1», nombre corto «…_1»), con las mismas fechas y la misma
visibilidad que el curso de origen. El idnumber se queda vacío. Termina en la
interfaz:

  1. Curso → Ajustes: nombre, nombre corto, idnumber, fechas y visibilidad.
  2. Participantes → Métodos de matriculación: añade Auto-matriculación.
  3. Entra con una cuenta de alumnado de prueba antes de avisar al grupo.
EOL
}

CMD="${1:-ayuda}"
[ $# -gt 0 ] && shift
case "$CMD" in
    listar)          cmd_listar "$@" ;;
    exportar)        cmd_exportar "$@" ;;
    importar)        cmd_importar "$@" ;;
    ayuda|-h|--help) ayuda ;;
    *) die "subcomando no reconocido: $CMD (prueba: ayuda)" ;;
esac
