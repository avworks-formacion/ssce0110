# Moodle 5.3 LTS en un VPS de Hetzner compartido

Pila Docker para tener un aula Moodle **conviviendo con otros proyectos** en el
mismo servidor: subdominio propio, TLS en el proxy del host, base de datos y
caché sin exponer, límites de memoria por contenedor y copias de seguridad
fuera del VPS.

```
Internet ──443──> Caddy/Nginx del host ──8080──> contenedor moodle (Apache+PHP 8.4)
                                                     │
                                          ┌──────────┴──────────┐
                                     MariaDB 11.4          Redis 7
                                     (sin puerto)        (sin puerto)
                                                     │
                                               contenedor cron (cada 60 s)
```

## 1. Qué hace falta

| Recurso | Mínimo | Recomendado | Nota |
|---|---|---|---|
| RAM libre para Moodle | 2 GB | 3–4 GB | Moodle + MariaDB + Redis, sin contar los vecinos |
| vCPU | 2 | 2–4 | Picos al generar informes y al restaurar cursos |
| Disco | 20 GB | 40–80 GB | `moodledata` crece con cada entrega del alumnado |
| Software | Docker + plugin `docker compose` | idem | `sudo apt install docker-compose-plugin` |

Orientación de planes (precios netos, dic-2026): `CX23` 2/4 GB 5,49 € ·
`CX33` 4/8 GB 8,49 € · `CAX21` ARM 4/8 GB 10,49 € · `CX43` 8/16 GB 15,99 €.
Si el VPS ya va cargado con otros proyectos, lo sensato es **un VPS pequeño
aparte para Moodle** antes que apretar el que ya existe.

## 2. Decisiones (y por qué)

- **Docker y no paquetes del sistema**: Moodle 5.3 necesita PHP 8.3/8.4 y MariaDB 11.4.
  La imagen `moodlehq/moodle-php-apache:8.4-bookworm` trae exactamente eso, y así
  no se toca el PHP del host que usan los demás proyectos.
- **Puerto 8080 en `127.0.0.1`**: el único punto de entrada es el proxy del host.
  Además permite `$CFG->reverseproxy` sin riesgo de suplantar IPs.
- **Código en `./moodle` (bind mount)**: actualizar es `git checkout` + comando CLI,
  sin reconstruir imágenes.
- **Volúmenes nombrados para datos**: `moodle_moodledata` y `moodle_dbdata`.
  Se pueden respaldar y mover sin tocar el código.
- **Contenedor `cron` separado**: si el cron muere, el web sigue sirviendo; y al revés.
  Es la avería silenciosa más habitual de Moodle.
- **`mem_limit` por servicio**: impide que una restauración de curso se coma la RAM
  de los otros proyectos.

## 3. Instalación

```bash
cp .env.example .env
nano .env                 # URL, contraseñas, SMTP
chmod +x install.sh backup.sh
./install.sh
```

`install.sh` es idempotente: clona `MOODLE_503_STABLE` (shallow), ajusta permisos
a `www-data` (uid 33), arranca MariaDB/Redis, instala por CLI, engancha
`config-local.php` y levanta la pila.

## 4. DNS

Un registro **A** (y **AAAA** si usas IPv6) para `aula.ejemplo.tld` → IP del VPS.
Sin esto, el proxy no puede emitir el certificado.

## 5. Proxy inverso

- **Caddy** (recomendado si ya lo usas): añade el bloque de `Caddyfile.snippet`
  y `sudo systemctl reload caddy`.
- **Nginx**: copia `nginx-moodle.conf` a `sites-available`, enlaza, `nginx -t` y reload.
- **Traefik**: misma idea, servicio `moodle` en la red del proxy y regla `Host(...)`,
  apuntando al puerto **80** del contenedor.

## 6. Operación

```bash
docker compose ps                 # estado
docker compose logs -f moodle     # errores de aplicación
docker compose logs -f cron       # ¿está corriendo el cron?
docker stats                      # memoria real por contenedor
docker compose exec -u 33:33 moodle php admin/cli/cron.php    # cron a mano
```

**Actualizar** (siempre con backup previo):

```bash
./backup.sh
cd moodle && git fetch --depth 1 origin MOODLE_503_STABLE && git checkout FETCH_HEAD && cd ..
docker compose exec -u 33:33 moodle php admin/cli/maintenance.php --enable
docker compose exec -u 33:33 moodle php admin/cli/upgrade.php --non-interactive
docker compose exec -u 33:33 moodle php admin/cli/purge_caches.php
docker compose exec -u 33:33 moodle php admin/cli/maintenance.php --disable
```

**Cambiar de dominio**: editar `MOODLE_WWWROOT` en `.env`, `docker compose up -d`
(el `config-local.php` lo aplica solo) y ajustar el proxy.

## 7. Backup y restauración

`backup.sh` vuelca la base de datos (`mariadb-dump --single-transaction`), empaqueta
`moodledata`, rota a 14 días y —si defines `STORAGEBOX_USER`/`STORAGEBOX_HOST`—
lo envía por `rsync` sobre SSH (puerto 23) a un Storage Box de Hetzner.

Cron del host: `15 3 * * * /opt/moodle/backup.sh >> /var/log/moodle-backup.log 2>&1`

**Restaurar** en un VPS limpio: instalar igual, parar `moodle` y `cron`, importar el
dump, extraer `moodledata` en el volumen y `chown -R 33:33`. Los comandos exactos
están al final de `backup.sh`. Un backup que no se ha restaurado nunca no es un backup:
probalo una vez al trimestre en un VPS de pruebas.

## 8. Seguridad (lista corta)

- [ ] Firewall de Hetzner + `ufw`: solo 22, 80, 443. Nada de 8080/3306/6379.
- [ ] `unattended-upgrades` activo; parchear los *point releases* de Moodle.
- [ ] Admin sin usar para dar clase: crear un usuario con rol **Manager** o **Teacher**.
- [ ] MFA para administradores (Administración del sitio > Plugins > Autenticación > MFA).
- [ ] HTTPS forzado y `$CFG->cookiesecure` (ya en `config-local.php`).
- [ ] Política de privacidad del sitio aceptada por los usuarios (herramientas RGPD).
- [ ] Solo plugins del Marketplace con mantenimiento reciente; cada plugin es superficie.
- [ ] `fail2ban` para SSH; acceso por clave, sin contraseña.
- [ ] Revisar `docker compose logs` y el informe de accesos una vez por semana.

## 9. Problemas típicos

| Síntoma | Causa habitual | Arreglo |
|---|---|---|
| No salen correos | Sin SMTP o cron parado | Rellenar `SMTP_*`, `docker compose logs cron` |
| Deslogueos constantes | Cookies + HTTPS mal configurados | `cookiesecure`, `wwwroot` con `https`, proxy con `X-Forwarded-Proto` |
| Subidas que fallan a partir de X MB | `client_max_body_size` o `upload_max_filesize` | Ajustar proxy **y** `php/zz-moodle.ini` |
| 500 tras actualizar | Plugin incompatible o permisos | Logs del contenedor, `chown -R 33:33`, desactivar plugin por CLI |
| Todo lento con 40 usuarios | Sin caché / poca RAM en MariaDB | Activar Redis, subir `innodb-buffer-pool-size` |
| Página en blanco tras cambiar dominio | `wwwroot` desincronizado | `MOODLE_WWWROOT` en `.env` + `purge_caches` |

## 10. Cuándo esto NO es la opción correcta

- Si necesitas **SLA y soporte** (formación subvencionada con auditoría): MoodleCloud
  o un *Certified Partner* te ahorra el riesgo, a cambio de canon.
- Si el curso va a tener **cientos de usuarios concurrentes**: hace falta separar
  base de datos, almacenamiento de ficheros (S3/`tool_objectfs`) y varios nodos web.
- Si nadie va a **mantenerlo**: un Moodle sin parches es un problema de seguridad,
  no una plataforma. En ese caso, gestionado.

## 11. Coste real de esta pila

| Concepto | €/mes (neto) |
|---|---|
| VPS `CX33` (4/8 GB) o `CAX21` | 8,49 – 10,49 |
| IPv4 | 0,60 |
| Storage Box 1 TB (backups) | ~4–5 |
| **Total** | **~14–16 €** + tu tiempo |

Frente a MoodleCloud o partner: más barato en dinero, más caro en horas. La cuenta
honesta es «¿cuántas horas al mes me cuesta administrar esto?» × lo que vale tu hora.

## 12. Este VPS: `CAX11` · `ubuntu-4gb-fsn1-1`

| Dato | Valor |
|---|---|
| Tipo | CAX11 — Ampere ARM64, 2 vCPU, **4 GB**, **40 GB** NVMe, 20 TB tráfico |
| Localización | Falkenstein (FSN1), Alemania |
| IPv4 | `2.31.142.141` |
| IPv6 | `2a01:4f8:c01e:22d3::/64` |
| Coste | 5,99 €/mes netos + 0,60 € IPv4 |

### Presupuesto de memoria aplicado (4 GB compartidos)

| Servicio | `mem_limit` | Consumo esperado |
|---|---|---|
| MariaDB (buffer pool 384 M) | 768 m | 500–700 MB |
| Moodle (Apache + PHP 384 M) | 1280 m | 350–800 MB |
| cron | 320 m | 40–150 MB |
| **Total Moodle** | **~2,4 GB** | **~1–1,6 GB** |
| Resto para los otros proyectos | ~1,6 GB + swap | — |

Cambios respecto a la versión de 8 GB: **fuera Redis** (no aporta en 4 GB y la
imagen no trae `phpredis`), buffer pool de MariaDB 768 → 384 M, PHP 512 → 384 M,
backups a 7 días en lugar de 14 (disco de 40 GB).

### Swap: no es opcional

`host-setup.sh` crea **3 GB de swap** y baja `vm.swappiness` a 10. En 4 GB, el
OOM killer matando MariaDB es la forma más habitual de perder una tarde.

### IPv6

El `/64` lo atiende **el proxy del host**; Docker sigue en IPv4 interno
(`127.0.0.1:8080`). No hace falta habilitar IPv6 en `daemon.json`.

Registros DNS para el aula:

```
A     aula   2.31.142.141
AAAA  aula   2a01:4f8:c01e:22d3::1     # comprobar con: ip -6 addr show scope global
```

### Si el DNS está en Cloudflare

Pon el subdominio del aula en **DNS only (nube gris)**. Con el proxy naranja:
el límite de subida del plan gratuito (100 MB) rompe las entregas de SCORM y
vídeos, y el *timeout* de 100 s corta restauraciones de cursos. Si lo necesitas
con proxy, sube de plan y ajusta `client_max_body_size` en ambos extremos.

### Disco de 40 GB: cómo no llenarlo

- `moodledata` crece con cada entrega, SCORM y vídeo. **Sin vídeo propio**: enlaza
  (URL) o usa un servicio externo; 40 GB se llenan con un curso con vídeos.
- Backups **fuera** del VPS (Storage Box) y solo 7 días en local.
- `docker system df` una vez al mes: imágenes viejas de Moodle ocupan varios GB.
- Aviso al 80 %: `df -h /` en el mismo cron del backup (ver más abajo).

```bash
# añadir al cron del host, después del backup
df -h / | awk 'NR==2 && $5+0 > 80 {print "DISCO AL " $5}' 
```

