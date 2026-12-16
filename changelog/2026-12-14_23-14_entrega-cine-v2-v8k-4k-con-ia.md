# Entrega de Cine v2 v8k en 4K con IA

**Fecha:** 2026-12-14 23:14
**Tipo:** Feature
**Requisitos:** Ninguno

## Qué se hizo

Se aplicó superresolución neuronal 2× con VideoToolbox a todos los cuadros del MP4 v8k ya compuesto. Se usaron regiones con solapamiento y un ajuste limitado de luminancia para conservar el aspecto de las escenas, las interfaces, los gráficos y los destellos. El MP4 se codificó en H.264 y recibió por copia directa la pista AAC del máster.

## Qué se modificó

- [Corte completo en 4K](<../Presentación líderes 2026/Fin de año/cine-v2/mezcla/cine_v2_v8k_completo_A_4K_IA.mp4>).
- Se añadió la entrega a las notas del plan 4K, a las de gráficos y al historial del guion.

## Por qué

Alan pidió entregar el corte completo en 4K con IA conservando la edición de la v8k.

## Verificación

- 3840 × 2160, 24 fps, 3000 cuadros y 125.000 s. Coinciden las marcas de tiempo de todos los cuadros con las de la v8k.
- Coinciden los datos codificados, la configuración y los tiempos de los 5861 paquetes AAC.
- Se compararon los 3000 cuadros reducidos a 1080p con la v8k. El SSIM medio fue 0.98876 y el mínimo 0.97893. Se revisaron cuadros del teléfono de la mesa, banner verde, portal de sellers, socios y cierre.
- SHA-256 del archivo de 654,682,328 bytes: `fd75ee3565a657fd5a66b112bd5683fa05d1b123ff5e9445b58705a8e7c248ec`.
