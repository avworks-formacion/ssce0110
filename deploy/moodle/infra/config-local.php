<?php
// This file is part of Moodle - https://moodle.org/
//
// Moodle is free software: you can redistribute it and/or modify
// it under the terms of the GNU General Public License as published by
// the Free Software Foundation, either version 3 of the License, or
// (at your option) any later version.
//
// Moodle is distributed in the hope that it will be useful,
// but WITHOUT ANY WARRANTY; without even the implied warranty of
// MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
// GNU General Public License for more details.
//
// You should have received a copy of the GNU General Public License
// along with Moodle. If not, see <https://www.gnu.org/licenses/>.

/**
 * Ajustes propios del entorno, separados de lo que escribe el instalador.
 *
 * Se monta en /var/www/html/config-local.php (ver docker-compose.prod.yml) y
 * scripts/install-moodle.sh lo carga ANTES de lib/setup.php:
 *     require(__DIR__ . '/config-local.php');
 *
 * Al ir montado, editar este fichero + docker compose up -d --force-recreate web es
 * suficiente: sobrevive a las actualizaciones de Moodle (git checkout) sin que nadie
 * lo pise.
 *
 * Se carga desde config.php ANTES de lib/setup.php (para que sslproxy y
 * reverseproxy lleguen a tiempo). En este punto MOODLE_INTERNAL todavía no existe;
 * la guarda usa $CFG, que config.php ya ha creado.
 *
 * @package    moodle
 * @copyright  2026 Aj Fonts
 * @license    https://www.gnu.org/copyleft/gpl.html GNU GPL v3 or later
 */

// Se carga desde config.php ANTES de lib/setup.php (para que sslproxy y
// reverseproxy lleguen a tiempo), así que aquí MOODLE_INTERNAL todavía no existe:
// la guarda comprueba $CFG, que config.php ya ha creado.
if (!isset($CFG)) {
    die('Este archivo se carga desde config.php y no se ejecuta directamente. Revisa el require de config.php.');
}

// ---------------------------------------------------------------------------
// URL y proxy inverso
// ---------------------------------------------------------------------------
// Apache dentro del contenedor siempre ve HTTP; el TLS lo termina Caddy/Nginx.
$wwwroot = getenv('MOODLE_WWWROOT');
if ($wwwroot) {
    $CFG->wwwroot = rtrim($wwwroot, '/');
}

// reverseproxy hace que Moodle use X-Forwarded-For como IP del cliente.
// Es seguro AQUÍ porque el puerto 8080 solo escucha en 127.0.0.1:
// nadie puede inyectar cabeceras desde fuera del VPS.
$CFG->reverseproxy = true;
$CFG->sslproxy     = true;

// Cookies solo por HTTPS y no accesibles desde JavaScript.
$CFG->cookiesecure   = true;
$CFG->cookiehttponly = true;

// ---------------------------------------------------------------------------
// Producción: nada de errores en pantalla (van al log del contenedor)
// ---------------------------------------------------------------------------
$CFG->debug        = 0;
$CFG->debugdisplay = 0;

// ---------------------------------------------------------------------------
// Privacidad
// ---------------------------------------------------------------------------
// Sin avatares de Gravatar: evita mandar correos de usuarios a un tercero.
$CFG->enablegravatar = false;

// ---------------------------------------------------------------------------
// Correo saliente
// ---------------------------------------------------------------------------
$smtp = getenv('SMTP_HOSTS');
if ($smtp) {
    $CFG->smtphosts  = $smtp;
    $CFG->smtpuser   = getenv('SMTP_USER') ?: '';
    $CFG->smtppass   = getenv('SMTP_PASS') ?: '';
    $CFG->smtpsecure = getenv('SMTP_SECURE') ?: 'tls';
}

$noreply = getenv('MAIL_NOREPLY');
if ($noreply) {
    $CFG->noreplyaddress = $noreply;
}

// ---------------------------------------------------------------------------
// Endurecimiento básico
// ---------------------------------------------------------------------------
// El cron solo se ejecuta por línea de comandos (nadie lo dispara por web).
$CFG->cronclionly = true;

// Contraseñas mínimas razonables para un aula real.
$CFG->minpasswordlength = 10;
$CFG->minpassworddigits = 1;
$CFG->minpasswordlower  = 1;
$CFG->minpasswordupper  = 1;

// ---------------------------------------------------------------------------
// Redis (opcional)
// ---------------------------------------------------------------------------
// Activar SOLO si esta orden devuelve algo:
//     docker compose exec -u 33:33 moodle php -m | grep -i redis
// Si la extensión no está en la imagen, Moodle usa caché en disco y funciona
// igual (más lento con mucha concurrencia, pero correcto).
//
// $CFG->session_handler_class = '\core\session\redis';
// $CFG->session_redis_host = 'redis';
// $CFG->session_redis_port = 6379;
// $CFG->session_redis_database = 0;
// $CFG->session_redis_prefix = 'mdl_';
// $CFG->session_redis_acquire_lock_timeout = 120;
