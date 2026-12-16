# Plan para llevar el video cine v2 a 4K, documentado para otro agente

**Fecha:** 2026-12-15 22:50
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo
Alan preguntó cómo se haría el video en 4K y pidió dejarlo documentado para que otro agente (Codex u otro) lo retome y elija entre las tres opciones para el fondo. No se ejecutó nada de la conversión.

- Documento de traspaso con: el límite de fondo (los clips de Flow/Veo son 720p), cómo está armado el pipeline, las opciones A (Lanczos 3×), B (reescalado con IA local) y C (reescalar en Flow y rehacer el corte base) con sus pros y contras y la recomendación (capa propia a 4K + fondo A, probar 5 s y subir a C en los planos clave), los cambios necesarios en la capa de textos y en el compositor (escala S = 2, unidades de cada JSON de geometría, constantes en píxeles, trampa de `shadowBlur` en canvas), recaptura de texturas, banner de Figma a 1×, codificación y entrega, verificación, reglas del proyecto, preguntas para Alan y trampas del entorno.
- Se copiaron al repo las herramientas que vivían en un directorio temporal: verificador de costuras, ejemplos de render por tramos y dos pruebas (esquinas por aristas largas, seguimiento ECC hacia atrás).

## Qué se modificó
Bajo `Presentación líderes 2026/Fin de año/cine-v2/`:
- Nuevo: `Plan 4K (traspaso para otro agente).md`.
- Nuevos: `fuente/herramientas/verificar_costuras.py`, `render_por_tramos_ejemplo.sh`, `render_tramo_ejemplo_v8k.sh`, `esquinas_por_aristas_largas_prueba.py`, `seguimiento_ecc_hacia_atras_prueba.py` (los scripts traen rutas del directorio temporal de esta sesión: hay que adaptarlas).
- Intactos: todas las versiones, el audio y el código del compositor.

## Por qué
Esta sesión se está quedando sin presupuesto y el 4K es un trabajo largo (render de ~45–90 min estimados, decisión sobre el fondo, posible gasto de créditos de Flow). Un documento autosuficiente evita reconstruir el contexto desde el historial.

## Sin verificar
Las estimaciones de tiempo del reescalado con IA y del render a 4K, la disponibilidad y el costo del reescalado en el plan de Flow de Alan y la existencia de las herramientas candidatas no se han comprobado. Nada del 4K se ha probado todavía.
