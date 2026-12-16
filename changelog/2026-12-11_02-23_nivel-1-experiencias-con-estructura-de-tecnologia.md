# Nivel 1 de Experiencias con la estructura de Tecnología

**Fecha:** 2026-12-11 02:23
**Tipo:** Diseño (prototipo en Figma)
**Requisitos:** ninguno

## Qué se hizo

Alan pidió dar «más estructura, más punch, efecto wow» al CLP de nivel 1 de Experiencias
(Navegabilidad `MWkhxOKC4UyTPqy5XH61sA`, frame «Sportium» `1179:32799`, nivel 1 `1190:13688`).
Tomó como referencia el board de Tecnología. No se desligó ni se rehízo ningún componente de la
librería: solo cambian rellenos, textos, propiedades y visibilidad.

1. **Banner principal** (`1190:14060`): sigue la lógica del banner de Tecnología.
   - **Foto:** un festival de noche con dos amigos saltando, generada con IA.
   - **Degradado:** el morado del board, sobre el lado del texto.
   - **Mensaje:** el del board, encendido, con el icono, el divisor y «Descubre» /
     «Experiencias» (resaltado lima) / «que debes vivir», que es el nombre del bloque de la home.
   - **Aro de campaña:** se encendió. El paginador sigue apagado porque es un solo banner, y la
     regla de la nota pide ir sin indicadores en ese caso.
   - **Nombre de la categoría:** la etiqueta se ocultó porque el mensaje ya dice «Experiencias».
2. **Tarjetas grandes de subcategoría** (`1190:14081`): el carrusel del board está encendido con 6
   tarjetas, como acordamos.
   - **Las seis:** Entretenimiento «Hasta 25% OFF», Conciertos «2x1», Salud «Hasta 41% OFF»,
     Deportes «Desde $250», Experiencias y Aventuras «Desde $1,999» y Turismo «Desde $930».
   - **Imagen:** los recortes de los mosaicos de la home sobre un fondo violeta con haces de luz,
     armados en local. El título va dentro de la imagen en Montserrat SemiBold, como en Tecnología.
   - **Promo:** va en el texto propio del componente.
   - **Sexta tarjeta:** la instancia que estaba oculta se encendió y se le fijó el ancho de sus
     hermanas.
3. **Tarjetas chicas** (`1190:14096`): son Autos, Belleza, Educativos y Veterinaria, con el mismo
   estilo de imagen. Van sin etiqueta de descuento porque esas subcategorías no tienen descuento en
   el Shop. Los 10 mosaicos grises anteriores quedaron ocultos, no borrados.
4. **Marcas destacadas** (`1190:14370`): la sección está encendida con 7 vendedores reales de
   Experiencias:
   - Myst;
   - Royal Vacations;
   - Totalplay Travel;
   - World Lineage;
   - SpeeDee;
   - Olala;
   - Wax Revolution.

   El logo es el de su tienda en el Shop. Sportium queda fuera porque solo se lee en su tienda.
5. **Promo exclusiva** (`1190:14433`): ahora es la primera tarjeta de Productos destacados.
   - **Producto:** Consulta De Valoración, a $500.00 (antes $849.00). Es el mayor descuento real
     de Experiencias.
   - **Perfil Prenatal:** pasó a su lugar.
   - **Franja:** la franja «Promo exclusiva» sale por arriba de la tarjeta, como en el board, y el
     cuerpo queda alineado con las demás.
6. **«Top de ventas»** en «Lo más vendido» (`1190:14194`): la tarjeta de imagen del board está
   encendida.
   - **Imagen:** un bodegón generado con IA con palomitas, boleto, goggles, kart, avión y pulsera.
   - **Altura:** la fila pasó a 397 px, como en el board.

**Datos tomados del Shop el 10 dic:**
- **Salud:** el mayor descuento es el 41 %, de Consulta De Valoración.
- **Entretenimiento:** 22 productos llevan la etiqueta «25% OFF».
- **Conciertos:** 5 productos llevan «2x1».
- **Deportes:** desde $250, con Gotcha 1 Ajusco.
- **Experiencias y Aventuras:** desde $1,999.
- **Turismo:** desde $930, con la membresía Totalplay Priority.
- **Veterinaria:** la página da «Algo salió mal» y no muestra productos.

## Archivos modificados

- Figma Navegabilidad, nivel 1 `1190:13688` (nodos citados arriba).
- `img_tpshop/experiencias/` (nuevo). Tiene 20 imágenes:
  - las 6 tarjetas grandes y las 4 chicas, sin título;
  - las 7 marcas;
  - las 2 imágenes de IA;
  - «Top de ventas» con su texto.
- `docs/roadmap.md` y `CLAUDE.md`: estado del prototipo.

## Notas

- **Texto de «Top de ventas»:** Figma no pudo exportar desde el plugin, así que el texto se puso
  en local, en Onest SemiBold y no en Montserrat, porque Montserrat no está instalada en esta Mac.
  El archivo es `img_tpshop/experiencias/top_de_ventas_con_texto.png`.
- **Nota del nivel 1:** se reescribieron las viñetas del banner (`1195:14262`) y de las imágenes
  (`1212:15176`).
- **Marco temporal:** el marco de subida (`1223:15178`) ya está borrado.
- **Créditos:** las dos imágenes generadas gastaron créditos de IA de Figma.
- **Sin revisar a fondo:** después de los últimos cambios no se volvió a capturar la pantalla
  completa, porque Figma tardaba más de 15 minutos por llamada. Faltan por verificar «Top de
  ventas» y la franja de la promo exclusiva.

## Por qué

La pantalla debía verse tan completa y llamativa como la de Tecnología. Además, cada promo y cada
marca tenía que ser verdadera en el Shop. Las dos fotos de IA son las únicas imágenes que no vienen
del Shop, y lo dicen la nota y este registro.
