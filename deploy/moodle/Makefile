# Moodle 5.3 LTS · VPS compartido con Komanda
# Atajos equivalentes a los de komanda, para no memorizar rutas.

ENV     := infra/.env.prod
COMPOSE := docker compose -f infra/docker-compose.prod.yml --env-file $(ENV)
SHELL   := /bin/bash

.PHONY: help preflight provision install up down restart pull php ps logs backup backup-instalar upgrade shell digest

help:
	@echo "make preflight        diagnóstico de solo lectura (red, RAM, swap, puertos)"
	@echo "make provision        DOMAIN=aula.tudominio.tld · despliegue completo"
	@echo "make install          instalación por CLI (idempotente)"
	@echo "make up | down | restart | ps | logs"
	@echo "make pull             actualiza la imagen base (PHP/Apache) y recrea web+cron"
	@echo "make php              versión exacta de PHP dentro del contenedor"
	@echo "make backup           copia a /var/backups/moodle (requiere sudo)"
	@echo "make backup-instalar  instala script + cron.d (47 3 * * *)"
	@echo "make upgrade          backup + mantenimiento + código + upgrade + cachés"
	@echo "make shell            consola dentro del contenedor web"
	@echo "make digest           digest de la imagen, para fijarla y poder volver atrás"

preflight:
	bash preflight.sh

provision:
	bash scripts/provision-server.sh

install:
	bash scripts/install-moodle.sh

up:
	$(COMPOSE) up -d

down:
	$(COMPOSE) down

restart:
	$(COMPOSE) up -d --force-recreate web cron

# Actualiza PHP/Apache: la etiqueta 8.4-bookworm se reconstruye con cada parche de PHP.
# Con el digest fijado en MOODLE_IMAGE, esto NO cambia nada (por diseño).
pull:
	$(COMPOSE) pull web cron
	$(COMPOSE) up -d --force-recreate web cron
	@$(COMPOSE) exec -T web php -v | head -1

php:
	@$(COMPOSE) exec -T web php -r 'echo "PHP ", PHP_VERSION, "\n";'
	@$(COMPOSE) exec -T web php -r 'echo "OPcache: ", (function_exists("opcache_get_status") ? "on" : "off"), "\n";'

ps:
	$(COMPOSE) ps

logs:
	$(COMPOSE) logs -f --tail=100 web cron

backup:
	@if [ "$$(id -u)" != "0" ]; then echo "Necesita sudo:  sudo make backup"; exit 1; fi
	bash scripts/backup-moodle.sh

backup-instalar:
	@if [ "$$(id -u)" != "0" ]; then echo "Necesita sudo:  sudo make backup-instalar"; exit 1; fi
	bash scripts/install-backup-cron.sh

upgrade:
	bash scripts/upgrade-moodle.sh

shell:
	$(COMPOSE) exec web bash

digest:
	@$(COMPOSE) images --format '{{.Repository}}:{{.Tag}} {{.ID}}' | head -5
	@echo "Fijar en $(ENV):  MOODLE_IMAGE=<imagen>@<digest>"
	@docker image inspect $$($(COMPOSE) images -q web | head -1) \
	  --format '{{index .RepoDigests 0}}'
