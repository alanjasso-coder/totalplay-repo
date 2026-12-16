# Teléfono sin pantalla blanca, banner desde los 43 s y landing desde los 48 s (cine v2 · v8j)

**Fecha:** 2026-12-15 21:45
**Tipo:** Feature
**Requisitos:** Ninguno

## Qué se hizo
Alan vio la v8i y señaló que el teléfono de la mesa se ve blanco a los 34 s y vuelve a quedar blanco al salir (~38 s), y pidió que el banner navideño verde aparezca desde los 43 s y la landing de sellers desde los 48 s. Resultado: **v8j** (mismo audio, mux de exactamente 125 s).

- **Teléfono:** la home entra con el mismo fundido que las demás pantallas (34.62 s) y se mantiene hasta que el teléfono sale del cuadro. Esquinas nuevas de 826 a 945: seguimiento ECC (homografía) hacia atrás desde el cuadro 840 bajo el destello; de 840 a 925 las cuatro aristas más largas del contorno de la máscara por color; de 926 a 945 los bordes visibles medidos en la v8d. Hasta el 839 el recorte es el cuadrilátero seguido con esquinas redondeadas.
- **Laptop:** el banner de Figma (`C3CXTEKITTvZQWXsqnwSg9`, nodo `3541:10992`) va entre las categorías y «Tendencias del momento» en una textura nueva; asoma a los 43 s y queda completo a los 44.2 s. La landing de sellers entra a los 48.10 s (antes 49.25 s) y sus gestos de scroll se adelantan ~1 s.
- **Duración:** el mux queda en 125.000 s (la v8i marcaba 124.9997 s y el reproductor mostraba 2:04).

## Qué se modificó
Bajo `Presentación líderes 2026/Fin de año/`:
- Nuevos: `cine-v2/fuente/componer_pantallas_v8j.py`, `cine-v2/fuente/ajustar_tel_mesa_v8j.py`, `cine-v2/fuente/tel_mesa_v8j.json`, `video-corto-40s/fuente/assets/pantallas/home_d_ninja_navidad_v2.png`, `cine-v2/graficos/cine_v2_graficos_faseB_v8j_1080p.mp4` y `cine-v2/mezcla/cine_v2_v8j_completo_A_1080p.mp4` (**el entregable es la v8j**).
- Modificados: `cine-v2/Gráficos (15 dic).md` (sección «Cambios de la v8j») y `Cine v2 · plan del video (guion largo en plano secuencia).md`.
- Intactos: la v8i y anteriores, `home_d_ninja.png`, `home_d_ninja_navidad.png`, el audio, los textos y el corte base. Se rehicieron los cuadros 750–1499 (7 procesos, ~3 min) y se empalmaron con `-c copy`.
- Figma: solo lectura; no se modificó ningún frame.

## Por qué
Una pantalla que arranca blanca mientras las demás ya tienen interfaz, y que se vuelve blanca al salir, rompe la ilusión del plano secuencia. El banner y la landing se adelantan para que el recorrido de la laptop llegue antes al momento navideño y a sellers, como pidió Alan.

## Sin verificar
No se ha visto en movimiento ni escuchado: revisado en hojas de contacto (cuadros 828–850 y 920–943 del teléfono, 43–48.6 s de la laptop) y 20 cuadros de prueba. Fuera de 750–1499 los cuadros son idénticos a la v8h; ffprobe: 3000 cuadros, 125.000 s; costuras sin saltos. **Pendiente:** la etiqueta «PORTAL DE SELLERS» (capa de textos) entra a los 47.4 s, ~0.7 s antes de la landing; la voz no se movió. Los cuadros 826–831 muestran el teléfono con la pantalla beige del clip (el fundido de todas las pantallas arranca a 34.62 s). La tableta de la izquierda sigue estirada 1.3×.
