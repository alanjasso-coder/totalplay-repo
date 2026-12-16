# Video de fin de año: primera retro de Rafa (desglose de pedidos y línea 06)

**Fecha:** 2026-12-14 12:30
**Tipo:** Funcionalidad
**Requisitos:** Ninguno

## Qué se hizo
Rafa vio el borrador (MUS_C + voz femenina): «lo veo bonito» y se lo pasó a Anabel (su retro falta). Pidió dos
cambios: que la línea 06 diga que la tienda es **para todos** (no solo México) y que se agreguen los **pedidos
entregados**: más de 170 mil en Shop y más de 32 mil en restaurantes. Alan confirmó que sí se nombra «restaurantes»
y que el mensaje es «abierto a todos».

- **Desglose de pedidos** (`fuente/video.html`, escena 42–47 s): bajo el «+200,000 pedidos entregados» entran
  «+170,000 en Shop» (44.55 s) y «+32,000 en restaurantes» (44.8 s), blancos, a la izquierda; quedan ≥ 2 s. La suma
  (202,000) respalda el «+200,000». Se redibujaron solo los cuadros 1250–1420 y se reconstruyó el video:
  `video-corto-40s/teaser_v3_borrador_vozF_1080p.mp4` (borrador; todavía con la línea 06 vieja).
- **Prompt de voz para la línea 06** (`paquete-flow-upgrade/pegar/PARTE_E_VOZ_LINEA_06.txt`): tres frases × dos lecturas
  con la misma voz femenina (06A «Más que abrir las puertas a todo México… es para todos.» · 06B «Abrimos las puertas…
  a todos.» · 06C «Una tienda abierta para todos.»). Sin marcas ni cifras. Hay que escribir el nombre de la voz antes
  de pegarlo.
- **Dudas aclaradas:** la aprobación de marca de los logos de los socios ya está dada. «Plazos fijos» son pagos a
  plazos **con costo de financiamiento** (la transcripción del 10 dic lo dice): la escena no debe decir «sin intereses»
  ni «sin costo».

## Verificado
ffprobe: 60.000 s, 1920×1080, 30 fps, 1,800 cuadros. Cuadros a 44.6, 45.4 y 46.6 s: el desglose se lee y no cruza la cara.

## Sin verificar
No se ejecutó la ronda de voz de la línea 06; el audio del borrador sigue igual. Sin 4K. Siguen sin definir qué
cuenta como «crédito activado» y si el +40 % es en pesos o en unidades. Falta la retro de Anabel.
