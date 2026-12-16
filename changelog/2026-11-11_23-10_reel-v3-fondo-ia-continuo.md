# Reel v3: fondo de IA continuo

**Fecha:** 2026-11-11 23:10
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

Se integraron los cuatro clips de Flow en el reel de prueba, con fundidos entre ellos, de modo que el
fondo generado con IA cubre los 30 s:
- 0–7 s: intro;
- 6–22.6 s: ambiente en bucle;
- 21.8–27.6 s: ecosistema;
- 26.9–30 s: cierre.

De cada clip había dos versiones (a y b) y se eligió la «a» de las cuatro. Los motivos están en
`reel-prueba/README.md`.

Para que todo tenga coherencia:
- Se quitó lo que el código duplicaba: partículas, líneas del ecosistema y línea dorada del cierre.
- Los iconos de TV e Internet se alinearon con los nodos de Veo.
- El cierre repite la composición del intro (logo, lema y la luz por debajo).

La música de Vids sigue igual. Se revisaron fotogramas del MP4 final: el destello del cierre tapaba el
lema y se corrigió antes del render.

## Qué se modificó

- `Presentación líderes 2026/reel-prueba/reel-prueba-totalplay-shop-v3.mp4` y `poster-v3.jpg`:
  **nuevos**.
- `Presentación líderes 2026/reel-prueba/clips-ia/`: los ocho clips de Flow (a y b de cada uno).
  `01-intro.mp4` se renombró a `01-intro-a.mp4`.
- `Presentación líderes 2026/reel-prueba/fuente/reel.html`: los cuatro fondos de IA, fundidos y
  posiciones.
- `Presentación líderes 2026/reel-prueba/README.md`: la v3, la elección de clips y cómo rehacerlo.

## Por qué

Alan generó en Flow los clips que faltaban y pidió integrarlos todos y darle coherencia al reel.
