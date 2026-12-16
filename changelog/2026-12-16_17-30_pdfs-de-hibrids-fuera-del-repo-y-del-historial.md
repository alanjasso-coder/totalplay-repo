# Cuatro PDFs de Hibrids salen del repo y del historial; se consultan en el Drive

**Fecha:** 2026-12-16 17:30
**Tipo:** Refactor
**Requisitos:** Ninguno (cambio interno de organización y de documentación)

## Qué se hizo

Antes de subir el repo a GitHub había que resolver un bloqueo: tres PDFs distintos de Hibrids (cuatro archivos, porque uno está
dos veces con otro nombre) pesan más de 100 MB, el límite de archivo de GitHub, y estaban en el historial desde el 1 oct. Un
`git push` habría sido rechazado completo. Alan pidió sacarlos y documentar que son entregables de Hibrids que se consultan en el
Drive.

- **Salieron del historial** (con `git filter-branch`, quitando por contenido, no por ruta, para cubrir las rutas viejas y nuevas):
  Look&Feel TP APP (146 MB), Guía Estratégica Voz y Tono (105 MB) y Assessment técnico Tech-Data-AI (104 MB, más su copia
  idéntica `TotalPlay-Tech-Data-AI`). Los archivos siguen en el disco de Alan, fuera de Git.
- **Respaldo antes de reescribir:** la rama local `respaldo-antes-de-quitar-pdfs` apunta al historial anterior completo, y
  `filter-branch` dejó además `refs/original/`. No se borraron: se eliminan cuando Alan confirme que todo está bien.
- **Documentado:** `fuentes/documentacion-contextual/_indice.md` tiene una sección nueva con los cuatro entregables, qué es cada
  uno, su peso y el enlace al Drive; las filas de la tabla quedaron marcadas «solo en el Drive». El `.gitignore` los excluye con
  su ruta exacta. Regla nueva en `docs/estructura-del-repo.md` (regla 10) y en `fuentes/README.md` (regla 5): lo que pesa más de
  100 MB no se versiona. `docs/design-system.md` y `docs/architecture.md`, que citan esos PDFs como fuente, dicen ahora dónde
  consultarlos. Los pendientes 1 y 2 de «Pendientes de orden» quedaron al día: el peso de `.git` (~9 GB) viene de un ref de otra
  herramienta, `refs/codex/turn-diffs/…`, que apunta a los videos; `main` no los tiene.

## Qué se modificó

- `.gitignore`, `CLAUDE.md` (árbol de carpetas), `fuentes/README.md`, `fuentes/documentacion-contextual/_indice.md`,
  `docs/estructura-del-repo.md`, `docs/design-system.md`, `docs/architecture.md`.
- Historial de `main`: reescrito para quitar esos blobs. Los hashes de los commits cambiaron; como el repo no tenía remoto, no afecta
  a nadie más.
- Sin tocar: los PDFs en disco, `fuentes/transcripciones/` y el ref `refs/codex/turn-diffs/…`.

## Por qué

GitHub rechaza archivos de más de 100 MB. Los PDFs son entregables de la agencia del rediseño de la app, que está en pausa, y no del
portal web que es el foco. Se pierden del repo pero no del equipo: están en el Drive. El Drive es privado, así que quien no tenga
acceso debe pedirlo a quien los compartió.
