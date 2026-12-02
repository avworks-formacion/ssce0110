#!/usr/bin/env bash
# Diagnóstico de solo lectura: NO cambia nada. Comprueba lo que suele romper
# un Moodle en un VPS que ya tiene Komanda dentro.
#
#   bash preflight.sh
set -uo pipefail
BASE="$(cd "$(dirname "$0")" && pwd)"
ERRS=0
ok()   { echo "  OK    $*"; }
warn() { echo "  AVISO $*"; }
bad()  { echo "  FALLO $*"; ERRS=$((ERRS+1)); }

echo "== Docker"
docker --version 2>/dev/null && ok "docker" || bad "docker no disponible"
docker compose version >/dev/null 2>&1 && ok "plugin compose" || bad "falta docker-compose-plugin"

echo "== Red del proxy"
NET="${PROXY_NETWORK:-infra_default}"
if [ -f "$BASE/infra/.env.prod" ]; then
  NET="$(. "$BASE/infra/.env.prod" >/dev/null 2>&1; echo "${PROXY_NETWORK:-infra_default}")"
fi
docker network inspect "$NET" >/dev/null 2>&1 && ok "red $NET" || bad "red $NET no existe (¿Komanda caído?)"
if docker network inspect "$NET" >/dev/null 2>&1; then
  echo "  Contenedores en $NET:"
  docker network inspect "$NET" --format '{{range .Containers}}    · {{.Name}}{{println}}{{end}}'
fi

echo "== Puertos del borde"
if ss -tlnp 2>/dev/null | grep -qE ':80 .*docker|:443 .*docker|:80 .*caddy|:443 .*caddy'; then
  ok "80/443 en manos de Docker/Caddy"
else
  warn "nadie escucha en 80/443 como Docker (¿Caddy está arriba?)"
fi

echo "== Recursos"
free -h | awk 'NR<=3'
SWAP_MB=$(free -m | awk '/Swap:/ {print $2}')
[ "${SWAP_MB:-0}" -ge 1024 ] && ok "swap ${SWAP_MB} MB" || warn "swap ${SWAP_MB:-0} MB (Komanda pone 2 GB)"

AVAIL_MB=$(free -m | awk '/Mem:/ {print $7}')
[ "${AVAIL_MB:-0}" -ge 1200 ] && ok "RAM disponible ${AVAIL_MB} MB" \
  || warn "RAM disponible ${AVAIL_MB} MB: Moodle necesita ~1-1,5 GB en marcha"

DISK=$(df --output=pcent / | tail -1 | tr -dc '0-9')
[ "$DISK" -lt 70 ] && ok "disco al ${DISK}%" || warn "disco al ${DISK}% (moodledata + backups se suman)"

echo "== Secretos"
if [ -f "$BASE/infra/.env.prod" ]; then
  P=$(stat -c '%a' "$BASE/infra/.env.prod")
  [ "$P" = "600" ] && ok ".env.prod permisos 600" || warn ".env.prod con permisos $P (debería ser 600)"
else
  warn "aún no hay infra/.env.prod (normal antes de provision)"
fi

echo "== Logs de Docker"
if [ -f /etc/docker/daemon.json ]; then
  grep -q 'max-size' /etc/docker/daemon.json && ok "rotación por defecto en daemon.json" \
    || warn "daemon.json sin max-size (los logs pueden llenar los 40 GB)"
else
  warn "sin /etc/docker/daemon.json"
fi

echo
[ "$ERRS" -eq 0 ] && echo "Sin fallos bloqueantes." || echo "$ERRS fallo(s) bloqueante(s)."
exit "$ERRS"
