# Superpromo e imágenes nuevas en Deportes · Nivel 2

**Fecha:** 2026-12-11 09:12
**Tipo:** Diseño (prototipo en Figma)
**Requisitos:** ninguno

## Qué se hizo

Alan pidió dos cosas sobre el nivel 2 de Deportes (Navegabilidad `MWkhxOKC4UyTPqy5XH61sA`, frame
`1193:14011`): que la primera tarjeta de Productos destacados fuera «Superpromo» y que ninguna
imagen se repitiera, con una imagen acorde a lo que dice cada tarjeta. También pidió que valiera
para todas las pantallas de Experiencias.

- **Superpromo:** la primera tarjeta (`1193:14647`, el hueco de «Promo exclusiva») ya muestra la
  franja con rayo sobre la tarjeta, con el texto «Superpromo». Está armada igual que la de «Promo
  exclusiva» del nivel 1: la franja sobresale por encima y el borde degradado rodea solo la tarjeta.
  Se conserva el precio real del producto. No se inventó descuento ni precio anterior, porque el
  Shop no trae ninguno.
- **Imágenes del nivel 2:** 28 imágenes generadas con IA, una por tarjeta, todas distintas. Son las
  20 de Productos destacados, las 4 de «Imperdibles», las 3 del carrusel «Para empezar a moverte» y
  la de apoyo del carrusel. Antes, 18 usaban la misma foto de Sportium y 10 repetían 3 fotos de
  Gotchamanía.
- **Qué muestra cada una:** la membresía o el plan que dice la tarjeta. Titular y Agregado, fin de
  semana y anualidad, Gama «a» y «b», Mayor 65, inscripción individual y grupal. Las de Gotchamanía
  siguen el tipo de juego: laser, duo, gel, fiesta de cumpleaños, grupo completo, briefing de
  seguridad y partida en acción. Sin texto, sin logos y sin look navideño.
- **Otras pantallas:** se contaron las imágenes visibles de las tres. El nivel 1 tiene 52 y la
  tienda 3, todas distintas, así que no se tocaron. Entre pantallas solo coincide el primer banner
  de la tienda de Sportium, que es a la vez la tarjeta de «Tiendas oficiales» del nivel 2.
- **Espacio en el frame:** el nivel 2 pasó a 4248 px. La nota y el CLP de Tecnología bajaron de
  nuevo (CLP en y=5276) y el frame «Sportium» quedó en 10120 px de alto.
- La nota del nivel 2 se actualizó con las imágenes y la tarjeta Superpromo.

## Archivos modificados

- Figma Navegabilidad, nivel 2 `1193:14011`: 28 imágenes, tarjeta Superpromo y nota `1195:14271`.
- Figma Navegabilidad: posición del CLP de Tecnología `1254:36911` y alto del frame `1179:32799`.
- `img_tpshop/experiencias/deportes/` (28 imágenes nuevas, 1024 px; la de apoyo, 864×1536).
- `docs/roadmap.md` y `CLAUDE.md`: estado del prototipo.

## Notas

- **Panel de Imperdibles:** al terminar, el panel del nivel 2 aparece con el título «Imperdibles
  en Experiencias» y los tonos navideños rojo y crema del nivel 1. No lo cambié en esta sesión:
  parece una copia que Alan pegó dentro del bloque. Las imágenes nuevas ya están en ese panel. No
  lo toqué.
- **Fotos reales:** las del Shop ya no están en el nivel 2. Siguen en el Shop y las usadas antes
  están en `img_tpshop/experiencias/`.
- **Superpromo en otras pantallas:** el nivel 1 y el CLP de Tecnología siguen con «Promo exclusiva».
- **Verificación:** capturas de Productos destacados, Imperdibles y el carrusel, y un conteo de
  imágenes distintas por pantalla. No se revisó el prototipo.
- **Créditos de IA:** se usaron créditos de IA de Figma: 28 imágenes, una llamada por imagen. Cada
  una consume créditos del plan del archivo.

## Por qué

Los 13 productos de Sportium comparten una sola foto en el Shop, y eso hacía que el nivel 2 se
viera repetido. Con una imagen por tarjeta, acorde a su nombre, cada producto se distingue sin
inventar datos. La franja Superpromo marca el hueco promocional igual que en el nivel 1.
