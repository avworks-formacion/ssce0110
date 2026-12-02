#!/usr/bin/env bash
# Backup de Moodle con el patrón de Komanda: escribir en temporal, VERIFICAR y
# solo entonces renombrar. Si algo falla, deja FALLO en el log y en syslog.
#
# Instalación:  sudo scripts/install-backup-cron.sh   (lo deja en /usr/local/sbin/moodle-backup)
# Manual:       sudo /usr/local/sbin/moodle-backup
set -uo pipefail

# Cuando corre desde /usr/local/sbin no hay ../infra: se usa el deploy fijo.
BASE="$(cd "$(dirname "$0")/.." 2>/dev/null && pwd || true)"
[ -n "${BASE:-}" ] && [ -f "$BASE/infra/.env.prod" ] || BASE="${MOODLE_BASE:-/opt/moodle/deploy/moodle}"
[ -f "$BASE/infra/.env.prod" ] || { echo "ERROR: no encuentro $BASE/infra/.env.prod"; exit 1; }
set -a; . "$BASE/infra/.env.prod"; set +a

DEST="${MOODLE_BACKUP_DIR:-/var/backups/moodle}"
DIAS="${MOODLE_BACKUP_DIAS:-30}"
STAMP="$(date +%Y%m%d-%H%M%S)"
COMPOSE=(docker compose -f "$BASE/infra/docker-compose.prod.yml" --env-file "$BASE/infra/.env.prod")

mkdir -p "$DEST" && chmod 700 "$DEST"
LOG="$DEST/backup.log"
log() { echo "[$(date -Is)] $*" | tee -a "$LOG" >&2; logger -t moodle-backup "$*" 2>/dev/null || true; }
fail() { log "FALLO: $*"; rm -f "$DEST"/.tmp-* 2>/dev/null; exit 1; }

log "Inicio backup Moodle (destino $DEST)"

# --- 1. Base de datos -------------------------------------------------------
TMPDB="$DEST/.tmp-db-$STAMP"
"${COMPOSE[@]}" exec -T db mariadb-dump \
  -uroot -p"$DB_ROOT_PASSWORD" \
  --single-transaction --quick --routines --events \
  --default-character-set=utf8mb4 "$DB_NAME" 2>/dev/null \
  | gzip -9 > "$TMPDB" || fail "mariadb-dump"

gzip -t "$TMPDB" 2>/dev/null || fail "el dump no descomprime (gzip -t)"
zcat "$TMPDB" | tail -5 | grep -q "Dump completed" || fail "el dump está truncado (sin 'Dump completed')"
SIZE_DB=$(stat -c%s "$TMPDB")
[ "$SIZE_DB" -gt 10000 ] || fail "dump sospechosamente pequeño ($SIZE_DB bytes)"
mv "$TMPDB" "$DEST/moodle-db-$STAMP.sql.gz"
log "BD OK: $(numfmt --to=iec "$SIZE_DB")"

# --- 2. moodledata (entregas, SCORM, H5P, imágenes) -------------------------
TMPDATA="$DEST/.tmp-data-$STAMP"
docker run --rm -v moodle_moodledata:/data:ro -v "$DEST":/backup alpine:3.20 \
  tar czf "/backup/$(basename "$TMPDATA")" -C /data . 2>/dev/null \
  || fail "tar de moodledata"
tar -tzf "$TMPDATA" >/dev/null 2>&1 || fail "el tar de moodledata no se puede leer"
mv "$TMPDATA" "$DEST/moodle-data-$STAMP.tar.gz"
log "moodledata OK: $(numfmt --to=iec "$(stat -c%s "$DEST/moodle-data-$STAMP.tar.gz")")"

# --- 3. Rotación -----------------------------------------------------------
find "$DEST" -maxdepth 1 -name 'moodle-db-*.sql.gz'  -mtime "+$DIAS" -delete
find "$DEST" -maxdepth 1 -name 'moodle-data-*.tar.gz' -mtime "+$DIAS" -delete

# --- 4. Fuera del servidor (opcional pero recomendado) ---------------------
# MOODLE_OFFSITE_RSYNC="u123456@u123456.your-storagebox.de:moodle"  (+ puerto 23)
if [ -n "${MOODLE_OFFSITE_RSYNC:-}" ]; then
  if rsync -az -e "ssh -p ${MOODLE_OFFSITE_PORT:-23} -o StrictHostKeyChecking=accept-new" \
       "$DEST"/moodle-*"$STAMP"* "$MOODLE_OFFSITE_RSYNC"/ 2>>"$LOG"; then
    log "Offsite OK"
  else
    log "AVISO: fallo el envío offsite (el backup local existe)"
  fi
else
  log "AVISO: MOODLE_OFFSITE_RSYNC sin definir: la copia solo está en este servidor"
fi

log "Fin backup Moodle"
