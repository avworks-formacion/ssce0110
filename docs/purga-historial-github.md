# Retirar datos del histórico del repositorio

Este repositorio es **público**. Borrar un archivo de `main` no lo borra de los
commits anteriores: cualquiera puede recuperarlo con el SHA. Este documento recoge
el procedimiento que se aplicó para retirar un dato concreto (un dominio personal),
cómo se comprobó y **qué queda fuera del alcance de `git`**.

> El SHA exacto del commit antiguo no se escribe aquí a propósito: publicarlo sería
> señalar dónde queda el residuo. Está en `docs/.sha-purgado` (ignorado por git).

## 1. Las tres capas que hay que limpiar

| Capa | Herramienta | Qué pasa si se olvida |
|---|---|---|
| Árbol de trabajo | editar el archivo | sigue en `main` y se publica |
| Contenido en cada commit | `filter-branch --tree-filter` | queda en el histórico navegable |
| **Mensajes de commit** | `filter-branch --msg-filter` | se lee en GitHub aunque el contenido esté limpio |

La tercera es la que casi siempre se escapa: el mensaje es tan público como el código.

## 2. Procedimiento

Con el árbol limpio (si hay cambios locales, apartarlos: `filter-branch` se niega):

```bash
cp .vscode/settings.json /tmp/vscode.bak && git checkout -- .vscode/settings.json

# 1) contenido de todos los commits
git filter-branch --force --tree-filter '
  LIST=$(grep -rIl -i "<cadena>" . 2>/dev/null || true)
  if [ -n "$LIST" ]; then
    echo "$LIST" | while read -r f; do sed -i 's/<cadena>/<sustituto>/gI' "$f"; done
  fi
' -- --all

# 2) mensajes de commit
git filter-branch --force --msg-filter 'sed -e "s/<cadena>/<sustituto>/gI"' -- --all

# 3) limpieza de copias de seguridad y objetos sueltos
git for-each-ref --format='%(refname)' refs/original/ | xargs -r -n1 git update-ref -d
git reflog expire --expire=now --all
git gc --prune=now --quiet

# 4) publicar el histórico reescrito
git push --force origin main

# 5) devolver el cambio local apartado
cp /tmp/vscode.bak .vscode/settings.json
```

`-- --all` incluye ramas **y** las refs de checkpoints de Cline (`refs/cline/...`),
que también guardan árboles completos.

## 3. Comprobación

```bash
# árbol de trabajo (incluye ficheros ignorados)
grep -rniI '<cadena>' . --exclude-dir=.git

# commits cuyos mensajes la mencionan
git log --all --format=%B | grep -ci '<cadena>'

# ficheros, en cualquier commit alcanzable
for c in $(git rev-list main); do git grep -Il -i '<cadena>' "$c" -- ; done

# lo que sirve GitHub de verdad
curl -s https://raw.githubusercontent.com/avworks-formacion/ssce0110/main/README.md | grep -ci '<cadena>'
```

## 4. Lo que GitHub conserva

Tras un `push --force`, GitHub **deja de servir la rama antigua**, pero los commits
quedan como *objetos inalcanzables*: siguen respondiendo si alguien teclea el SHA
exacto (`raw.githubusercontent.com/<org>/<repo>/<sha>/<archivo>`).

No están indexados, no aparecen en el historial ni en búsquedas, pero existen hasta
que GitHub recolecta. Para forzarlo hay que **pedirlo a soporte** (es el cauce
oficial para datos sensibles ya purgados).

## 5. Request de soporte (texto listo)

> **Subject:** Request to purge unreachable objects — `avworks-formacion/ssce0110`
>
> Hello,
>
> A sensitive string (a personal domain name) was removed from the working tree and
> from the entire history of `avworks-formacion/ssce0110` by rewriting history and
> force-pushing (`main` is now clean, verified in the tree and in all commit
> messages).
>
> However, an old commit (`<SHA_ANTIGUO>`) still resolves through
> `raw.githubusercontent.com` and contains the string.
>
> Please run garbage collection on unreachable objects for this repository and clear
> any cached views so those SHAs stop being served.
>
> Thanks.

## 6. Alternativa definitiva

Crear un repositorio nuevo con **un único commit** (histórico colapsado) y archivar
o borrar el actual. Garantiza que no queda nada, a cambio de perder la evolución del
proyecto. Solo tiene sentido si el dato es realmente sensible.

## 7. Lo que `filter-branch` NO toca (revisar a mano)

- [ ] **About**: descripción y *topics* del repo en GitHub.
- [ ] **Issues y pull requests**: títulos, cuerpos y comentarios.
- [ ] **Releases** y notas de versión.
- [ ] **Wikis** (son otro repositorio aparte).
- [ ] **Forks** de terceros: no se pueden reescribir.
- [ ] **Clones locales** en otras máquinas: hay que borrarlos y volver a clonar
      (los SHA han cambiado; un `pull` dará historiales divergentes).
- [ ] **Cachés externas**: Google, archive.org, espejos. Puede pedirse su retirada,
      pero no depende de nosotros.

## 8. Notas de esta ejecución

- Se hicieron **dos pasadas** (contenido y mensajes) más un `amend` final para dejar
  un mensaje legible; cada reescritura cambia **todos** los SHA.
- `.vscode/settings.json` estaba modificado: se apartó y se restauró idéntico
  (`diff` sin diferencias) antes y después de cada pasada.
- Verificado después: árbol de trabajo sin la cadena, `main` sin mensajes que la
  mencionen, `README` publicado con 0 coincidencias y el sitio del curso en 200.
- El repo del sitio de la organización (`avworks-formacion.github.io`) se comprobó
  igual: sin coincidencias.
