#!/usr/bin/env bash
# Despliegue en el VPS, mismo patrón que scripts/provision-server.sh de Komanda.
#
#   DOMAIN=aula.tudominio.tld bash scripts/provision-server.sh
#   bash scripts/provision-server.sh          # sin dominio: <IP>.sslip.io (TLS real)
#
# Idempotente: se puede repetir. No toca infra/.env.prod si ya existe.
set -euo pipefail

APP_DIR="${APP_DIR:-/opt/moodle}"
REPO_URL="${REPO_URL:-https://github.com/avworks-formacion/ssce0110.git}"
BRANCH="${BRANCH:-main}"
PROXY_NETWORK="${PROXY_NETWORK:-infra_default}"

echo "==> 1/5 Código en $APP_DIR"
if [ ! -d "$APP_DIR/.git" ]; then
  mkdir -p "$APP_DIR"
  git clone --depth 1 --branch "$BRANCH" "$REPO_URL" "$APP_DIR"
else
  git -C "$APP_DIR" pull --ff-only
fi

BASE="$APP_DIR/deploy/moodle"
[ -d "$BASE/infra" ] || { echo "ERROR: no encuentro $BASE/infra"; exit 1; }
cd "$BASE"

echo "==> 2/5 Red del proxy ($PROXY_NETWORK)"
if docker network inspect "$PROXY_NETWORK" >/dev/null 2>&1; then
  echo "    OK: existe"
else
  echo "ERROR: la red '$PROXY_NETWORK' no existe."
  echo "  ¿Está Komanda levantado?   docker network ls | grep -i infra"
  echo "  Si tu red tiene otro nombre: PROXY_NETWORK=<red> bash scripts/provision-server.sh"
  exit 1
fi

echo "==> 3/5 Secretos (infra/.env.prod)"
if [ -f infra/.env.prod ]; then
  echo "    Ya existe (chmod $(stat -c '%a' infra/.env.prod)). No se toca."
  echo "    Para regenerar: rm infra/.env.prod y repetir."
else
  if [ -z "${DOMAIN:-}" ]; then
    IP="$(curl -fsS https://api.ipify.org || true)"
    [ -n "$IP" ] || { echo "ERROR: sin DOMAIN y sin salida a Internet."; exit 1; }
    DOMAIN="${IP}.sslip.io"
    echo "    Sin DOMAIN: usando $DOMAIN"
  fi
  ADMINPASS="$(openssl rand -base64 32 | tr -dc 'A-Za-z0-9' | cut -c1-20)"
  DBPASS="$(openssl rand -base64 32 | tr -dc 'A-Za-z0-9' | cut -c1-24)"
  ROOTPASS="$(openssl rand -base64 32 | tr -dc 'A-Za-z0-9' | cut -c1-24)"
  sed -e "s|aula.ejemplo.tld|${DOMAIN}|g" \
      -e "s|admin@ejemplo.tld|admin@${DOMAIN}|g" \
      -e "s|no-responder@ejemplo.tld|no-responder@${DOMAIN}|g" \
      -e "s|PROXY_NETWORK=infra_default|PROXY_NETWORK=${PROXY_NETWORK}|" \
      -e "s|cambiame-20-caracteres|${ADMINPASS}|" \
      -e "s|DB_PASSWORD=\"cambiame\"|DB_PASSWORD=\"${DBPASS}\"|" \
      -e "s|DB_ROOT_PASSWORD=\"cambiame-tambien\"|DB_ROOT_PASSWORD=\"${ROOTPASS}\"|" \
      infra/.env.prod.example > infra/.env.prod
  chmod 600 infra/.env.prod
  echo "    Generado. admin / ${ADMINPASS}"
  echo "    ANÓTALA: no se vuelve a mostrar (está en infra/.env.prod, 600)."
fi

echo "==> 4/5 Instalación de Moodle (código + CLI de instalación)"
bash scripts/install-moodle.sh

echo "==> 5/5 Levantando servicios"
docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod up -d
docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod ps

DOM="$(. infra/.env.prod; echo "$MOODLE_DOMAIN")"
cat <<EOF

Hecho. Falta el borde:
  1. Copia el bloque de Caddyfile.moodle al Caddyfile de Komanda
     (en /opt/komanda/infra/Caddyfile) y sustitúyelo por el dominio real.
  2. Recarga Caddy (no recarga solo el Caddyfile):
       cd /opt/komanda/infra && docker compose -f docker-compose.prod.yml \\
         --env-file .env.prod up -d --force-recreate caddy
  3. Comprueba:  curl -sI https://${DOM}
EOF
