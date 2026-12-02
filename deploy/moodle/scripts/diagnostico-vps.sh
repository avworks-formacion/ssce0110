#!/usr/bin/env bash
# Diagnóstico de SOLO LECTURA del VPS. No modifica nada, no imprime secretos.
# Uso (desde el portátil, si tienes el Host en ~/.ssh/config):
#   ssh -o BatchMode=yes <host> 'bash -s' < scripts/diagnostico-vps.sh > diag.txt
# Uso (en el servidor):
#   bash scripts/diagnostico-vps.sh
set -uo pipefail
line() { printf '\n===== %s =====\n' "$1"; }

line "sistema"
uname -srm; . /etc/os-release 2>/dev/null && echo "  $PRETTY_NAME"
uptime | sed 's/^/  /'
echo "  carga: $(cut -d' ' -f1-3 /proc/loadavg)"

line "memoria y swap"
free -h | sed 's/^/  /'

line "disco"
df -h / /var 2>/dev/null | sed 's/^/  /'
echo "  docker: $(docker system df --format '{{.Type}}={{.Size}}' 2>/dev/null | paste -sd' ')"

line "docker"
docker --version 2>/dev/null | sed 's/^/  /'
docker compose version 2>/dev/null | sed 's/^/  /'
echo "  contenedores:"
docker ps --format '  {{.Names}}\t{{.Status}}\t{{.Image}}' 2>/dev/null
echo "  redes:"
docker network ls --format '  {{.Name}}\t{{.Driver}}' 2>/dev/null
echo "  volúmenes:"
docker volume ls --format '  {{.Name}}' 2>/dev/null

line "puertos en escucha (¿quién tiene 80/443?)"
ss -tlnp 2>/dev/null | awk 'NR==1 || /LISTEN/' | sed 's/^/  /' | head -15

line "moodle (si existe el despliegue)"
BASE="${MOODLE_BASE:-/opt/moodle/deploy/moodle}"
if [ -d "$BASE" ]; then
  echo "  deploy: $BASE"
  if [ -f "$BASE/infra/.env.prod" ]; then
    echo "  .env.prod: permisos $(stat -c '%a %U:%G' "$BASE/infra/.env.prod")"
    echo "  claves presentes: $(grep -cE '^[A-Z_]+=' "$BASE/infra/.env.prod")"
  else
    echo "  .env.prod: NO existe (falta provision)"
  fi
  grep -qE '^MOODLE_WWWROOT=' "$BASE/infra/.env.prod" 2>/dev/null && \
    echo "  wwwroot: $(sed -n 's/^MOODLE_WWWROOT="\{0,1\}\([^"]*\).*/\1/p' "$BASE/infra/.env.prod")"
  [ -d "$BASE/src/moodle/.git" ] && echo "  código: $(git -C "$BASE/src/moodle" log --oneline -1)"
  docker ps --format '{{.Names}}' 2>/dev/null | grep -q '^moodle-web' && \
    echo "  PHP del contenedor: $(docker compose -f "$BASE/infra/docker-compose.prod.yml" \
      --env-file "$BASE/infra/.env.prod" exec -T web php -r 'echo PHP_VERSION;' 2>/dev/null)" || \
    echo "  contenedor web: no está corriendo"
else
  echo "  no hay despliegue en $BASE"
fi

line "backups"
ls -lh /var/backups/moodle 2>/dev/null | tail -5 | sed 's/^/  /' || echo "  sin /var/backups/moodle"
tail -3 /var/backups/moodle/backup.log 2>/dev/null | sed 's/^/  último: /'
ls /etc/cron.d/moodle-backup 2>/dev/null | sed 's/^/  cron: /'

line "salud de komanda (solo lectura)"
docker ps --format '{{.Names}}\t{{.Status}}' 2>/dev/null | grep -i infra | sed 's/^/  /'

line "avisos del sistema"
systemctl is-active unattended-upgrades 2>/dev/null | sed 's/^/  unattended-upgrades: /'
systemctl is-active fail2ban 2>/dev/null | sed 's/^/  fail2ban: /'
ufw status 2>/dev/null | head -6 | sed 's/^/  /'
journalctl -t moodle-backup -n 3 --no-pager 2>/dev/null | sed 's/^/  /'

line "fin (nada modificado)"
