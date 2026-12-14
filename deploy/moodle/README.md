# Moodle 5.3 LTS en el VPS de Komanda

Aula Moodle conviviendo con Komanda en el mismo servidor
(`CAX11` · 2 vCPU ARM · 4 GB · 40 GB · Falkenstein · `2.31.142.141`).

> **Estado comprobado el 03/12/2026:** el aula está instalada y accesible en
> `https://2.31.142.141.sslip.io`. Moodle responde 303 por HTTPS; Caddy negocia el
> certificado de Let’s Encrypt para ese subdominio de `sslip.io`.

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

```text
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

La decisión depende de una pregunta que no es técnica: **¿Komanda sigue en esta
máquina?** Komanda es un proyecto aparte y puede desaparecer en cualquier momento;
el aula no debería estar dimensionada para sostenerlo.

1. **Si Komanda se va (o se apaga): no hay nada que ampliar.** El aula sola ocupa
   1,0–1,5 GB y el sistema 0,4–0,8: **1,4–2,3 GB de 4**. Lo que se toca son los
   límites de este repo, que están puestos para convivir: `MOODLE_MEM_LIMIT=1536m`
   o `2048m` en `.env.prod` y `--innodb-buffer-pool-size=512M`. Suma 0,5 + 2,0 +
   0,25 GB = 2,8 GB, con ~1 GB de margen. Eso es lo que de verdad acelera un
   `upgrade.php` o una restauración; el resize no.
2. **Si Komanda se queda a medio plazo**, entonces sí: resize a `CAX21` (8 GB,
   10,49 €/mes), desde el panel y con el servidor apagado.

Dos cosas que el precio no dice, y que van contra el reflejo de ampliar:

- **El disco no se reduce.** Hetzner: *«Rescaling to a plan with a smaller disk is
  not possible, regardless of how much storage you are actually using»*. Solo se
  puede volver a 40 GB si al subir se elige *keep your current disk size*.
- **De arquitectura no se cambia con rescale:** *«you can only change to a server plan
  with the same architecture type»*. Bajar a un plan x86 más barato sería servidor
  nuevo y restaurar backup, no un botón.
- Después del rescale hay que **reparticionar por Rescue** (*Resize EXT Partition*).

Disparadores para ampliar, medidos y no por intuición: RAM sostenida por encima del
85 %, `OOM` en `dmesg`, `upgrade.php` o restauración que se cortan por tiempo, o una
segunda clase simultánea. `bash preflight.sh` dice cuánta RAM queda libre ahora mismo.

> Nunca subir el límite de `web`/`db` sin mirar `free` y `docker stats`: el compose
> `mem_limit` evita que Moodle devore la máquina, pero llegar al tope tampoco libera
> memoria — en el host, el que manda es MariaDB y el PHP de Apache.

## 1. Estructura

```text
deploy/moodle/
├── Makefile                     atajos opcionales (si el VPS trae `make`)
├── Caddyfile.moodle             bloque a añadir al Caddyfile de Komanda
├── preflight.sh                 diagnóstico de solo lectura
├── infra/
│   ├── docker-compose.prod.yml  servicios db / web / cron, sin puertos publicados
│   ├── .env.prod.example        plantilla (el .env.prod real NO se versiona)
│   ├── config-local.php         proxy, SMTP, cookies, endurecimiento
│   ├── php/zz-moodle.ini        memoria, subidas, max_input_vars
│   └── apache/zz-moodle.conf    cabeceras de Apache (ServerTokens, TraceEnable)
└── scripts/
    ├── provision-server.sh      clona, genera secretos, instala y levanta
    ├── install-moodle.sh        instalación por CLI (idempotente)
    ├── backup-moodle.sh         dump + moodledata con verificación
    ├── install-backup-cron.sh   deja el backup en /usr/local/sbin + cron.d
    ├── upgrade-moodle.sh        mantenimiento + upgrade + cachés en una pasada
    └── curso-moodle.sh          cursos como .mbz: listar, exportar y restaurar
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

> **Aviso sobre memoria en el VPS:** Komanda puede desaparecer; Moodle no debería estar
> dimensionado para sostenerlo. Los límites por defecto están pensados para convivir
> (`db` 512 MB, `web` 1024 MB, `cron` 256 MB y buffer pool 256 MB). Si Komanda se va,
> sí puede subir tensión `MOODLE_MEM_LIMIT` y el buffer pool de MariaDB. El dominio
> `2.31.142.141.sslip.io` queda cubierto por el bloque de Caddy mientras se mantenga
> ese alias y la red externa `infra_default`.

## 3. Despliegue

```bash
# En el VPS, como el usuario de despliegue de Komanda (sudo + docker)
cd /opt/moodle/deploy/moodle

# Si el VPS trae `make`, usa los atajos del Makefile; si no, tira de scripts/compose:
bash preflight.sh                              # red, RAM, swap, puertos, disco
bash scripts/provision-server.sh               # sin dominio: usa <IP>.sslip.io
```

Sin dominio propio todavía: `provision-server.sh` usa **`<IP>.sslip.io`** (en este servidor,
`2.31.142.141.sslip.io`), que resuelve a la IP y permite que Caddy emita un
certificado real sin tocar el DNS. Es el mismo truco que ya usa Komanda.

Cuando tengas el dominio definitivo para este tipo de material:

```bash
DOMAIN=aula.tudominio.tld bash scripts/provision-server.sh  # si aún no existe .env.prod
# o, si ya está desplegado: editar MOODLE_DOMAIN y MOODLE_WWWROOT en infra/.env.prod
docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod up -d --force-recreate web cron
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

```text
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
docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod ps     # estado de db / web / cron
docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod logs -f --tail=100 web cron
docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod up -d --force-recreate web cron
docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod exec web bash

docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod exec -T -u 33:33 web \
  php admin/cli/cron.php          # cron a mano (debe salir sin errores)
docker stats --no-stream          # quién se come la RAM: Komanda vs Moodle
```

`config-local.php` y `php/zz-moodle.ini` están **montados**, no copiados: se editan
y basta recrear `web` y `cron`.

### Estilo del código PHP

Este directorio toca Moodle con un único archivo PHP (`infra/config-local.php`), y Moodle impone su propia
política de estilo: **etiqueta larga `<?php`, sin `?>` al final**, LF, sin espacios finales, 132 columnas y
cabecera GPL con `@package`, `@copyright` y `@license`. Está explicada, con la auditoría del archivo, en
[`docs/estilo_moodle_php.md`](../../docs/estilo_moodle_php.md).

Comprobación rápida (no necesita PHP ni Composer):

```bash
bash scripts/check-php-style.sh                     # todos los .php del repositorio
bash scripts/check-php-style.sh infra/config-local.php
```

Para el análisis completo hace falta el estándar oficial: `composer global require moodlehq/moodle-cs` y
después `phpcs -n --standard=moodle infra/config-local.php`.

**La guarda de `config-local.php` usa `isset($CFG)`**, no `defined('MOODLE_INTERNAL')`:
el archivo se carga antes de `lib/setup.php`, donde `MOODLE_INTERNAL` todavía no
existe.

Los **textos** que lee una persona —mensajes de error, confirmaciones, nombres de producto— siguen otra guía:
[`docs/moodle_redaccion_ui.md`](../../docs/moodle_redaccion_ui.md).

## 6. Actualizar y volver atrás

El atajo `make upgrade` no se usa como vía principal porque el VPS no tiene `make`.
Las claves son:

```bash
sudo bash scripts/backup-moodle.sh      # copia inmediata a /var/backups/moodle
bash scripts/upgrade-moodle.sh           # backup + mantenimiento + upgrade + cachés
```

Moodle se actualiza por *point release* cada dos meses; los parches de seguridad no
esperan. `upgrade` aborta si el backup falla (o `FORCE=1` para saltarlo, no recomendado).

**Rollback de código**: la imagen del contenedor no cambia al actualizar (solo el
código montado), así que el rollback es de git:

```bash
cd src/moodle && git checkout <commit-bueno> && cd -
docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod up -d --force-recreate web cron
```

Para fijar la imagen base y no depender de `:8.4-bookworm` (que se mueve):

```bash
docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod images \
  --format '{{.Repository}}:{{.Tag}} {{.ID}}' | head -5
# Fijar en infra/.env.prod: MOODLE_IMAGE=<repo>@sha256:…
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
docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod pull web cron
docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod up -d --force-recreate web cron
docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod exec -T web php -v | head -1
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
| Seguridad de Moodle | en cuanto sale el aviso | `bash scripts/upgrade-moodle.sh` |
| *Point release* de Moodle | cada 2 meses (feb, abr, jun, ago, oct, dic) | `bash scripts/upgrade-moodle.sh` |
| Parche de PHP/Apache | cuando PHP publica en la rama 8.4 | `docker compose … pull web cron && docker compose … up -d --force-recreate web cron` |
| Revisión rutinaria | primer lunes de mes | `docker compose … pull web cron && docker compose … up -d --force-recreate web cron && docker compose … exec -T web php -v` |
| Imagen y backups fuera | una vez al trimestre | `sudo bash scripts/backup-moodle.sh` y restore de prueba |

`bash scripts/upgrade-moodle.sh` ya hace `pull` de la imagen base (paso 4/7); `PULL=0 bash scripts/upgrade-moodle.sh`
lo omite si quieres separar «código» de «PHP».

## 7. Backup y restauración

```bash
sudo bash scripts/install-backup-cron.sh    # /usr/local/sbin/moodle-backup + /etc/cron.d/moodle-backup (47 3)
sudo bash scripts/backup-moodle.sh          # primera copia, ya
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

### Curso a curso: `.mbz`

El backup de arriba salva el sitio entero. Para mover **un curso** (plantilla, duplicado entre
ediciones, traslado a otra aula) el formato es `.mbz`, y para eso está `scripts/curso-moodle.sh`:

```bash
bash scripts/curso-moodle.sh listar                                        # id, categoría, visibilidad
bash scripts/curso-moodle.sh exportar --curso=MF1442_3                     # deja el .mbz en backups/cursos
bash scripts/curso-moodle.sh importar --archivo=backups/cursos/x.mbz --categoria=2
DRY=1 bash scripts/curso-moodle.sh exportar --curso=MF1442_3               # solo imprime los comandos
```

Envuelve `admin/cli/backup.php` y `admin/cli/restore_backup.php` con los tres detalles que se
olvidan: el destino tiene que existir **dentro** del contenedor, lo escribe `www-data` (uid 33) y el
nombre lo pone Moodle. El `.mbz` va a `deploy/moodle/backups/cursos/`, que está en `.gitignore`.

Dos cosas que conviene saber antes de usarlo: el `.mbz` de esta instalación es **tar.gz**, no ZIP
(Moodle solo empaqueta en ZIP si `$CFG->usezipbackups` está activo), y la restauración **copia la
ficha del original** —nombre «… copia 1», nombre corto con sufijo `_1`, mismas fechas, `idnumber`
vacío y la misma visibilidad—, así que después hay que ajustarla a mano.

Cómo se organiza el curso, qué sección lleva cada material y cómo se publica para el alumnado
matriculado: [`docs/curso_moodle_ssce0110.md`](../../docs/curso_moodle_ssce0110.md).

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

### Trampas comprobadas el 03/12/2026 (despliegue real)

| Síntoma | Causa | Arreglo |
|---|---|---|
| `Permission denied` en `/usr/local/etc/php/conf.d/20-local.ini` | Los `run` de CLI usan `-u 33:33` y el entrypoint de la imagen escribe como root | `--entrypoint php` en los `run` de instalación y purga (ya en el script) |
| `Permission denied` al enganchar `config-local.php` | `config.php` es de `www-data` y `640` | `sudo sed` (ya en el script) |
| Bucle de 303 a `wwwroot` | `config-local.php` cargado después de `lib/setup.php`: `sslproxy` llega tarde | Cargarlo **antes** de `setup.php` (ya en el script) |
| `Acceso directo no permitido` en todas las páginas | Guarda `defined('MOODLE_INTERNAL')` con el archivo cargado antes de `setup.php` | `isset($CFG)` (ya en `config-local.php`) |
| `reverseproxyabused` (500) | Caddy reenvía el `Host` público; con `reverseproxy` Moodle lo rechaza si coincide con `wwwroot` | `header_up Host moodle-web` en `Caddyfile.moodle` |
| `make: command not found` | El VPS no tiene `make` | `docker compose -f infra/docker-compose.prod.yml --env-file infra/.env.prod …` |
| «Usuario o contraseña no válidos» con la clave del `.env.prod` | La clave se guarda **entre comillas** (`MOODLE_ADMIN_PASS="…"`): al copiarla se copian también | Copiarla sin comillas; desde el 03/12/2026 la plantilla ya no las pone |

> La contraseña del panel es `MOODLE_ADMIN_PASS` **sin las comillas**. Las de `DB_*` también llevan comillas y
> no sirven para entrar en Moodle: son de MariaDB. Para verla limpia:
> `sudo sed -n 's/^MOODLE_ADMIN_PASS=//p' infra/.env.prod | tr -d '"'`

| Síntoma | Causa | Arreglo |
|---|---|---|
| 502 en el aula, Komanda bien | alias `web` en vez de `moodle-web`, o Caddy sin recargar | Revisar `Caddyfile.moodle`; `--force-recreate caddy` |
| Caddy no saca certificado | DNS sin propagar o nube naranja de Cloudflare | Nube gris; `docker compose logs caddy` |
| Todo lento y Komanda también | 4 GB sin margen (solo si ambos conviven) | `docker stats`; si Komanda se queda, resize a CAX21; si no, subir `MOODLE_MEM_LIMIT` y el buffer pool |
| No salen correos | `SMTP_*` vacío o cron parado | Rellenar SMTP; mirar `logs` |
| Subidas > 2 GB fallan | `request_body` de Caddy o `post_max_size` | Ajustar ambos |
| «Dump completed» ausente en backup | `mariadb-dump` interrumpido | Mirar `backup.log`; repetir `sudo bash scripts/backup-moodle.sh` |
| Disco lleno | `moodledata` + backups + caché de build | `docker builder prune -f`, `docker system df` |

## 10. Límites conocidos de esta instalación

- **40 GB**: sin vídeo propio en `moodledata`; enlaza por URL. Con vídeos, el disco
  se llena antes que la RAM.
- **Una sola máquina**: si cae, caen Komanda y el aula. Aceptable en piloto, no en
  formación subvencionada con auditoría.
- **Sin caché distribuida**: puede activarse Redis cuando se añada la extensión a la
  imagen (la imagen actual sí trae `phpredis`); Moodle usa caché en disco.
- **Sin SLA**: frente a MoodleCloud o un *Certified Partner*, esto es más barato en
  euros y más caro en horas. La pregunta que decide es quién aplica el parche el
  día que sale.
