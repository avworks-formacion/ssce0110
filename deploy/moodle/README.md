# Moodle 5.3 LTS en el VPS de Komanda

Aula Moodle conviviendo con Komanda en el mismo servidor
(`CAX11` · 2 vCPU ARM · 4 GB · 40 GB · Falkenstein · `2.31.142.141`).

Sigue las **convenciones del despliegue de Komanda** para no crear un segundo
modelo mental en la misma máquina:

| Convención de Komanda | Aquí |
|---|---|
| Compose en `infra/docker-compose.prod.yml` | `infra/docker-compose.prod.yml` |
| Secretos en `.env.prod` (600, gitignored) y `--env-file` | `infra/.env.prod` |
| Solo Caddy publica 80/443; el resto, red interna | **Moodle no publica ningún puerto** |
| Servicios `postgres` / `core` / `web` / `caddy` | `db` / `web` / `cron` |
| Backups en `/var/backups/<app>` + `cron.d` + log a syslog | `/var/backups/moodle` + `47 3 * * *` |
| Endurecimiento en `harden-server.sh` | Ya aplicado; aquí solo `preflight.sh` (lectura) |

```
Internet ──443──> infra-caddy-1 (komanda) ──moodle-web:80──> moodle-web-1
                     │                                            │
                     └── komanda-web / komanda-core          moodle-db-1 (sin puertos)
```

## 0. Aviso de capacidad (leer antes de instalar)

Este VPS ya sostiene Komanda. Sumar Moodle en 4 GB es posible pero **ajustado**:

| Componente | RAM típica |
|---|---|
| Komanda (postgres + JVM core + Next.js + Caddy) | 0,9 – 1,6 GB |
| Moodle (MariaDB + Apache/PHP + cron) | 1,0 – 1,5 GB |
| Sistema + page cache | 0,4 – 0,8 GB |
| **Total** | **2,3 – 3,9 GB de 4 GB** |

Con swap de 2 GB (que Komanda ya creó) aguanta, pero un `upgrade.php`, una
restauración de curso o un backup a media mañana se notan en el panel de Komanda.

Tres opciones, por orden de sensatez:

1. **Resize a `CAX21` (8 GB, 10,49 €/mes)**: +4,50 €/mes, se hace desde el panel de
   Hetzner (requiere apagado; el disco pasa de 40 a 80 GB). Es lo que yo haría.
2. **Segundo VPS `CAX11` solo para Moodle** (5,99 €/mes): aislamiento total; el
   compose funciona igual, con un Caddy propio en lugar del de Komanda.
3. **Seguir en 4 GB** con los límites de este repo (`db` 512 M, `web` 1024 M,
   `cron` 256 M, buffer pool 256 M). Funciona para un aula de 20–30 alumnos y uso
   de docente; no para una promoción entera a la vez.

`make preflight` te dice cuánta RAM queda libre ahora mismo.

## 1. Estructura

```
deploy/moodle/
├── Makefile                     atajos (provision, up, backup, upgrade…)
├── Caddyfile.moodle             bloque a añadir al Caddyfile de Komanda
├── preflight.sh                 diagnóstico de solo lectura
├── infra/
│   ├── docker-compose.prod.yml
│   ├── .env.prod.example        plantilla (el .env.prod real NO se versiona)
│   ├── config-local.php         proxy, SMTP, cookies, endurecimiento
│   └── php/zz-moodle.ini        memoria, subidas, max_input_vars
└── scripts/
    ├── provision-server.sh      clona, genera secretos, instala y levanta
    ├── install-moodle.sh        instalación por CLI (idempotente)
    ├── backup-moodle.sh         dump + moodledata con verificación
    ├── install-backup-cron.sh   deja el backup en /usr/local/sbin + cron.d
    └── upgrade-moodle.sh        mantenimiento + upgrade + cachés en una pasada
```

El código de Moodle **no** se versiona aquí: `provision` lo clona en `src/moodle/`
(`MOODLE_503_STABLE`, shallow) y se monta en el contenedor.

## 2. Red: por qué `moodle-web` y no `web`

Komanda ya tiene un servicio llamado `web` en la red `infra_default`. Si Moodle se
uniera con el mismo alias, el DNS interno de Docker devolvería **dos IPs** para
`web` y Caddy repartiría peticiones entre Moodle y Next.js a ratos.

Por eso el contenedor de Moodle declara un alias propio:

```yaml
networks:
  proxy:
    aliases: [moodle-web]
```

y Caddy apunta a `moodle-web:80`. No lo renombres.

## 3. Despliegue

```bash
# en el VPS, como el usuario de despliegue de Komanda (sudo + docker)
git clone https://github.com/avworks-formacion/ssce0110.git /opt/moodle
cd /opt/moodle/deploy/moodle

make preflight                              # red, RAM, swap, puertos, disco
make provision                              # sin dominio: usa <IP>.sslip.io
```

Sin dominio propio todavía: `make provision` usa **`<IP>.sslip.io`** (en este servidor,
`2.31.142.141.sslip.io`), que resuelve a la IP y permite que Caddy emita un
certificado real sin tocar el DNS. Es el mismo truco que ya usa Komanda.

Cuando tengas el dominio definitivo para este tipo de material:

```bash
make provision DOMAIN=aula.tudominio.tld     # si aún no existe .env.prod
# o, si ya está desplegado: editar MOODLE_DOMAIN y MOODLE_WWWROOT en infra/.env.prod
make restart                                 # recrea web/cron con el nuevo wwwroot
# y actualizar el bloque de Caddy (AULA.DOMINIO.TLD) + --force-recreate caddy
```

`wwwroot` se inyecta desde `.env.prod` en cada arranque (`infra/config-local.php`),
así que **no hay que tocar la base de datos**. Lo único que puede quedar apuntando al
dominio viejo son enlaces absolutos escritos a mano dentro de cursos o SCORM.


`provision` imprime **una sola vez** la contraseña de `admin`. Queda en
`infra/.env.prod` (permisos 600). Si se pierde: `rm infra/.env.prod` y repetir
(regenera secretos, pero **no** reinstala Moodle: `config.php` manda).

### DNS

Con dominio propio (cuando lo haya), un registro **A** — y **AAAA** si usas IPv6 —
apuntando al servidor. Sin dominio, `sslip.io` ya resuelve y **no hay que crear nada**:

```
A     aula   2.31.142.141
AAAA  aula   2a01:4f8:c01e:22d3::1     # comprobar: ip -6 addr show scope global
```

En Cloudflare, **DNS only (nube gris)**: el proxy naranja corta subidas a 100 MB y
peticiones a 100 s, y eso rompe SCORM, vídeos y restauraciones.

## 4. El borde: Caddy de Komanda

1. Añade el bloque de `Caddyfile.moodle` al Caddyfile de Komanda
   (`/opt/komanda/infra/Caddyfile`), sustituyendo `AULA.DOMINIO.TLD` por el dominio
   real o por `2.31.142.141.sslip.io`.
2. Caddy **no recarga solo** un Caddyfile montado: hay que recrearlo.

```bash
cd /opt/komanda/infra
docker compose -f docker-compose.prod.yml --env-file .env.prod up -d --force-recreate caddy
curl -sI https://2.31.142.141.sslip.io | head -1     # 200/302 esperado
```

## 5. Operación

```bash
make ps                 # estado de db / web / cron
make logs               # web + cron
make restart            # recrea web y cron (tras tocar config-local.php o php.ini)
make shell              # bash dentro del contenedor web

docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod exec -T -u 33:33 web \
  php admin/cli/cron.php          # cron a mano (debe salir sin errores)
docker stats --no-stream          # quién se come la RAM: Komanda vs Moodle
```

`config-local.php` y `php/zz-moodle.ini` están **montados**, no copiados: se editan
y basta `make restart`.

## 6. Actualizar y volver atrás

```bash
make upgrade      # backup → mantenimiento → git checkout → upgrade.php → cachés → fin mantenimiento
```

Moodle se actualiza por *point release* cada dos meses; los parches de seguridad no
esperan. `upgrade` aborta si el backup falla (o `FORCE=1` para saltarlo, no recomendado).

**Rollback de código**: la imagen del contenedor no cambia al actualizar (solo el
código montado), así que el rollback es de git:

```bash
cd src/moodle && git checkout <commit-bueno> && cd -
make restart
```

Para fijar la imagen base y no depender de `:8.4-bookworm` (que se mueve):

```bash
make digest     # imprime repo@sha256:…
# MOODLE_IMAGE=<repo>@sha256:… en infra/.env.prod
```

### Antes de actualizar: qué leer

`upgrade.php` aplica los cambios, pero **no te avisa de lo que deja de funcionar**. Antes:

1. `moodledev.io/general/releases/<versión>` → requisitos de la versión destino (PHP, base de datos).
2. `moodledev.io/general/development/upgradenotes` → **cambios que rompen**.
3. `src/moodle/UPGRADING.md` y los `UPGRADING.md` por subsistema (están en el clon: sin conexión).
4. **Plugins de terceros**: Administración del sitio → Plugins → *Vista general*. Cada plugin
   declara hasta qué versión de Moodle está probado. Si Asistencia o Certificados no listan la
   nueva release, el aula se rompe en el momento menos pensado.
5. `moodle.org/security`: avisos de seguridad de Moodle, con la versión que los corrige.

### Actualizar PHP (la imagen base)

Aquí **no se actualiza PHP a mano**. `MOODLE_IMAGE` apunta a una etiqueta móvil
(`8.4-bookworm`) que Moodle HQ **reconstruye cada vez que PHP publica un parche**.
Actualizar es traer la imagen y recrear:

```bash
make pull     # docker compose pull + recreate web/cron, y muestra la versión resultante
make php      # PHP_VERSION real dentro del contenedor
```

Reglas para no liarla:

- **No saltes de rama de PHP por tu cuenta.** Moodle 5.3 declara soporte para **PHP 8.3–8.4**;
  pasar a `8.6-bookworm` «porque acaba de salir» es más arriesgado que la vulnerabilidad que
  intentas tapar. Cambia de rama cuando lo declare la release de Moodle que uses.
- **Si fijaste el digest** (`MOODLE_IMAGE=...@sha256:…`) para tener rollback, `pull` **no**
  actualiza nada: es el precio de la reproducibilidad. Pon una fecha fija al mes para subir el pin.
- **Comprueba que la versión resultante es la última de su rama** en `php.net/releases`.
- Contexto de soporte (dic-2026): PHP 8.4 pasa a *solo seguridad* el **31 dic 2026** y sigue
  recibiendo parches hasta **31 dic 2028**; PHP 8.5 está en soporte activo. Ir con un poco de
  retraso respecto a la última rama es lo correcto para Moodle, no una dejadez.

### Calendario de parches

| Qué | Cuándo | Comando |
|---|---|---|
| Seguridad de Moodle | en cuanto sale el aviso | `make upgrade` |
| *Point release* de Moodle | cada 2 meses (feb, abr, jun, ago, oct, dic) | `make upgrade` |
| Parche de PHP/Apache | cuando PHP publica en la rama 8.4 | `make pull` |
| Revisión rutinaria | primer lunes de mes | `make pull && make php` |
| Imagen y backups fuera | una vez al trimestre | `sudo make backup` y restore de prueba |

`make upgrade` ya hace `pull` de la imagen base (paso 4/7); `PULL=0 make upgrade` lo omite si
quieres separar «código» de «PHP».

## 7. Backup y restauración

```bash
sudo make backup-instalar    # /usr/local/sbin/moodle-backup + /etc/cron.d/moodle-backup (47 3)
sudo make backup             # primera copia, ya
```

- Destino `/var/backups/moodle` (700, ficheros 600): `moodle-db-*.sql.gz` y
  `moodle-data-*.tar.gz`.
- Se escribe en temporal, se verifica (`gzip -t`, marca `Dump completed`, tamaño,
  `tar -tzf`) y **solo entonces** se renombra. Si falla: `FALLO: …` en
  `backup.log` y en `journalctl -t moodle-backup`.
- Retención `MOODLE_BACKUP_DIAS` (30).
- **Offsite** (recomendado): define `MOODLE_OFFSITE_RSYNC` en `.env.prod`, p. ej.
  `u123456@u123456.your-storagebox.de:moodle`, y opcional `MOODLE_OFFSITE_PORT=23`.
  Si no se define, el log avisa de que la copia solo vive en el VPS.
- Hora `47 3` y no `17 3`: Komanda respalda a las 17 3; en un disco de 40 GB no
  conviene que los dos escriban a la vez.

**Restaurar** (parar antes web y cron):

```bash
C="docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod"
$C stop web cron
gunzip < /var/backups/moodle/moodle-db-XXXX.sql.gz | \
  $C exec -T db sh -c 'exec mariadb -uroot -p"$MARIADB_ROOT_PASSWORD" "$MARIADB_DATABASE"'
docker run --rm -v moodle_moodledata:/data -v /var/backups/moodle:/backup alpine \
  sh -c 'rm -rf /data/* && tar xzf /backup/moodle-data-XXXX.tar.gz -C /data && chown -R 33:33 /data'
$C up -d && $C exec -T -u 33:33 web php admin/cli/purge_caches.php
```

## 8. Seguridad

Lo estructural ya lo hizo `harden-server.sh` (usuario sin root, solo clave, ufw
22/80/443, fail2ban, unattended-upgrades). Lo propio de Moodle:

- [ ] **Ningún puerto publicado** en `db`/`web`/`cron` (verificado en el compose).
- [ ] **Sin revelar versiones**: `infra/apache/zz-moodle.conf` monta `ServerTokens Prod`,
      `ServerSignature Off` y `TraceEnable Off`; y `expose_php = Off` en el php.ini.
- [ ] MFA para administradores (Administración del sitio → Plugins → Autenticación → MFA).
- [ ] Un usuario `Manager`/`Teacher` para dar clase; `admin` solo para administrar.
- [ ] Política de privacidad del sitio aceptada (herramientas RGPD de Moodle).
- [ ] Solo plugins con mantenimiento reciente: cada uno es superficie y deuda de upgrade.
- [ ] `docker compose ... exec -u 33:33 web php -m | grep -i redis` → si algún día
      quieres caché Redis, primero hay que añadir la extensión a la imagen.

## 9. Problemas típicos

| Síntoma | Causa | Arreglo |
|---|---|---|
| 502 en el aula, Komanda bien | alias `web` en vez de `moodle-web`, o Caddy sin recargar | Revisar `Caddyfile.moodle`; `--force-recreate caddy` |
| Caddy no saca certificado | DNS sin propagar o nube naranja de Cloudflare | Nube gris; `docker compose logs caddy` |
| Todo lento y Komanda también | 4 GB sin margen | `docker stats`, resize a CAX21, bajar `MOODLE_MEM_LIMIT` |
| No salen correos | `SMTP_*` vacío o cron parado | Rellenar SMTP; `make logs` |
| Subidas > 2 GB fallan | `request_body` de Caddy o `post_max_size` | Ajustar ambos |
| «Dump completed» ausente en backup | `mariadb-dump` interrumpido | Mirar `backup.log`; repetir `sudo make backup` |
| Disco lleno | `moodledata` + backups + caché de build | `docker builder prune -f`, `docker system df` |

## 10. Límites conocidos de esta instalación

- **40 GB**: sin vídeo propio en `moodledata`; enlaza por URL. Con vídeos, el disco
  se llena antes que la RAM.
- **Una sola máquina**: si cae, caen Komanda y el aula. Aceptable en piloto, no en
  formación subvencionada con auditoría.
- **Sin caché distribuida**: Redis no aporta en este tamaño (y la imagen no trae
  `phpredis`); Moodle usa caché en disco.
- **Sin SLA**: frente a MoodleCloud o un *Certified Partner*, esto es más barato en
  euros y más caro en horas. La pregunta que decide es quién aplica el parche el
  día que sale.

