# CLP de TV y Video › Pantallas › 55 a 64 Pulgadas con nuestras medidas (escritorio)

**Fecha:** 2026-12-02 15:07
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Después de armar los niveles 2 a 4 de TV y Video con las medidas del manual (entrada
`2026-12-02_14-46_clp-de-tv-y-video-niveles-2-a-4.md`), Alan pidió hacerlos también con nuestras medidas, como copias
nuevas. Nuestras medidas son las de la sección «Caso de uso DESK»: página de 1280 px = 32 + panel de 292 + 16 +
columna de 908 + 32.

Se copiaron los tres frames DESK de Computadoras y tablets (`133:55718`, `133:57067`, `133:58021`), que no se tocaron,
y se les pasó el contenido de las versiones con medidas del manual. Quedan en la página «page designer» del archivo
`WyaiH0YVrlOXPQfnQgemSO`, en y = 4210, a la derecha de esas versiones:

| Vista | Nodo | Encabezado |
|---|---|---|
| Nivel 2 · TV y Video | `283:55184` | `286:52896` |
| Nivel 3 · Pantallas | `283:57029` | `286:52899` |
| Nivel 4 · 55 a 64 Pulgadas (último nivel) | `283:58466` | `286:52902` |

**Qué se pasó tal cual de la versión con medidas del manual:**
- El panel de árbol y facets completo, porque mide 292 px en las dos.
- La barra de tabs, con las 9 categorías de Tecnología. Termina a los 1101 px y cabe en la página.
- El encabezado. En el nivel 4, el contador conserva el estilo de la parte entre comillas.
- Chips: 4 en el nivel 2 y 6 en el nivel 3. Los de DESK que sobraban se quitaron.
- Títulos de módulo («Imperdibles en TV y Video», «Complementa tu pantalla»…) y textos de Imperdibles.
- Las 87 tarjetas de producto, una por una: nombre, precio, precio de lista, descuento o MSI, «Internacional» y foto.
  Se comprobó que las 87 coinciden con la versión con medidas del manual.
- Los 7 banners de los carruseles (fotos generadas con IA, sin texto).
- Tiendas oficiales (Samsung, Steren, Fussion, Telmov y HP) sin el texto encima, y marcas destacadas (Samsung, LG,
  Hisense, TCL y Xiaomi). En DESK había 7 marcas: se quitaron las 2 que sobraban.

**Espacios de imagen con nuestras medidas** (los de DESK, sin cambios):

| Módulo | Medida (px) |
|---|---|
| Banner de los carruseles | 214 × 397 |
| Imagen de producto | 212 a 215, cuadrada |
| Imperdibles | 209 × 209 |
| Tiendas oficiales | 257 × 160 |
| Marcas destacadas | 176 × 100, con el logotipo centrado en un área de 144 × 68 (16 px de margen) |

Las fotos son las mismas de la versión con medidas del manual y llenan cada espacio. En tiendas y banners se recorta un
poco el ancho, porque la proporción de nuestras medidas es distinta.

**Revisión con capturas.** Los recortes que quedan son los mismos que en los frames DESK de origen: la 5.ª tarjeta de
cada carrusel, la 5.ª tienda y el 6.º chip del nivel 3, que se ven al desplazar con las flechas.

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`, página «page designer»: tres frames nuevos y sus encabezados. Los frames DESK de origen
  y las versiones con medidas del manual no se tocaron.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Para tener la ruta de TV y Video con las dos medidas: la del manual de Page Designer y la nuestra (DESK), igual que
Computadoras y tablets.

**Pendiente:**
- Confirmar con Jess los supuestos de la entrada anterior: el nivel 4 como propuesta, el contador de 22 y Xiaomi.
- Tablet y móvil de esta ruta.
