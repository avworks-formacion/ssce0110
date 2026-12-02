#!/usr/bin/env bash
# Actualización de Moodle en UNA pasada (patrón Komanda): backup → mantenimiento →
# código nuevo → upgrade por CLI → cachés → fuera mantenimiento.
#
#   ./scripts/upgrade-moodle.sh           # aborta si falla el backup
#   FORCE=1 ./scripts/upgrade-moodle.sh   # continúa aunque falle el backup (no recomendado)
set -euo pipefail

BASE="$(cd "$(dirname "$0")/.." && pwd)"
cd "$BASE"
[ -f infra/.env.prod ] || { echo "ERROR: falta infra/.env.prod"; exit 1; }
set -a; . infra/.env.prod; set +a

COMPOSE=(docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod)
SRC="$BASE/src/moodle"
BRANCH="${MOODLE_BRANCH:-MOODLE_503_STABLE}"
RUN=(-u 33:33 web php)

echo "==> 1/7 Backup previo"
if [ "$(id -u)" = "0" ]; then
  /usr/local/sbin/moodle-backup || { echo "ERROR: falló el backup."; [ "${FORCE:-0}" = "1" ] || exit 1; }
else
  echo "    AVISO: sin root no se puede respaldar /var/backups/moodle."
  echo "    Ejecuta antes: sudo /usr/local/sbin/moodle-backup"
  [ "${FORCE:-0}" = "1" ] || { echo "    Abortado (usa FORCE=1 para continuar)."; exit 1; }
fi

echo "==> 2/7 Modo mantenimiento"
"${COMPOSE[@]}" exec -T "${RUN[@]}" admin/cli/maintenance.php --enable

echo "==> 3/7 Código ($BRANCH)"
git -C "$SRC" fetch --depth 1 origin "$BRANCH"
git -C "$SRC" checkout -q FETCH_HEAD
git -C "$SRC" log --oneline -1
sudo chown -R 33:33 "$SRC"

# La imagen base trae PHP y Apache: `pull` recoge los parches de PHP.
# PULL=0 lo desactiva (si fijaste digest o quieres separar ambos cambios).
if [ "${PULL:-1}" = "1" ]; then
  echo "==> 4/7 Imagen base (PHP/Apache)"
  "${COMPOSE[@]}" pull web cron
else
  echo "==> 4/7 Imagen base: omitida (PULL=0)"
fi

echo "==> 5/7 Recrear web y cron con código e imagen nuevos"
"${COMPOSE[@]}" up -d --force-recreate web cron
"${COMPOSE[@]}" exec -T "${RUN[@]}" php -r 'echo "    PHP ", PHP_VERSION, "\n";'

echo "==> 6/7 Upgrade de base de datos"
"${COMPOSE[@]}" exec -T "${RUN[@]}" admin/cli/upgrade.php --non-interactive
"${COMPOSE[@]}" exec -T "${RUN[@]}" admin/cli/purge_caches.php

echo "==> 7/7 Fin de mantenimiento"
"${COMPOSE[@]}" exec -T "${RUN[@]}" admin/cli/maintenance.php --disable

"${COMPOSE[@]}" ps
echo "Hecho. Comprueba:  curl -sI $MOODLE_WWWROOT | head -1"
