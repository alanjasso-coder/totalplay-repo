# Teléfono de la mesa sin flotar (cine v2 · v8d)

**Fecha:** 2026-12-15 16:00
**Tipo:** Fix
**Requisitos:** Ninguno

## Qué se hizo
Alan revisó la v8c y mandó dos capturas (0:39): la textura del teléfono de la mesa «flotaba» sobre el fondo, sin el teléfono debajo; dijo que era lo único que quedaba. Se corrigió como **v8d** (mismo audio de 125 s):

- **Causa.** A partir del cuadro ~924 (38.5 s) la cámara pasa pegada al teléfono y este sale por la derecha y por abajo. El ajuste por máscara se rendía al tocar el borde del encuadre y la extrapolación lineal dejaba la textura corta y flotando (a 38.8 s su borde inferior estaba en y≈985; la pantalla real seguía por debajo del cuadro). Además la cámara desenfoca ese teléfono y la textura seguía nítida.
- **Cuadrilátero medido sobre los bordes visibles** (cuadros 906–946): se segmenta la cara del teléfono, se descartan los puntos pegados al borde del encuadre y se ajusta una recta a cada lado visible; las esquinas con dos lados medidos salen de su cruce y lo que queda fuera de cuadro sigue una tendencia suave. Se probó antes una reconstrucción 3D con la cámara de la laptop y se descartó (error de validación 29 px de media).
- **Desenfoque de profundidad de campo** igual al que gana el teléfono real (se mide en su borde superior): σ extra de 0 a 7.6 px de 1080p.
- **Salida más tardía:** la textura se desvanece entre 39.14 y 39.24 s, cuando la pantalla ya casi no está en cuadro (antes 39.05–39.20 s).

## Qué se modificó
Bajo `Presentación líderes 2026/Fin de año/`:
- Nuevos: `cine-v2/fuente/ajustar_tel_mesa_v8d.py`, `cine-v2/fuente/tel_mesa_v8d.json`, `cine-v2/fuente/componer_pantallas_v8d.py`, `cine-v2/fuente/prueba_3d_tel_mesa_v8d.py` (prueba descartada, se conserva como registro), `cine-v2/graficos/cine_v2_graficos_faseB_v8d_1080p.mp4` (125 s, sin audio) y `cine-v2/mezcla/cine_v2_v8d_completo_A_1080p.mp4` (con audio, **el entregable**).
- Modificados: `cine-v2/Gráficos (15 dic).md` (sección «Cambios de la v8d») y `Cine v2 · plan del video (guion largo en plano secuencia).md`.
- Intactos: la v8c y anteriores (gráficos y mezclas), el audio, la capa de textos y el corte base. Solo se rehízo el tramo 750–999 y se empalmó con los demás tramos de la v8c.

## Por qué
El teléfono de la mesa es uno de los tres dispositivos de «homologamos experiencias» y su salida se ve justo cuando la cámara se acerca a la laptop; una textura que flota sobre un fondo vacío rompe la ilusión de que la imagen está en el dispositivo. En la v8c lo había dejado anotado como «casi invisible» (45 px de desajuste): sí se veía.

## Sin verificar
No se ha visto en movimiento ni escuchado: revisado en hojas de contacto de los cuadros 924–944, medidas de aceleración de las esquinas y comparación de los cuadros no tocados con la v8c. Los cuadros del tramo rehecho (750–999) difieren de la v8c por la recodificación (PSNR ≈ 43 dB, sin cambio visible esperado). La textura del teléfono se ve muy borrosa en los últimos cuadros (38.9–39.1 s); es el desenfoque que tiene el teléfono real y se puede reducir si Alan lo prefiere. La tableta de la izquierda no se tocó (su borde derecho queda a pocos píxeles del real). Siguen abiertos los puntos de la v8c: la mezcla B no se rehízo, «créditos activados», la base del +40 %, 200 mil frente a 202 mil pedidos, la voz `12a` y no hay 4K.
