# Paquete para Claude en Chrome · upgrade cinematográfico de 60 s

**Fecha:** 2026-12-11. Todo lo que está aquí es **seguro para subir a la cuenta de Alex**: no lleva cifras, marcas,
nombres ni datos del negocio.

## Qué hay

| Carpeta o archivo | Para qué |
|---|---|
| `pegar/PARTE_A.txt` | Reglas, inventario de créditos y clips C01–C06. Se pega primero. |
| `pegar/PARTE_B.txt` | Clips C07–C13. Se pega cuando termine la A. |
| `pegar/PARTE_C.txt` | Voz en off (10 líneas, voz femenina y masculina), música (3 opciones) y borrador en Vids. |
| `pegar/PARTE_D_SOLO_VOZ.txt` | Ronda aparte **solo de voz** (autónoma, no necesita A–C): 10 líneas + la frase completa de cierre, en una voz femenina y una masculina. Se usa porque la primera ronda no devolvió voces. |
| `pegar/PARTE_E_VOZ_LINEA_06.txt` | Ronda 3 · voz: la línea 06 reescrita por la retro de Rafa («para todos»), 3 frases × 2 lecturas, más una línea opcional para plazos fijos, con la misma voz femenina. La voz es **Jori** (Gemini TTS en AI Studio), ya escrita en el archivo. |
| `pegar/PARTE_F_CLIP_C14_RESTAURANTE.txt` | Ronda 3 · video: un clip nuevo (C14, restaurante) para «+32,000 pedidos en restaurantes». Autónomo. |
| `refs/REF_00_paleta.png` | Paleta roja y dorada y el degradado de referencia. |
| `refs/REF_01` a `REF_07` | Composiciones **sin texto, cifras ni logos** del animático; sirven de referencia de composición y de color. |
| `entrada/` | Donde Alan deja lo que Claude en Chrome descargue (clips, voces, música), con los nombres que pide el prompt. |

La versión comentada del prompt (con la lógica de cada clip) está en
`../Prompt para Claude en Chrome v2 (upgrade cinematográfico 60 s).md`, y el plan de montaje en
`../Hoja de montaje v2 (60 s).md`.

## Cómo se usa

1. En el Chrome de Alex, abre el panel de Claude y adjunta `refs/REF_00` a `REF_07` en el primer mensaje.
2. Pega `PARTE_A.txt`. Claude hace el inventario, sigue con C01–C06 y entrega su reporte.
3. Pega `PARTE_B.txt` (C07–C13) y después `PARTE_C.txt` (voz, música, Vids).
4. Copia los archivos descargados a `entrada/` y avisa a Claude Code para el montaje.

## Decisiones tomadas

- **Sin prueba barata** (Alan, 11 dic): se genera en orden de prioridad y solo se detiene por pago, términos,
  captcha, verificación o falta de créditos.
- **Orden de prioridad si faltan créditos:** C01, C13, C02, C03, C10, C11, C09, C06, C07, C12, C04, C05, C08.
- **Lo que no se sube:** el animático (lleva cifras y marcas), las pantallas del portal, los logos de los socios.
- **Lo que falle** se queda con la animación del animático v1.

## Estado

Ronda 1 (A–C) ejecutada: volvieron los 13 clips y 2 pistas de Lyria (en `entrada/clips` y `entrada/musica`); **no volvieron voces**. Ronda 2 (`PARTE_D_SOLO_VOZ.txt`) ejecutada: volvieron 22 tomas `VO_F_*`/`VO_M_*` (en `entrada/voz/tomas/`); Alan eligió la femenina. La pista de fondo elegida es `entrada/musica/MUS_C_60.mp4`. El montaje del borrador v2 ya está hecho (ver `../Hoja de montaje v2 (60 s).md`).
