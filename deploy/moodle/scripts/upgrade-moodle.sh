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

echo "==> 1/6 Backup previo"
if [ "$(id -u)" = "0" ]; then
  /usr/local/sbin/moodle-backup || { echo "ERROR: falló el backup."; [ "${FORCE:-0}" = "1" ] || exit 1; }
else
  echo "    AVISO: sin root no se puede respaldar /var/backups/moodle."
  echo "    Ejecuta antes: sudo /usr/local/sbin/moodle-backup"
  [ "${FORCE:-0}" = "1" ] || { echo "    Abortado (usa FORCE=1 para continuar)."; exit 1; }
fi

echo "==> 2/6 Modo mantenimiento"
"${COMPOSE[@]}" exec -T "${RUN[@]}" admin/cli/maintenance.php --enable

echo "==> 3/6 Código ($BRANCH)"
git -C "$SRC" fetch --depth 1 origin "$BRANCH"
git -C "$SRC" checkout -q FETCH_HEAD
git -C "$SRC" log --oneline -1
sudo chown -R 33:33 "$SRC"

echo "==> 4/6 Recrear web y cron con el código nuevo"
"${COMPOSE[@]}" up -d --force-recreate web cron

echo "==> 5/6 Upgrade de base de datos"
"${COMPOSE[@]}" exec -T "${RUN[@]}" admin/cli/upgrade.php --non-interactive
"${COMPOSE[@]}" exec -T "${RUN[@]}" admin/cli/purge_caches.php

echo "==> 6/6 Fin de mantenimiento"
"${COMPOSE[@]}" exec -T "${RUN[@]}" admin/cli/maintenance.php --disable

"${COMPOSE[@]}" ps
echo "Hecho. Comprueba:  curl -sI $MOODLE_WWWROOT | head -1"
