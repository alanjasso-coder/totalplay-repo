# Páginas de categoría de Bebés (terminadas en un archivo nuevo de Figma)

> **Actualización del mismo día:** el equipo perdió el acceso a «Navegabilidad». Alan creó un archivo nuevo
> y pegó ahí la sección de Bebés. Ahí se terminó todo (ver «Cierre en el archivo nuevo», al final).

**Fecha:** 2026-11-25 17:57
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Alan se queda con Bebés. Se armaron sus páginas de categoría en escritorio en el Figma «Navegabilidad»
(página «06-Bebés», sección `187:6778`), siguiendo la línea de Jess.

**Ruta elegida por Alan:** Bebés → Comida para bebé y lactancia → Biberones y tetinas. Cinco de las nueve
marcas destacadas del Shop en Bebés son de alimentación.

**La referencia de Jess cambió desde el 24 nov, y se tomó su versión actual:**
- El nivel 1 lleva un menú lateral con las subcategorías y la columna de contenido mide 908 px.
- La cuadrícula es de 4 columnas por 5 filas.
- El nivel 2 tiene pestañas con la subcategoría y sus hijas.
- El nivel 3 muestra dos niveles padre en el árbol.

**Se mantuvieron las reglas:**
- promo exclusiva primero y patrocinado en tercer lugar (en la cuadrícula del nivel 1 se movió del
  cuarto al tercero);
- sin filtros en el nivel 1;
- filtros generales en el nivel 2 y uno específico en el nivel 3;
- la temática Buen Mes.

**Datos del Shop** (totalplayshop.mx, 25 nov, sin sesión iniciada):
- **De dónde salieron:** las páginas de Bebés, Comida para bebé y lactancia, Biberones y tetinas, y 12
  subcategorías más (pañales, toallitas, carriolas, autoasientos, cuarto, higiene, juguetes, mamá,
  lactancia, esterilizadores y vasos).
- **Productos:** 73 reales, con nombre, precio, precio de lista y foto. Se eligieron por nombre, porque el
  Shop cambia el orden en cada carga.
- **Ninguno está marcado «Internacional»** en el Shop, así que esa etiqueta se ocultó en los tres
  niveles; en el nivel 3, con la propiedad «Show Internacional» del componente.
- **Filtros del nivel 3:** Dr. Brown's 78, Evenflo 42, Avent 36, Pigeon 31 y Nuby 25, y el precio en los
  rangos del Shop.
- **Filtros del nivel 2:** Dr. Brown's, Nuby, Twistshake, Keababies, Ezpz, Momcozy, Evenflo y Avent.
- **Marcas destacadas:** las del Shop, con sus imágenes:
  - nivel 1: Avent, Baby Mink, Dr. Brown's, D'Bebé, Evenflo, Infanti y Nuby;
  - nivel 2: Dr. Brown's, Avent, Tommee Tippee, Pigeon, Nuby, Evenflo e Infanti.
- **Capacidad:** el filtro específico del nivel 3 (2, 5, 8, 9 y 11 oz) es una propuesta de diseño. En el
  Shop solo están Color y Talla.

**Lo que ya está en Figma:**
- todos los textos de los tres niveles;
- las 73 fotos de producto;
- las marcas;
- el banner con texto editable, ajustado al ancho de 908 px y con un subtítulo como el de Jess.

**Lo que falta (bloqueado):**
- **Las 18 imágenes generadas** con la IA de Figma, que gastaron créditos (20 llamadas: 2 fallaron y se
  repitieron), ya existen. Hay que moverlas a su lugar:
  - el banner;
  - las 5 tarjetas de promoción;
  - las 5 tiendas;
  - los 7 banners patrocinados.

  Mientras no se muevan, esos espacios siguen con las imágenes de Moda, y el banner con la de Belleza.
- **Las tiendas del nivel 2** reutilizan esas imágenes.
- **Un texto:** «Ver más materiales» del filtro Capacidad debe decir «Ver más capacidades».

**El bloqueo:**
- El 25 nov, a media tarea, el asiento de Alan en el equipo «TP Go» de Figma, dueño del archivo, pasó de
  Full a View, y el archivo quedó en solo lectura.
- Las 18 imágenes quedaron como frames sueltos en la portada «00-cover» (`194:2` a `194:19`). Hay que
  moverlas y borrarlas en cuanto vuelva el permiso de edición.

## Qué se modificó

- Figma `MWkhxOKC4UyTPqy5XH61sA`:
  - página «06-Bebés»: sección nueva `187:6778` con tres frames (`187:6779`, `187:8774` y `187:10244`);
  - página «00-cover»: 18 frames temporales de imágenes generadas.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

En el reparto, Bebés quedó sin dueño, y Alan lo tomó el 25 nov.

## Cierre en el archivo nuevo

**Dónde está ahora:** Figma `WyaiH0YVrlOXPQfnQgemSO` («Sin título», creado por Alan), página «Page 1»,
sección «Caso de uso DESK» (`1:3348`).
- **Frames:** `1:3349` (nivel 1), `1:4879` (nivel 2) y `1:5981` (nivel 3).
- **Cómo llegó:** Alan pegó la sección completa con los textos, las fotos y las marcas, y ninguna imagen
  se rompió en la copia.

**Las 18 imágenes generadas** se descargaron con sus enlaces de Figma, que valen 7 días, y se subieron
directamente a su lugar. No se gastaron créditos nuevos:
- el banner;
- las 5 tarjetas de promoción;
- las 5 tiendas del nivel 1, reutilizadas en el nivel 2 (Dr. Brown's, Avent, Tommee Tippee, Pigeon y
  Nuby);
- 3 banners patrocinados en el nivel 1, 1 en el nivel 2 y 3 en el nivel 3.

**Ajustes:**
- «Ver más materiales» pasó a «Ver más capacidades»;
- los puntos del carrusel del banner se movieron a la derecha para que no toquen el título;
- el acceso «Autoasientos» pasó a «Autoasiento», porque se partía en dos líneas.

**Lo que quedó en el archivo anterior:** los 18 frames «Generated Image» siguen en la portada «00-cover»
de «Navegabilidad» (`194:2` a `194:19`). Ya no hay acceso para borrarlos; si alguien recupera la edición,
conviene quitarlos.

**Pendiente:** la versión móvil. La de tablet se armó esa misma noche, ver
`2026-11-25_22-22_bebes-paginas-de-categoria-tablet.md`.
