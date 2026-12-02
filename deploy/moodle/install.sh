#!/usr/bin/env bash
# Instalación de Moodle 5.3 LTS sobre Docker, para convivir con otros proyectos.
# Idempotente: si ya hay código, no lo vuelve a clonar; si ya está instalado,
# no reinstala (para eso usar --force, con cuidado).
set -euo pipefail
cd "$(dirname "$0")"

# ---------------------------------------------------------------------------
# 0. Comprobaciones
# ---------------------------------------------------------------------------
[ -f .env ] || { echo "ERROR: falta .env (copia .env.example y rellénalo)."; exit 1; }
set -a; . ./.env; set +a

compose() { docker compose "$@"; }

command -v docker >/dev/null || { echo "ERROR: falta docker."; exit 1; }
docker compose version >/dev/null 2>&1 || {
  echo "ERROR: falta el plugin 'docker compose'."
  echo "  Ubuntu/Debian: sudo apt install docker-compose-plugin"
  exit 1
}

: "${MOODLE_WWWROOT:?define MOODLE_WWWROOT en .env}"
: "${DB_NAME:?define DB_NAME en .env}"
: "${DB_USER:?define DB_USER en .env}"
: "${DB_PASSWORD:?define DB_PASSWORD en .env}"
: "${MOODLE_ADMIN_PASS:?define MOODLE_ADMIN_PASS en .env}"

BRANCH="${MOODLE_BRANCH:-MOODLE_503_STABLE}"
UID_WWW=33   # www-data dentro de la imagen (php:apache)

# ---------------------------------------------------------------------------
# 1. Código de Moodle (rama estable LTS)
# ---------------------------------------------------------------------------
if [ ! -d moodle/.git ]; then
  echo "==> Clonando Moodle ($BRANCH)"
  git clone --depth 1 --branch "$BRANCH" https://github.com/moodle/moodle.git moodle
else
  echo "==> Código ya presente; se omite el clonado"
fi

# El contenedor corre como www-data (33): el bind mount debe ser suyo.
echo "==> Ajustando permisos del código (uid $UID_WWW)"
sudo chown -R "$UID_WWW:$UID_WWW" moodle

# ---------------------------------------------------------------------------
# 2. Base de datos y caché
# ---------------------------------------------------------------------------
echo "==> Arrancando db y redis"
compose up -d db redis

echo "==> Esperando a que MariaDB esté lista"
for i in $(seq 1 60); do
  if compose exec -T db healthcheck.sh --connect --innodb_initialized >/dev/null 2>&1; then
    break
  fi
  sleep 2
  [ "$i" = 60 ] && { echo "ERROR: MariaDB no arranca. Revisa: docker compose logs db"; exit 1; }
done

# moodledata es un volumen nombrado: hay que darle dueño antes de instalar.
docker run --rm -v moodle_moodledata:/d alpine:3.20 \
  sh -c "chown -R $UID_WWW:$UID_WWW /d"

# ---------------------------------------------------------------------------
# 3. Instalación (solo la primera vez)
# ---------------------------------------------------------------------------
if [ -f moodle/config.php ]; then
  echo "==> config.php ya existe: se omite la instalación"
else
  echo "==> Instalando Moodle en $MOODLE_WWWROOT"
  compose run --rm -u "$UID_WWW:$UID_WWW" moodle \
    php admin/cli/install.php \
      --wwwroot="$MOODLE_WWWROOT" \
      --dataroot=/var/www/moodledata \
      --dbtype=mariadb \
      --dbhost=db \
      --dbname="$DB_NAME" \
      --dbuser="$DB_USER" \
      --dbpass="$DB_PASSWORD" \
      --fullname="${MOODLE_FULLNAME:-Moodle}" \
      --shortname="${MOODLE_SHORTNAME:-Moodle}" \
      --adminuser="${MOODLE_ADMIN_USER:-admin}" \
      --adminpass="$MOODLE_ADMIN_PASS" \
      --adminemail="${MOODLE_ADMIN_EMAIL:-admin@example.com}" \
      --lang=es \
      --non-interactive \
      --agree-license
fi

# ---------------------------------------------------------------------------
# 4. Enganchar config-local.php (idempotente)
# ---------------------------------------------------------------------------
if ! grep -q "config-local.php" moodle/config.php; then
  echo "==> Añadiendo require de config-local.php a config.php"
  printf "\n// Ajustes del entorno (proxy, SMTP, Redis). Ver deploy/moodle/config-local.php\nrequire(__DIR__ . '/config-local.php');\n" \
    >> moodle/config.php
  sudo chown "$UID_WWW:$UID_WWW" moodle/config.php
fi

# ---------------------------------------------------------------------------
# 5. Arranque completo
# ---------------------------------------------------------------------------
echo "==> Levantando la pila"
compose up -d

echo "==> Ejecutando el cron una vez para calentar tareas"
compose exec -T -u "$UID_WWW:$UID_WWW" cron php /var/www/html/admin/cli/cron.php >/dev/null 2>&1 || true

cat <<EOF

Listo.

  Web local:      http://127.0.0.1:${MOODLE_HTTP_PORT:-8080}
  URL pública:    ${MOODLE_WWWROOT}   (configura el proxy: Caddyfile.snippet o nginx-moodle.conf)
  Usuario admin:  ${MOODLE_ADMIN_USER:-admin}
  Código:         $(pwd)/moodle
  Datos:          volumen docker moodle_moodledata

Siguientes pasos:
  1. Proxy inverso + certificado (ver README.md, apartado 5).
  2. Entrar como admin y comprobar: Administración del sitio > Notificaciones.
  3. Programar el backup:  15 3 * * *  $(pwd)/backup.sh
EOF
