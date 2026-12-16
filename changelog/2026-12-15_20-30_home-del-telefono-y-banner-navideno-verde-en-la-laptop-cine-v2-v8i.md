# Home en el teléfono de la mesa y banner navideño verde en la laptop (cine v2 · v8i)

**Fecha:** 2026-12-15 20:30
**Tipo:** Feature
**Requisitos:** Ninguno

## Qué se hizo
Alan pidió dos cosas sobre la v8h: que la home volviera a verse en el teléfono de la mesa (ahora que se mide su pantalla real) y que la home de la laptop (desde los 42 s) siguiera activa hasta los 49 s, hasta que apareciera el banner navideño verde, que está en el prototipo de Figma; después aclaró que solo se implementara ese banner y el resto del sitio fuera el en vivo. Resultado: **v8i** (mismo audio de 125 s).

- **Teléfono de la mesa:** la máscara de la pantalla (por color) da también las cuatro esquinas (rectas ajustadas a cada lado, atípicos descartados, suavizado en el tiempo). La home móvil real se pega con homografía a esas esquinas, con la proporción aparente de cada cuadro, y se recorta con la máscara. Rango 836–933.
- **Laptop:** el banner «Navidad en Totalplay Shop» (Figma `marketplace-UX/UI-refinement`, frame «(B)-home-look-and-feel», nodo `3541:10992`) se empalma en la captura en vivo de la home, justo después de «Tendencias del momento»; el scroll baja hasta dejarlo a la vista a los ~48.5 s y la landing de sellers entra a los 49.25 s (antes 47.35 s), con sus gestos de scroll desplazados.

## Qué se modificó
Bajo `Presentación líderes 2026/Fin de año/`:
- Nuevos: `cine-v2/fuente/componer_pantallas_v8i.py`, `cine-v2/fuente/ajustar_tel_mesa_v8i.py`, `cine-v2/fuente/tel_mesa_v8i.json`, `video-corto-40s/fuente/assets/pantallas/home_d_ninja_navidad.png` (captura en vivo + banner), `…/banner_navidad_figma_1x.png`, `cine-v2/graficos/cine_v2_graficos_faseB_v8i_1080p.mp4` y `cine-v2/mezcla/cine_v2_v8i_completo_A_1080p.mp4` (**el entregable es la v8i**).
- Modificados: `cine-v2/Gráficos (15 dic).md` (sección «Cambios de la v8i») y `Cine v2 · plan del video (guion largo en plano secuencia).md`.
- Intactos: la v8h y anteriores, `home_d_ninja.png`, el audio, los textos y el corte base. Se rehicieron los cuadros 750–1499 (7 procesos, ~3 min) y se empalmaron con `-c copy`.
- Figma: solo lectura (`C3CXTEKITTvZQWXsqnwSg9`); no se modificó ningún frame.

## Por qué
Con la máscara real de la pantalla ya no hay desalineación que obligue a quitar la interfaz, y la home en el teléfono hace coherente el plano con la de la laptop. El banner verde cierra el recorrido de la home con el momento navideño que está en el prototipo, sin mezclar el resto del Figma con el sitio en vivo.

## Sin verificar
No se ha visto en movimiento ni escuchado: revisado en hojas de contacto (cuadros 834–940 del teléfono y 45–54.5 s de la laptop), 4 cuadros de prueba del teléfono y 10 de prueba en total. Fuera de 750–1499 los cuadros son idénticos a la v8h; costuras sin saltos. **Pendiente:** la etiqueta «PORTAL DE SELLERS» (capa de textos) sigue entrando a los 47.4 s, sobre la home y el banner; la voz no se movió. Hasta el cuadro ~836 el teléfono se ve como en el clip y la home entra con el fundido de 34.88 s. La landing se desplaza ~30–50 % más rápido para llegar a los 53.3 s. El banner de Figma es 1×: se ve a 2× con Lanczos (sin ganar nitidez, suficiente a este tamaño). La tableta de la izquierda sigue estirada 1.3× (no se tocó).
