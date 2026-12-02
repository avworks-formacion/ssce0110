#!/usr/bin/env bash
# Instala el backup en /usr/local/sbin y su cron.d, igual que Komanda.
#   sudo scripts/install-backup-cron.sh
# Hora 47 3 (Komanda usa 17 3): no compiten por el disco a la misma hora.
set -euo pipefail

BASE="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$BASE/scripts/backup-moodle.sh"
[ -f "$SRC" ] || { echo "ERROR: falta $SRC"; exit 1; }

install -m 750 -o root -g root "$SRC" /usr/local/sbin/moodle-backup
install -d -m 700 /var/backups/moodle

printf 'SHELL=/bin/bash\nPATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin\n47 3 * * * root /usr/local/sbin/moodle-backup\n' \
  | tee /etc/cron.d/moodle-backup >/dev/null
chmod 644 /etc/cron.d/moodle-backup

echo "Instalado:"
echo "  /usr/local/sbin/moodle-backup"
echo "  /etc/cron.d/moodle-backup  (47 3 * * *)"
echo
echo "Primera copia ahora (recomendado):  sudo /usr/local/sbin/moodle-backup"
echo "Prueba de restauración:             ver README § Restaurar"
