#!/usr/bin/env bash
# Comprueba las reglas mecánicas de la política de estilo PHP de Moodle
# (https://moodledev.io/general/development/policies/codingstyle#php-tags) sobre
# los .php del repositorio. Es un filtro rápido: no sustituye al Moodle Code
# checker (phpcs con el estándar `moodle`) ni al Moodle PHPdoc checker.
#
# Uso:
#   bash deploy/moodle/scripts/check-php-style.sh              # todos los .php
#   bash deploy/moodle/scripts/check-php-style.sh ruta/uno.php # solo uno
#
# Sale con 1 si algún archivo incumple algo.
set -uo pipefail

MAXLINE=132   # el documento pide 132 y no recomienda pasar de 180
bad=0

fail() { printf '  x %s\n' "$1"; bad=1; }
ok()   { printf '  . %s\n' "$1"; }

check_file() {
    local f="$1" name long last2
    name="${f#./}"
    printf '\n%s\n' "$name"

    # 1. Etiqueta larga: el archivo debe empezar exactamente por <?php.
    if [ "$(head -c 5 "$f")" = "<?php" ]; then
        ok "etiqueta larga <?php al principio"
    else
        fail "no empieza por <?php (¿etiqueta corta <? o <?= ?)"
    fi

    # 2. Sin etiqueta de cierre: el ?> final mete whitespace y rompe cabeceras.
    if grep -q '?>' "$f"; then
        fail "contiene ?> (la política lo prohíbe al final del archivo)"
    else
        ok "sin etiqueta de cierre ?>"
    fi

    # 3. Solo saltos LF, nunca CR.
    if grep -q $'\r' "$f"; then
        fail "tiene retornos de carro (CRLF)"
    else
        ok "saltos de línea LF"
    fi

    # 4. Un único LF al final del archivo.
    if [ "$(tail -c 1 "$f" | xxd -p)" = "0a" ] && [ "$(tail -c 2 "$f" | xxd -p)" != "0a0a" ]; then
        ok "termina en un solo LF"
    else
        fail "no termina en un único LF (¿línea en blanco final o sin salto?)"
    fi

    # 5. Sin espacios ni tabuladores al final de línea.
    local trailing
    trailing=$(grep -c '[[:space:]]$' "$f")
    if [ "$trailing" -eq 0 ]; then
        ok "sin espacios al final de línea"
    else
        fail "$trailing línea(s) con espacios al final"
    fi

    # 6. Indentación con espacios, no tabuladores.
    if grep -q $'^\t' "$f"; then
        fail "usa tabuladores para indentar (son 4 espacios)"
    else
        ok "indentación con espacios"
    fi

    # 7. Longitud de línea.
    long=$(awk -v m="$MAXLINE" 'length > m {n++} END {print n + 0}' "$f")
    if [ "$long" -eq 0 ]; then
        ok "ninguna línea supera $MAXLINE caracteres"
    else
        fail "$long línea(s) superan $MAXLINE caracteres"
    fi

    # 8. Cabecera del archivo: GPL + docblock con @package, @copyright y @license.
    local missing=""
    grep -q 'GNU General Public License' "$f" || missing="$missing GPL"
    grep -q '@package' "$f"              || missing="$missing @package"
    grep -q '@copyright' "$f"            || missing="$missing @copyright"
    grep -q '@license' "$f"              || missing="$missing @license"
    if [ -z "$missing" ]; then
        ok "cabecera GPL + @package, @copyright y @license"
    else
        fail "falta en la cabecera:$missing"
    fi
}

if [ "$#" -gt 0 ]; then
    for f in "$@"; do check_file "$f"; done
else
    while IFS= read -r f; do check_file "$f"; done < <(find . -name '*.php' -not -path './.git/*' | sort)
fi

printf '\n'
if [ "$bad" -eq 0 ]; then
    echo "OK: los archivos cumplen las reglas mecánicas de la política de Moodle."
else
    echo "FALLO: revisa los puntos marcados con x."
fi
exit "$bad"
