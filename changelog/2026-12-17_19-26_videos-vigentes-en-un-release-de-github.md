# Los 3 videos vigentes suben a GitHub como release

**Fecha:** 2026-12-17 19:26
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

- **Release privado `videos-2026-12-17`** en `alanjasso-coder/totalplay-repo`, titulado «Videos vigentes · líderes y
  logros (17 dic 2026)». Lleva 3 archivos, los únicos vigentes:

  | Archivo | Qué es | Duración | Resolución | Peso |
  |---|---|---|---|---|
  | `Totalplay-Shop-v12-4K-UHD.mp4` | Video de Marketplace para la reunión de líderes, v12 (cerrada el 16 nov) | 49.6 s | 3840×2160 | 362 MB |
  | `cine_v2_v8k_completo_A_1080p.mp4` | Video de logros «cine v2», v8k (15 dic), música A | 125 s | 1920×1080 | 166 MB |
  | `teaser_v4_vozF_1080p.mp4` | Teaser corto de logros, v4 con voz | 66.5 s | 1920×1080 | 188 MB |

- **Por qué un release y no un commit.** Git rechaza archivos de más de 100 MB y estos pesan entre 166 y 362 MB.
  Un release admite hasta 2 GB por archivo, no entra al historial (el clon no engorda) y no gasta cuota de
  almacenamiento de Git LFS. Se eligió esa vía con Jeremy.
- **Cómo se subieron.** La herramienta de navegador de la sesión solo adjunta archivos de hasta 10 MB, así que
  Jeremy arrastró los 3 archivos a la página del borrador. Después se comprobó con la API de GitHub que los 3
  estaban en estado `uploaded` con el mismo peso en bytes que los originales, y se publicó.
- **Integridad.** Las notas del release llevan el sha256 de cada archivo. Se calcularon sobre los originales de
  `Presentación líderes 2026/` antes de subirlos y volvieron a coincidir después.
- **Corrección en el release ya publicado.** Las notas decían que el teaser v4 «se mandó a validar a Rafa el 14
  dic». El repo solo tiene el correo redactado (`Presentación líderes 2026/Fin de año/Correo de validación del
  video (v4).md`, con su lista «Antes de enviar» sin marcar). Ahora dicen que se redactó y que no consta que se
  enviara.
- **Documentación al día.** `TRASPASO.md` (frente «Videos» y fila «Videos y material pesado» de la sección 5),
  `COMO-CONSULTAR.md`, `Presentación líderes 2026/README.md` y el comentario de `.gitignore` apuntan al release y
  dicen qué sigue sin estar en GitHub.
- **Dato nuevo en `TRASPASO.md`.** El plan del 4K cita `cine_v2_v8k_completo_A_4K_IA.mp4`, pero ese archivo no existe
  en la carpeta. Existen `cine-v2/mezcla/video_cena_fin_de_año4K.mp4` (4K, 125 s, 14 dic) y
  `video-corto-40s/loop_video_cena_vozF_4K.mp4` (4K, 66.5 s); no consta que sean la v8k y el teaser v4. El
  documento ya no dice que «hay un corte en 4K con IA».
- **Limpieza.** Se borró `Presentación líderes 2026/_para-subir-a-github/`, que solo tenía 3 clones de los
  originales para arrastrarlos. Los originales no se tocaron.

## Qué se modificó

- `TRASPASO.md`, `COMO-CONSULTAR.md`, `Presentación líderes 2026/README.md`, `.gitignore` (solo el comentario)
- Release `videos-2026-12-17` en GitHub (no es un archivo del repo; la etiqueta apunta al commit `04ec5db`)

## Por qué

Era la parte del traspaso que seguía solo en la laptop de Jeremy y la más difícil de reponer: los videos de líderes
y de fin de año. Con los 3 vigentes en GitHub, el equipo puede verlos y reutilizarlos sin pedírselos a él, aunque
el repo siga en su cuenta personal.

## Qué queda pendiente

- **Las más de 120 versiones intermedias, los audios y los frames (~14 GB) siguen solo en la laptop de Jeremy.** Si
  se quieren conservar, hace falta un Drive compartido; el resto se puede descartar.
- **El corte 4K del video de logros** no está localizado: confirmar cuál de los dos 4K es el bueno o regenerarlo con
  el plan del 4K.
- **El release depende del repo.** Si el repo se transfiere a una cuenta del equipo, el release y sus archivos se
  van con él; si se borra el repo, se pierden.
