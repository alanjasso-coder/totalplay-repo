# FigJam: bloques de cada zona juntados hacia su esquina superior izquierda

**Fecha:** 2026-12-17 09:58
**Tipo:** Documentación
**Requisitos:** Ninguno (orden del tablero de trabajo)

## Qué se hizo

A pedido de Alan («sí, júntalas»), en el FigJam `xdXZPedLkF2EelrSyUwPVK` se llevaron los **bloques de cada zona** hacia la esquina superior izquierda de su contenedor. Un bloque es una sección con su tarjeta de lectura y las notas, formas e imágenes sueltas que van con ella (a menos de 250 px entre sí o a menos de 1,000 px de la sección más cercana), más los conectores unidos a ellas. Quedaron **1,000 px entre bloques** y 1,500 px de margen a la izquierda y arriba, y cada contenedor se achicó a su contenido con 1,500 px de margen abajo y a la derecha. Los dos textos de título de cada zona no se movieron: solo se les ajustó el ancho.

| Zona | Tamaño antes (px) | Tamaño después (px) | Bloques movidos |
|---|---|---|---:|
| 90 · En pausa | 116,356 × 33,944 | 111,759 × 29,739 | 26 |
| DU · Duplicados | 46,647 × 25,864 | 40,674 × 25,796 | 7 |
| RF · Referencia | 25,284 × 15,015 | 23,044 × 11,096 | 6 |
| 80 · Histórico | 33,636 × 16,092 | 33,636 × 14,710 | 8 |
| 60 · Sellers | 52,744 × 48,320 | 50,040 × 46,684 | 5 |
| 40 · Checkout y pago | 33,288 × 26,858 | 32,696 × 24,923 | 5 |
| 30 · Acceso y cuenta | 30,955 × 30,128 | 25,214 × 23,846 | 14 |
| 10 · Catálogo y categorías | 12,332 × 12,444 | 12,332 × 10,974 | 2 |
| 01 · Planeación semanal | 8,696 × 8,752 | sin cambio | 0 |
| 70 · Experiencias y salud | 7,728 × 10,938 | sin cambio | 1 (167 px hacia arriba) |

**Las zonas 80 y 40 se hicieron dos veces.** La primera pasada movía cada bloque por separado aunque sus rectángulos se montaban, y la comprobación final encontró cruces nuevos: en la 80, una sección dentro de otra y una tarjeta sobre notas y formas; en la 40, cinco notas encima de una tarjeta y de una sección. Se devolvieron esas dos zonas a su sitio de antes y se volvieron a juntar con una regla más estricta (ningún elemento de un bloque puede pasar por encima de un elemento de otro, y las notas sueltas a menos de 1,000 px de un bloque se mueven con él). El resto de zonas no tuvo ningún cruce nuevo.

**Cómo se verificó.** Cada tanda se probó antes con un ensayo que se deshace solo. Al aplicar: todos los nodos se movieron exactamente lo mismo que su bloque, los títulos no se movieron, no apareció ningún cruce entre elementos de primer nivel que no existiera antes, y al achicar cada zona ningún hijo cambió de sitio. En todo el tablero: 67 secciones, 67 tarjetas, ninguna tarjeta toca otra cosa, ninguna sección se toca con otra y nada queda fuera de su zona. Capturas de las zonas 30, 40, 90, 80, 60, RF y 10 revisadas a ojo. Los cruces que siguen apareciendo entre elementos de la zona 40 son siete pares dentro de un mismo bloque (notas con sus formas) que ya estaban así.

**Qué no se hizo y por qué:**
- La zona 00 (índice por preguntas) y los 10 avisos «ZONA · cuándo entrar» no se tocaron.
- Las notas y flechas sueltas que estaban a más de 1,000 px de toda sección se movieron por su cuenta como bloques de una pieza. Por eso ya no quedan en el mismo sitio respecto a las secciones junto a las que estaban en el lienzo original; su orden interno no cambió.
- El tablero tiene ahora **23** nodos de primer nivel y no 22: apareció un rectángulo de imagen «image 537» (`1058:16183`, x 28,016, y 29,648) que no es de este trabajo. No se tocó.

## Qué se modificó

- Tablero FigJam: los 10 contenedores de zona con secciones (tamaño), unos 400 elementos que se movieron con su bloque (en la cuenta entran los conectores, que no se mueven por su cuenta: siguen a lo que unen) y el ancho de los 20 textos de título de zona.
- `docs/figjam-scratchpad-zonas-juntadas-respaldo.json` (nuevo): tamaño antes y después de cada zona, cuánto se movió cada bloque (con los IDs de sus nodos), el ancho anterior de los títulos y cómo deshacerlo.
- `docs/figjam-scratchpad-mapa.md`: sección nueva «Zonas juntadas hacia su esquina superior izquierda», aclaración en la de marcos y un paso nuevo en «Cómo se deshace».
- `docs/README.md`: fila del respaldo nuevo.

## Por qué

Al ajustar los marcos de las secciones a su contenido, los huecos **entre** secciones dentro de cada zona quedaron mucho mayores que antes. Juntar los bloques hacia la esquina superior izquierda deja cada zona más compacta y más fácil de recorrer al alejar la vista.

## Qué queda pendiente

- Avisar a Jess de que se movieron bloques que ella también edita («60 · project sellers», «60 · sesión dev»).
- Guardar una versión con nombre desde FigJam («Zonas juntadas · 17 dic»): no se puede por API.
- Las 4 secciones que aún tienen algo fuera de su marco: «90 · Flujo ajustado · Explorador», «40 · prueba de compra TPGO … nuevo cliente», «40 · prueba de compra TPGO … cliente Telco» (una flecha) y «10 · page designer/sesion Nalle».
- Decidir qué es «image 537» (`1058:16183`) y dónde va.
- Nada de esto está en un commit.
