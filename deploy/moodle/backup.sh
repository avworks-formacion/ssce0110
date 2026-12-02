#!/usr/bin/env bash
# Copia de seguridad de Moodle: base de datos + moodledata, con rotación local.
# Pensado para cron en el host:  15 3 * * * /opt/moodle/backup.sh >> /var/log/moodle-backup.log 2>&1
set -euo pipefail
cd "$(dirname "$0")"
set -a; . ./.env; set +a

DEST="${BACKUP_DIR:-./backups}"
STAMP="$(date +%Y%m%d-%H%M%S)"
KEEP_DAYS="${BACKUP_KEEP_DAYS:-14}"
mkdir -p "$DEST"
DEST_ABS="$(cd "$DEST" && pwd)"

echo "[$(date -Is)] Backup Moodle -> $DEST_ABS"

# --- 1. Base de datos (consistente en caliente) ---
docker compose exec -T db mariadb-dump \
  -uroot -p"$DB_ROOT_PASSWORD" \
  --single-transaction --quick --routines --events \
  --default-character-set=utf8mb4 "$DB_NAME" \
  | gzip -9 > "$DEST_ABS/db-$STAMP.sql.gz"

# --- 2. moodledata (ficheros subidos: tareas, SCORM, imágenes, H5P) ---
docker run --rm \
  -v moodle_moodledata:/data:ro \
  -v "$DEST_ABS":/backup \
  alpine:3.20 tar czf "/backup/moodledata-$STAMP.tar.gz" -C /data .

# --- 3. Rotación local ---
find "$DEST_ABS" -maxdepth 1 -name 'db-*.sql.gz' -mtime "+$KEEP_DAYS" -delete
find "$DEST_ABS" -maxdepth 1 -name 'moodledata-*.tar.gz' -mtime "+$KEEP_DAYS" -delete

# --- 4. Fuera del VPS (imprescindible: un backup en el mismo disco no es backup) ---
if [ -n "${STORAGEBOX_USER:-}" ] && [ -n "${STORAGEBOX_HOST:-}" ]; then
  echo "==> Enviando a Storage Box de Hetzner (puerto 23)"
  rsync -az --delete -e "ssh -p 23 -o StrictHostKeyChecking=accept-new" \
    "$DEST_ABS/" "$STORAGEBOX_USER@$STORAGEBOX_HOST:moodle/"
else
  echo "AVISO: STORAGEBOX_USER/STORAGEBOX_HOST vacíos: la copia solo está en el VPS."
fi

echo "[$(date -Is)] Backup terminado"
ls -lh "$DEST_ABS" | tail -5

# ---------------------------------------------------------------------------
# RESTAURAR (resumen; ver README.md apartado 7)
#   gunzip < db-XXXX.sql.gz | docker compose exec -T db mariadb -uroot -p"$DB_ROOT_PASSWORD" "$DB_NAME"
#   docker run --rm -v moodle_moodledata:/data -v "$PWD/backups":/backup alpine \
#     sh -c 'rm -rf /data/* && tar xzf /backup/moodledata-XXXX.tar.gz -C /data && chown -R 33:33 /data'
# ---------------------------------------------------------------------------
