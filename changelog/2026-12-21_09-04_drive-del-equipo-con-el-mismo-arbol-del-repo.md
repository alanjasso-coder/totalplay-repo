# Drive del equipo con el mismo árbol que el repo

**Fecha:** 2026-12-21 09:04
**Tipo:** Configuración
**Requisitos:** Ninguno

## Qué se hizo

- **Carpeta raíz en Google Drive** «Totalplay Marketplace · Drive del equipo», con el mismo árbol y los mismos
  nombres que el repo. La regla: una carpeta de Drive es la carpeta del repo con su misma ruta. GitHub sigue siendo
  la fuente de verdad del texto; el Drive guarda lo que GitHub no aguanta (archivos de más de 100 MB) y sirve de
  entrada para quien no usa GitHub.
- **Carpetas creadas:** `00-Traspaso` (la carpeta de los 6 archivos de traspaso, movida y renombrada),
  `portal-web/10…70`, `fuentes/documentacion-contextual/documentos-estrategicos/{vision-estrategica,tech-y-personalizacion}`,
  `archivo/rediseno-app` y `Presentación líderes 2026/{video-v12, Fin de año/cine-v2/mezcla, Fin de año/video-corto-40s}`.
- **Un Léeme por carpeta** (Google Doc) más un Léeme raíz con la tabla «carpeta de Drive ↔ carpeta de GitHub», lo que
  no está en Drive y cómo agregar algo. Las etapas de `portal-web` no tienen originales pesados: todo cabe en GitHub.
- **Qué se eligió subir.** Solo lo pesado, según lo acordado con Jeremy: los 3 videos vigentes, 2 videos 4K de apoyo
  (`video_cena_fin_de_año4K.mp4`, del 14 dic, anterior a v8k; y `loop_video_cena_vozF_4K.mp4`) y los 4 PDF de Hibrids de
  más de 100 MB (dos son el mismo archivo con otro nombre). Son 9 archivos, unos 2.2 GB. No se copiaron los
  documentos de texto ni las transcripciones, para que no haya dos copias que se desfasen.
- **Lo que no se sube.** Unos 13 GB de `Presentación líderes 2026/`: más de cien versiones intermedias, cuadros
  sueltos, audios y archivos de render, que estaban solo en la laptop de Jeremy.
- **Cómo se suben los 9 archivos.** El conector de Drive de la sesión solo acepta el contenido del archivo dentro de la
  llamada, y la herramienta del navegador adjunta hasta 10 MB, así que no sirven para archivos de 100 MB o más.
  Los archivos se dejaron preparados en `Presentación líderes 2026/_para-subir-a-drive/` (clones de los originales,
  en una carpeta que el `.gitignore` ya ignora, una subcarpeta por destino) para arrastrarlos a mano a su carpeta de
  Drive. Al momento de escribir esta entrada, esa subida está pendiente.
- **Documentación al día.** `README.md` (sección «Dónde vive y cómo se sube»), `COMO-CONSULTAR.md`, `TRASPASO.md`
  (sección 6), `fuentes/documentacion-contextual/_indice.md` y `Presentación líderes 2026/README.md` enlazan al Drive.

## Qué se modificó

- `README.md`, `COMO-CONSULTAR.md`, `TRASPASO.md`
- `fuentes/documentacion-contextual/_indice.md`
- `Presentación líderes 2026/README.md`
- Fuera del repo, en Google Drive: la carpeta raíz, 20 carpetas y 10 Léeme.

## Por qué

Jeremy Jasso deja el equipo y pidió un Drive con la misma lógica que GitHub. Los videos y los PDF de Hibrids no caben
en GitHub (el release solo guarda 3 videos) y el acceso a los PDF de Hibrids dependía de un Drive ajeno. Quedan dos
decisiones abiertas: quién es dueño del Drive (hoy lo es Jeremy; hay que transferirlo a Jorge Castillo o a una unidad
compartida) y con quién se comparte la raíz.
