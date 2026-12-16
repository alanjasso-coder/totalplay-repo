# Paquete de imágenes para Page Designer (Tecnología, niveles 1 a 4)

**Fecha:** 2026-11-30 14:16
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Naye solo carga las imágenes en Page Designer y escribe allí los textos. Se armó un zip con las imágenes del tablero
de Figma («page designer», niveles 1 a 4 de Tecnología) a la medida exacta del «Manual PD CLP» y **sin texto encima**.

**Contenido: 42 imágenes** en cuatro carpetas por nivel, más `carga.csv` y `LEEME.md`.

| Carpeta | Imágenes |
|---|---:|
| `N1_Tecnologia` | 24: hero 2 versiones, tarjetas promocionales 5, subcategorías tipo card 3, banners de carruseles 3, tiendas oficiales 5, logos 6 |
| `N2_Computadoras-y-tablets` | 12: banner 1, tiendas oficiales 5, logos 6 |
| `N3_Accesorios` | 3 banners |
| `N4_Mouse-teclados-y-webcams` | 3 banners |

**Qué no entra:** fotos de producto (salen del catálogo), Imperdibles (el manual no lo cubre), chips de
subcategorías (solo texto) y versión para app (el manual no da medidas).

**Cómo se prepararon.** En Figma se hizo una copia temporal de cada espacio y se le ocultó el texto, las insignias,
la flecha, «Patrocinado», la zona segura, las esquinas redondeadas, las sombras y el degradado oscuro. Se exportó a
1:1 (medida exacta) en una hoja temporal, que ya se borró. Las fotos van en JPG (calidad 92) y los logos en PNG. Se
comprobó el tamaño de cada archivo.

**Nombres.** `<nivel>_<n.º del tablero>_<componente>_<orden>-<nombre>_<ancho>x<alto>`; por ejemplo
`N1_02_tarjetas-promocionales_1-celulares-y-telefonia_268x430.jpg`. El número es el de las notas del tablero
(01 hero, 02 tarjetas promocionales, 03 subcategorías, 05-06 carruseles con banner, 07 tiendas, 08 marcas).

**`carga.csv`** (42 filas): archivo, nivel, número del tablero, componente de Page Designer, carrusel, orden, medida,
texto que se escribe en Page Designer (título, insignia, nombre), URL (por definir) y enlace de Figma al espacio.

**Hero en dos versiones:** `solo-foto` (foto limpia) y `con-texto` (degradado, aro verde y texto dentro de la
imagen, como el ejemplo del manual, sin los puntos del carrusel). Se usa una u otra.

## Qué se modificó

- `portal-web/paginas-de-categoria/Imagenes-Page-Designer_Tecnologia.zip` (1.2 MB), archivo nuevo. No se
  comprometió.
- Figma `WyaiH0YVrlOXPQfnQgemSO`: sin cambios permanentes. La hoja temporal de exportación se creó y se borró.

## Por qué

Que Naye baje un solo archivo y cargue cada imagen en su campo, sin recortar ni quitar texto, y sepa qué texto
escribir con cada una.

**Pendiente:**
- **Hero:** elegir `solo-foto` o `con-texto`.
- **Degradado oscuro** de tarjetas, banners y tiendas: se quitó de las imágenes. Confirmar si Page Designer lo agrega.
- **Banner de 190 × 301 px:** el manual se contradice (ejemplos del tamaño de una tarjeta). Se puede recortar unos
  12 px por lado; lo importante va en 158 × 225 px.
- **Versión para app:** el manual pide una imagen para app y no da su medida.
- **Imágenes de relleno** (stock y generadas con IA): si llegan las finales, deben respetar estas medidas. El banner
  `lo-mas-visto` del nivel 4 trae una costura en la parte baja de la foto de relleno.
- Subir el zip a una carpeta compartida de Drive para Naye.
