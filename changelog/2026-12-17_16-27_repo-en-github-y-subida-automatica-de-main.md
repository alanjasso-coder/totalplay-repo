# Repo privado en GitHub y subida automática de `main` tras cada commit

**Fecha:** 2026-12-17 16:27
**Tipo:** Configuración
**Requisitos:** Ninguno

## Qué se hizo

El repo, que solo existía en la máquina de Alan, ya tiene respaldo remoto y se sube solo.

- **Repo creado** en GitHub vía Composio (el CLI de Composio tiene GitHub conectado): `alanjasso-coder/totalplay-repo`, **privado** y creado vacío (sin README ni licencia). Es una cuenta personal con plan gratuito.
- **Primer intento de subida por HTTPS falló** (`Authentication failed`): GitHub ya no acepta la contraseña de la cuenta, y yo no tengo credenciales para `git`. Alan pidió automatizar las subidas porque iba a hacer varios cambios, y un token fino caduca.
- **Llave SSH solo para este repo** (`~/.ssh/totalplay_repo`, ed25519, sin frase de paso, permisos 600), registrada en GitHub como **llave de despliegue con escritura** de `totalplay-repo` (id 173615840). Antes de confiar en el servidor se comparó la huella de GitHub servida por el puerto 22 con la que publica por HTTPS (`api.github.com/meta`): coincidían, y solo entonces se guardó en `known_hosts`.
- **Configuración del repo:** `core.sshCommand` apunta a esa llave (`IdentitiesOnly`, `BatchMode`, `StrictHostKeyChecking=yes`, para que nunca se quede esperando una contraseña) y el remoto `origin` pasó a `git@github.com:alanjasso-coder/totalplay-repo.git`.
- **Primera subida:** `git push -u origin main`, solo `main` y sin los respaldos de ~9 GB. Verificado: GitHub tiene una única rama, `main`, en el commit `f82d67c`, igual que el local (42 commits), y `main` sigue a `origin/main`.
- **Hook `post-commit`** (`.git/hooks/post-commit`): tras cada commit en `main` ejecuta `git push origin main:main` en segundo plano. Nunca fuerza, siempre termina con 0 (no bloquea el commit) y deja el resultado en `.git/subida-github.log`. Probado a mano: «Everything up-to-date / OK».
- Antes de subir se revisó lo alcanzable desde `main`: ~0.47 GB sin comprimir, el archivo más grande de 47.6 MB (límite de GitHub, 100 MB), sin tokens ni `.env` reales (solo `.env.example`) y sin transcripciones, que nunca estuvieron en `main`.

## Qué se modificó

- `README.md`: nueva sección «Dónde vive y cómo se sube» (repo, qué se sube, subida automática, cómo comprobarla, qué hacer si se rechaza un push, cómo apagarla y revocar el acceso).
- `docs/estructura-del-repo.md`: el pendiente 1, «Respaldo remoto», pasa a resuelto, con la salvedad de la cuenta personal.
- Fuera del repo: `~/.ssh/totalplay_repo` y `.pub`, `~/.ssh/known_hosts`, `.git/config` (`core.sshCommand`, `origin`) y `.git/hooks/post-commit`. Nada de eso se versiona.

## Por qué

Alan va a hacer varios cambios y no quería subirlos a mano cada vez, ni depender de un token que caduca. La llave de despliegue solo da acceso a este repo (no a su cuenta), se revoca desde GitHub y no expira. El hook solo sube `main` con un refspec explícito para que los respaldos locales (`refs/original`, `refs/codex/…` y `respaldo-antes-de-quitar-pdfs`) no viajen por accidente.

## Qué queda pendiente

- **Cada commit en `main` sube de inmediato**, sin paso de revisión. Los commits siguen haciéndose solo cuando Alan lo pide.
- **Los cambios del FigJam** (sección de financiamiento, board de la auditoría y los changelogs `2026-12-17_10-44…` y este) se commitearon después de montar la subida automática, así que subieron solos en cuanto se hizo el commit.
- **Cuenta personal:** el repo incluye entregables de Hibrids y presentaciones estratégicas de Totalplay. Si Multiplica o Totalplay exigen otro lugar, hay que moverlo y volver a montar la llave y el hook.
- **Autor de los commits:** salen como `alan jeremy jasso vargas <alanjasso@MacBook-Pro-de-alan.local>`, un correo local que GitHub no asocia a su cuenta. Cambiarlo reescribe historial, y como el hook no fuerza, habría que forzar el push a mano; solo si Alan lo pide.
- **Reescribir historial** (como con los PDFs) hará que el hook falle sin forzar: se verá en `.git/subida-github.log` y lo decide una persona.
- **El hook vive solo en `.git/`:** en otra máquina o copia hay que montarlo de nuevo.
- **No se tocaron** los refs de respaldo (`refs/original`, `refs/codex/…`, `respaldo-antes-de-quitar-pdfs`), que siguen pesando ~9 GB en local.
