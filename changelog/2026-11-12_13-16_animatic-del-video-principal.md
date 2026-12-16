# Animatic del video principal

**Fecha:** 2026-11-12 13:16
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

Se armó el animatic de 60 s del video principal para la reunión de líderes, solo con la tienda en
línea. Sale del storyboard técnico que mandó Jess y de su infografía (`image (1).png`), con cuatro
decisiones de Alan:
- el look del PDF de Anabel: fondo casi negro, cintas de luz azul-magenta, magenta y Avenir;
- 60 s en lugar de 75;
- sin locución;
- sin la escena de datos.

**Seis escenas:**
- apertura;
- tienda en línea, con ocho categorías;
- home de escritorio en una laptop;
- tres celulares;
- exploración hasta el botón de compra;
- cierre.

**Cómo se hizo:** la animación se hizo con código, con los tiempos y los easings de la tabla del
storyboard.
- **Fondos:** los clips de Flow del reel de prueba, recoloreados con ffmpeg. No se gastaron créditos.
- **Pantallas:** son provisionales, capturas del sitio publicado. Lo dice una etiqueta en pantalla, y
  se cambian por las del Figma de Navidad cuando estén.
- **Música:** también es provisional, la pista del reel encadenada a 60 s. El prompt para la
  definitiva en Vids está en el README.

**Revisión:** se revisaron fotogramas de todas las escenas antes del render final. Se corrigieron:
- la línea de luz que cruzaba el texto de la apertura;
- un celular que tapaba el texto;
- la transición del listado a la ficha;
- una franja negra en el cierre.

## Qué se modificó

- `Presentación líderes 2026/video-principal/`: **nuevo**.
  - `README.md`: escenas, decisiones, qué es provisional, cómo se rehace y cómo pasar a la versión
    final.
  - `animatic-v1-60s.mp4`, `escenas-v1.jpg` y `musica-60s-provisional.m4a`.
  - `fuente/`: `animatic.html`, `render.mjs`, los scripts de captura y `preparar-assets.py`, con las
    capas de pantalla en `assets/`.
- `Presentación líderes 2026/README.md`: estado, la tabla de archivos (video principal, infografía y
  PDF) y los pendientes.
- Insumos que añadió Alan: `Presentación líderes 2026/image (1).png` y
  `Presentación líderes 2026/Totalplay - JALMO27_120326.pdf`.

## Por qué

En la retro del 12 nov se pidió un video de un minuto, solo de la tienda, con el diseño aprobado. El
animatic deja la estructura, el ritmo y los textos listos para validarlos ya, sin esperar las
pantallas de Navidad.
