# Nivel 1 de Experiencias en la línea navideña del Shop

**Fecha:** 2026-12-11 08:04
**Tipo:** Diseño (prototipo en Figma)
**Requisitos:** ninguno

## Qué se hizo

Alan pidió pasar el CLP de nivel 1 de Experiencias del morado a la línea navideña roja y dorada
del banner «¡La magia de Shop!». El nivel 1 está en Navegabilidad `MWkhxOKC4UyTPqy5XH61sA`, nivel
1 `1190:13688`. También pidió construir las tarjetas como las de la versión nueva de Tecnología
(`1243:34224`). No se desligó ni se rehízo ningún componente de la librería: solo cambian
rellenos, textos, propiedades, tamaños y visibilidad.

Antes de construir se acordó con Alan:
- **Resaltado y aro del banner:** pasan a dorado.
- **Productos destacados:** 20 experiencias reales distintas del Shop, con imagen navideña nueva.
- **Otras fotos:** de las fotos reales del Shop, solo cambia la primera de «Lo más vendido», la de
  las palomitas. Imperdibles, los productos de «Lo más vendido» y las tiendas oficiales conservan
  sus fotos del Shop.

1. **Banner** (`1190:14060`):
   - **Foto:** un bodegón navideño rojo y dorado, generado con IA. Tiene palomitas, maleta, kart
     y micrófono a la derecha, y deja libre el lado del texto.
   - **Degradado:** pasa a rojo profundo.
   - **Resaltado de «Experiencias»:** dorado, con el texto en rojo oscuro.
   - **Aro de campaña:** dorado.
2. **Tarjetas grandes** (`1190:14081`): se construyeron como las de Tecnología.
   - **Imagen:** foto a sangre sin texto.
   - **Textos:** viven en el componente, como texto de Figma. Arriba va la promo y abajo la
     categoría, porque se encendió «Subtítulo de apoyo».
   - **El degradado** es el de la tarjeta de referencia.
   - **Cada tarjeta lleva su propia foto**, para que ninguna se repita:

     | Tarjeta | Promo | Foto |
     |---|---|---|
     | Entretenimiento | Hasta 25% OFF | carrusel y algodón de azúcar |
     | Conciertos | 2x1 | guitarra y micrófono |
     | Salud | Hasta 41% OFF | botiquín y estetoscopio |
     | Deportes | Desde $250 | goggles, gorro, cronómetro y máscara de gotcha |
     | Experiencias y Aventuras | Desde $1,999 | kart |
     | Turismo | Desde $930 | maleta, pasaporte y avión |

3. **Mini cards** (`1190:14096`): Autos, Belleza, Educativos y Veterinaria.
   - **Tamaño:** pasan de 104 a 131 px, con la foto a 131 × 131 como las de Tecnología.
   - **Nombre:** se ocultó, no se borró.
   - **Fotos nuevas:** son coherentes con cada subcategoría y no repiten las tarjetas grandes:

     | Mini card | Foto |
     |---|---|
     | Autos | auto a escala con moño |
     | Belleza | perfume, polvera y brocha |
     | Educativos | libros y birrete |
     | Veterinaria | cachorro con cascabel |

4. **«Top de ventas» en «Lo más vendido»** (`1190:14194`):
   - **Imagen:** un bodegón navideño de palomitas, sin texto dentro.
   - **Texto:** se encendió el texto propio de la tarjeta, «Más planes, más risas, más tú», con su
     flecha. Sigue el patrón «Más pantalla, más batería, más tú» de Tecnología.
   - **Altura:** las 5 tarjetas de producto de la fila se estiran a 397 px, como en la referencia.
     Así miden lo mismo que la media card.
5. **Promo exclusiva** (`1190:14442`): la imagen es ahora minimalista y sin texto. Muestra una
   columna vertebral sobre el piso rojo, que representa la Consulta De Valoración de quiropráctica.
6. **Productos destacados** (`1190:14422`): ya no se repiten los conciertos de Myst.
   - **Las 19 tarjetas de producto** llevan experiencias reales distintas de todas las
     subcategorías, sin repetir las de «Lo más vendido», con nombre y precio del Shop. Cada una
     tiene su imagen navideña:
     - Kidzania Labz;
     - Cambio de Aceite Sintético;
     - Presoterapia;
     - Totalplay Priority;
     - app de mascota;
     - Perfil Prenatal;
     - Myst «Sábado 12 De Diciembre 2026 - Booths»;
     - Gotcha Party Ajusco;
     - Pasaporte Bioparque;
     - Sunrise Expedition Pico del Águila;
     - Check Up Mujer;
     - Ruta World Lineage Safari;
     - Papalote;
     - Inglés VIP;
     - Corte de Cabello;
     - Freedom of the Seas;
     - Pico de Orizaba;
     - Hasbro City;
     - Curso de Fotografía de Vida Silvestre.
   - **Precio anterior:** solo se muestra donde el Shop lo da: Myst a $2,000.00 y Bioparque a
     $520.00.
7. **Nota del nivel 1:** se reescribieron las viñetas que habían quedado viejas. Son las de
   Imágenes, Banner, Subcategorías, Lo más vendido, Productos destacados y Ocultos.

**Datos tomados del Shop el 11 dic:** se leyeron 9 subcategorías de Servicios: Entretenimiento,
Conciertos, Salud, Deportes, Experiencias y Aventuras, Turismo, Belleza, Autos y Educativos. Las
promos de las tarjetas grandes se mantienen del 10 dic.

## Archivos modificados

- Figma Navegabilidad, nivel 1 `1190:13688` (nodos citados arriba).
- `img_tpshop/experiencias/navidad/` (nuevo). Tiene 32 imágenes generadas con IA:
  - el banner;
  - 6 tarjetas;
  - 4 minis;
  - «Top de ventas»;
  - la promo;
  - 19 productos.

  Las imágenes moradas anteriores siguen en `img_tpshop/experiencias/`.
- `docs/roadmap.md` y `CLAUDE.md`: estado del prototipo.

## Notas

- **Créditos de IA de Figma:** se generaron 33 imágenes en total. Una de ellas, unas palomitas
  para la tarjeta de Entretenimiento, se descartó para no repetir las de «Top de ventas» y el
  banner. Los marcos temporales de la página «00-cover» se borraron después de copiar sus
  imágenes.
- **Promo de tres tarjetas:** Deportes, Experiencias y Aventuras y Turismo no tienen descuento en
  el Shop. Llevan «Desde $» en lugar de un porcentaje.
- **Cuota «9 meses de $X»:** se recalculó como precio ÷ 9, sin intereses, en Productos destacados
  y en «Lo más vendido». Antes traía valores del board de Tecnología que no cuadraban. En
  Productos destacados esa línea sigue oculta [M-06]. No hay dato del Shop sobre intereses.
- **Secciones de referencia:** en la columna del nivel 1 quedaron dos secciones copiadas de
  Tecnología, debajo de las nuestras: `1243:36648` (mini cards de foto) y `1243:36726` («Lo más
  visto»). No se tocaron.
- **Revisión visual:** se hizo con una captura de la columna completa después de los cambios. No
  se revisó en modo prototipo.

## Por qué

La campaña vigente del Shop es navideña, en rojo y dorado. Alan pidió que el nivel 1 se viera
dentro de esa misma línea de arte. También pidió que las tarjetas siguieran la construcción de
Tecnología, con el texto vivo en Figma y no dentro de la imagen, para que TI y UX puedan editarlo.
La cuadrícula repetía conciertos de Myst y no contaba lo que ofrece Experiencias.
