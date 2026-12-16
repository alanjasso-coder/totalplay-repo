# Revisión de preprod: categorías contra lo solicitado

**Fecha:** 2026-11-27 · **Pedido por:** Alex, vía Jorge Castillo (entrega antes de las 17:30)
**Sitio revisado:** `preprod.dmhbuqgejs35v.amplifyapp.com` (solo lectura)
**Detalle completo:** [`2026-11-27_revision-preprod-categorias.csv`](2026-11-27_revision-preprod-categorias.csv), una fila por cada categoría del Excel.

## Qué se pidió revisar

1. ¿Las categorías implementadas en preprod concuerdan con lo que se solicitó?
2. ¿La liberación afecta otras secciones?

## Con qué se comparó (importante)

No se tuvo a la vista la solicitud original que recibió TI. Jorge dice que no tiene trazabilidad y no se encontró
ninguna ficha en Notion de la barra secundaria de las páginas de categoría. Se usó como referencia lo que sí existe:

- **El Excel del árbol** (`categorias-shop-nalle.xlsx`, 3,459 categorías).
- **El diseño de Jess** (tableros de Moda, niveles 1 a 4, escritorio).
- **Lo acordado en la sesión del 27 nov** (transcripción y notas de Read AI).
- **Producción** (`totalplayshop.mx`), como línea base de lo que ya existía. Se leyeron unas 95 páginas públicas.
  No se rastreó producción completa.

## Respuesta corta

- **Sobre otras secciones:** no se ve afectación. Home, ficha de producto, tienda, colección, búsqueda y una
  muestra de 89 categorías (de los 4 niveles) son iguales en preprod y en producción, salvo lo siguiente:
  - La **barra secundaria** es nueva: en preprod aparece en las 56 categorías con productos de la muestra y en
    ninguna en producción. Es la única diferencia visible.
  - Una categoría de nivel 4 (*Tecnología > Celulares y Telefonía > Fundas para celulares > iPhone*, 3,672 productos)
    existe en preprod y en producción no.
- **Sobre lo solicitado:** la barra **no sigue la regla del diseño** (detalle abajo). Y el Excel y la tienda
  **no coinciden en varias cosas**, la más importante la ropa de Moda.

## 1. Barra secundaria (hallazgo principal)

| | Diseño de Jess y sesión del 27 nov | Preprod |
|---|---|---|
| **Qué muestra** | La categoría de nivel 1 que se consulta, seguida de sus subcategorías de nivel 2 | La categoría actual y sus **hermanas** (las del mismo padre) |
| **En nivel 1** | *Moda · Accesorios · Bolsas y carteras · Fajas · Trajes de baño · Playa* | *Tecnología · Autos · Bebés · Belleza e Higiene …* (las otras 20 de nivel 1) |
| **En niveles 2 a 4** | Igual que en nivel 1: la barra no cambia | Cambia: muestra las hermanas de la página actual |
| **Quién la define** | Negocio: puede subir, bajar y quitar, y agregar una que no esté en el árbol (Hot Sale, Outlet, Playa) | Sale del árbol, sin configuración visible |

**Por qué importa.** En nivel 1 la barra repite lo que ya está en el menú «Todo» y en la fila de arriba. Repite la
duplicación que la ficha «Reducción de categorías de navegación en header» ya señaló para el header.

**Otros detalles de la barra:**
- La categoría actual se ve igual que las demás (es un texto, no un enlace, pero con el mismo estilo).
- 34 categorías con productos no la muestran.

**Cómo se mide (cualquier persona de TI puede repetirlo):** abrir cualquier categoría de preprod y mirar la
fila debajo del header. El área se llama «Categorías relacionadas».

## 2. Excel contra preprod

De las 3,459 categorías del Excel:

| Estado en preprod | Categorías |
|---|---:|
| Con productos | 1,808 |
| Existen, pero sin productos | 1,490 |
| No existen (404) | 161 |

| Nivel | Total | Con productos | Sin productos | No existen |
|---|---:|---:|---:|---:|
| 1 | 29 | 21 | 0 | 8 |
| 2 | 408 | 210 | 120 | 78 |
| 3 | 1,449 | 772 | 625 | 52 |
| 4 | 1,552 | 795 | 734 | 23 |
| 5 y 6 | 21 | 10 | 11 | 0 |

### Lo más importante

1. **La ropa de Moda no se puede alcanzar por el árbol.** En *Moda > Hombre / Mujer / Niño / Niña*, la categoría
   «Ropa» (nivel 3) no tiene productos, así que no aparece en el árbol. Sus 64 subcategorías de nivel 4 sí tienen
   productos (por ejemplo, Playeras de hombre 1,912; Jeans 749; Camisas 664) y quedan sin enlace desde su padre.
   Además, las páginas de nivel 3 «Moda > Mujer > Ropa» que diseñó Jess no existen todavía en la tienda.
2. **8 categorías de nivel 1 del Excel no existen en la tienda:** Accesorios y herramientas, Florerías, Hot Sale,
   Instrumentos musicales, Licorería, Marcas destacadas, Navidad y Productos internacionales. Con sus 78 de nivel 2
   no existen 86 categorías. Si son «por crear», conviene decirlo.
3. **1,490 categorías existen sin productos.** Al abrirlas, la pantalla se queda en «Cargando contenido de la
   tienda» (verificado en *Autos > Audio*). En producción la respuesta es idéntica en las dos que se compararon, así que no parece de esta liberación. El árbol
   casi siempre las esconde: solo 11 se enlazan desde su padre (por ejemplo *Vinos y licores > Licores > Whisky* y
   *Hogar > Muebles de cocina > Alacenas*), y esas sí son un callejón sin salida.

### Diferencias entre el Excel y la tienda

- **Nombres distintos:** 129. De ellos, 46 se llaman «Inactiva» en la tienda (por ejemplo *Deportes > Colectivos >
  Fútbol*). Los demás (unos 80) son errores del Excel que la tienda ya corrigió: «eeportes de mesa», «Iámparas de
  cultivo», «videcámaras», «videjuegos». Lo contrario también ocurre: «Lantas Rin 18» tiene la errata en la tienda.
- **11 categorías de la tienda que el Excel no tiene:** 6 de Llantas (De carga, Off road, Pasajero, Run flat,
  Sport SUV, Ultra high performance), 2 de Ortopédicos en Zapatos de Moda, Ropa deportiva de Mujer (con doble
  guion), Dolorfin y Totalplay Travel.
- **Excel con problemas propios:** 4 ids con un espacio raro al final (Llantas off road, run flat, sport SUV y
  e.l.f.) y 31 grupos de categorías hermanas con el mismo nombre (por ejemplo, «Aceites, lubricantes y aditivos»
  escrito dos veces bajo Autos).

## 3. Lo que no es parte de esta liberación (a no confundir)

Las páginas de categoría de preprod usan hoy una plantilla básica: marcas destacadas, carruseles de recomendaciones
y cuadrícula de resultados con paginación. Faltan banner, tarjetas de promoción, bento, tiendas oficiales,
«productos destacados» en cuadrícula de 24 con «Ver más», copy por nivel y chips. Eso coincide con lo hablado el
27 nov: se documenta el lunes, y Anabel lo aprueba antes. No se cuenta como desviación.
Solo una cosa para que TI la tenga presente: en nivel 1 se muestra la cuadrícula completa con
paginación (Tecnología, 75,017 productos), cuando lo acordado es no mostrar todos los productos en niveles
intermedios.

## 4. Lo que no se pudo verificar

- **Qué categorías incluyó exactamente la liberación.** Para eso hace falta la lista de ids o el ticket. Con
  ella se cruza contra el Excel en minutos.
- **La regla exacta de la barra que se pidió a TI.** Se infiere del diseño y de la sesión.
- **Móvil y tablet:** solo se vio la barra en móvil de Tecnología (se desliza, con un fragmento asomado).
- **Producción completa:** solo una muestra, a propósito.

## 5. Propuesta para cerrar antes de las 17:30

1. **Jorge/Alex:** confirmar si la barra debe ser L1 + subcategorías configurables (diseño) o hermanas (lo que
   hay). Si es la del diseño, pedirle a TI el cambio.
2. **Jorge:** pasar la lista de ids o el ticket de lo liberado.
3. **TI/Catálogo:** revisar «Ropa» de Moda, las 8 de nivel 1 que no existen y la pantalla de carga eterna de las
   categorías vacías.
4. **Equipo (Alan):** una vez confirmado lo anterior, actualizar el Excel con los nombres corregidos y las 11
   categorías nuevas.

## Método (para repetirlo)

Para cada categoría del Excel se pidió su página de preprod (4 a la vez, solo lectura) y se leyó: título, número
de productos, árbol, barra, facets, secciones y enlaces. Los scripts quedaron fuera del repositorio. La
clasificación: «No existen» = título «Categoría no encontrada»; «Sin productos» = existe pero no muestra ninguno;
«Con productos» = muestra un total mayor que cero.
