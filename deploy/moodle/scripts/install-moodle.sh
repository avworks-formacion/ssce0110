#!/usr/bin/env bash
# Instalación de Moodle por CLI. Idempotente: si config.php ya existe, no reinstala.
# Lo llama provision-server.sh; también se puede ejecutar a mano.
set -euo pipefail

BASE="$(cd "$(dirname "$0")/.." && pwd)"
cd "$BASE"

[ -f infra/.env.prod ] || { echo "ERROR: falta infra/.env.prod"; exit 1; }
set -a; . infra/.env.prod; set +a

COMPOSE=(docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod)
SRC="$BASE/src/moodle"
BRANCH="${MOODLE_BRANCH:-MOODLE_503_STABLE}"
UID_WWW=33

echo "  -> Código de Moodle ($BRANCH) en $SRC"
if [ ! -d "$SRC/.git" ]; then
  git clone --depth 1 --branch "$BRANCH" https://github.com/moodle/moodle.git "$SRC"
else
  echo "     ya presente"
fi
# El contenedor corre como www-data (33): el bind mount debe ser suyo.
sudo chown -R "$UID_WWW:$UID_WWW" "$SRC"

echo "  -> Base de datos"
"${COMPOSE[@]}" up -d db
for i in $(seq 1 60); do
  if "${COMPOSE[@]}" exec -T db healthcheck.sh --connect --innodb_initialized >/dev/null 2>&1; then
    echo "     lista"
    break
  fi
  sleep 2
  [ "$i" = 60 ] && { echo "ERROR: MariaDB no arranca. Ver: docker compose logs db"; exit 1; }
done

# moodledata es volumen nombrado: dueño antes de instalar.
docker run --rm -v moodle_moodledata:/d alpine:3.20 \
  sh -c "chown -R $UID_WWW:$UID_WWW /d"

if [ -f "$SRC/config.php" ]; then
  echo "  -> config.php ya existe: se omite la instalación"
else
  echo "  -> Instalando en $MOODLE_WWWROOT"
  # --entrypoint php: el entrypoint de la imagen escribe en /usr/local/etc/php/conf.d
  # y, al correr como uid 33, falla con "Permission denied". Para CLI no hace falta.
  "${COMPOSE[@]}" run --rm -u "$UID_WWW:$UID_WWW" --entrypoint php web \
    admin/cli/install.php \
      --wwwroot="$MOODLE_WWWROOT" \
      --dataroot=/var/www/moodledata \
      --dbtype=mariadb \
      --dbhost=db \
      --dbname="$DB_NAME" \
      --dbuser="$DB_USER" \
      --dbpass="$DB_PASSWORD" \
      --fullname="$MOODLE_FULLNAME" \
      --shortname="$MOODLE_SHORTNAME" \
      --adminuser="$MOODLE_ADMIN_USER" \
      --adminpass="$MOODLE_ADMIN_PASS" \
      --adminemail="$MOODLE_ADMIN_EMAIL" \
      --lang=es \
      --non-interactive \
      --agree-license
fi

if ! sudo grep -q "config-local.php" "$SRC/config.php"; then
  echo "  -> Enganchando config-local.php ANTES de lib/setup.php"
  # Tiene que ir ANTES de setup.php: sslproxy y reverseproxy se usan durante el
  # arranque (initialise_fullme). Al final del archivo llegan tarde y no valen.
  # config.php lo crea el instalador como www-data (640): hace falta sudo.
  sudo sed -i "s|^require_once(__DIR__ . '/lib/setup.php');|// Ajustes del entorno (proxy, SMTP). Ver infra/config-local.php\nrequire(__DIR__ . '/config-local.php');\nrequire_once(__DIR__ . '/lib/setup.php');|" "$SRC/config.php"
fi
# config-local.php se monta en el compose (no se copia): solo se ajusta el dueño.
sudo chown "$UID_WWW:$UID_WWW" "$SRC/config.php"

echo "  -> Permisos y cachés"
"${COMPOSE[@]}" run --rm -u "$UID_WWW:$UID_WWW" --entrypoint php web admin/cli/purge_caches.php
