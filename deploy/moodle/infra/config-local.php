<?php
/**
 * Ajustes propios del entorno, separados de lo que escribe el instalador.
 *
 * Se monta en /var/www/html/config-local.php (ver docker-compose.prod.yml) y se
 * carga desde el final de config.php, donde scripts/install-moodle.sh añade:
 *     require(__DIR__ . '/config-local.php');
 *
 * Al ir montado, editar este fichero + `make restart` es suficiente: sobrevive a
 * las actualizaciones de Moodle (git checkout) sin que nadie lo pise.
 */

defined('MOODLE_INTERNAL') || die('Acceso directo no permitido');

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
