#!/usr/bin/env bash
# Preparación del host para Moodle: swap, sysctl y (opcional) firewall.
# Pensado para CAX11 (2 vCPU ARM / 4 GB / 40 GB) con otros proyectos ya dentro.
#
#   sudo ./host-setup.sh              # swap + sysctl + comprobaciones
#   sudo ./host-setup.sh --firewall   # además, ufw (¡revisa los puertos que ya usas!)
#
# Idempotente: se puede volver a ejecutar sin duplicar nada.
set -euo pipefail

[ "$(id -u)" = "0" ] || { echo "ERROR: ejecutar como root (sudo)."; exit 1; }

WITH_FIREWALL=0
[ "${1:-}" = "--firewall" ] && WITH_FIREWALL=1

SWAP_SIZE="${SWAP_SIZE:-3G}"

echo "==> 1/5 Swap (${SWAP_SIZE})"
if swapon --show | grep -q .; then
  echo "    Ya hay swap activa:"
  swapon --show
else
  if [ ! -f /swapfile ]; then
    fallocate -l "$SWAP_SIZE" /swapfile || dd if=/dev/zero of=/swapfile bs=1M count=3072
    chmod 600 /swapfile
    mkswap /swapfile
  fi
  swapon /swapfile
  grep -q '^/swapfile' /etc/fstab || echo '/swapfile none swap sw 0 0' >> /etc/fstab
  echo "    Swap de $SWAP_SIZE activada y persistente."
fi

echo "==> 2/5 Ajustes de kernel (sysctl)"
cat > /etc/sysctl.d/99-moodle.conf <<'EOF'
# Con 4 GB y MariaDB, mejor usar la swap poco pero usarla antes del OOM killer
vm.swappiness = 10
vm.vfs_cache_pressure = 50
# Colas para Apache/PHP y MariaDB
net.core.somaxconn = 1024
EOF
sysctl --system >/dev/null
echo "    swappiness=$(sysctl -n vm.swappiness)"

echo "==> 3/5 Paquetes base"
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq ca-certificates curl gnupg rsync ufw unattended-upgrades

echo "==> 4/5 Docker y plugin compose"
if ! command -v docker >/dev/null; then
  echo "    AVISO: Docker no está instalado."
  echo "    Instálalo con: curl -fsSL https://get.docker.com | sh"
  echo "    (o con el repo oficial de Docker para Ubuntu 24.04)"
else
  docker --version
  if docker compose version >/dev/null 2>&1; then
    docker compose version
  else
    echo "    Falta el plugin compose; instalando docker-compose-plugin"
    apt-get install -y -qq docker-compose-plugin || {
      echo "    AVISO: no está en los repos. Añade el repo oficial de Docker."
    }
  fi
fi

echo "==> 5/5 Red e IPv6"
echo "    IPv4: $(ip -4 -o addr show scope global | awk '{print $4}' | paste -sd' ')"
echo "    IPv6: $(ip -6 -o addr show scope global | awk '{print $4}' | paste -sd' ')"
echo "    Registros DNS necesarios para aula.tudominio.tld:"
echo "      A     aula  ->  $(ip -4 -o addr show scope global | awk '{print $4}' | cut -d/ -f1 | head -1)"
echo "      AAAA  aula  ->  $(ip -6 -o addr show scope global | awk '{print $4}' | cut -d/ -f1 | head -1)"
echo "    Nota: Docker NO usa IPv6 aquí; el AAAA lo atiende el proxy del host,"
echo "    que reenvía a 127.0.0.1:8080. No hace falta tocar daemon.json."

if [ "$WITH_FIREWALL" = "1" ]; then
  echo "==> Firewall (ufw)"
  echo "    Reglas actuales antes de tocar nada:"
  ufw status numbered || true
  ufw default deny incoming
  ufw default allow outgoing
  ufw allow OpenSSH
  ufw allow 80/tcp
  ufw allow 443/tcp
  ufw --force enable
  ufw status verbose
  echo "    OJO: si otros proyectos escuchan en puertos propios, ábrelos ahora:"
  echo "         ufw allow <puerto>/tcp"
else
  echo "==> Firewall: omitido (usa --firewall cuando hayas revisado los puertos en uso)"
  echo "    Puertos escuchando ahora mismo:"
  ss -tlnp | awk 'NR==1 || /LISTEN/' | head -20
fi

echo
echo "Listo. Siguiente paso:"
echo "  cd $(pwd) && cp .env.example .env && nano .env && ./install.sh"
