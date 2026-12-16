# Banner genérico de Tecnología (con y sin texto)

**Fecha:** 2026-12-01 13:52
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

El banner principal de la CLP de Tecnología decía «El Buen Mes · Grandes ofertas en Tecnología», y la temporada de El
Buen Mes ya terminó. Alan pidió cambiarlo por uno genérico de ofertas, ligado a la lógica de la categoría, y que ese sea
el único banner que se comparte con Naye, en una versión con texto y otra sin texto.

- **Mensaje:** opción A, «Descubre · Ofertas en Tecnología · para tu día a día». Sin porcentajes ni MSI. Destino del
  banner: ofertas de Tecnología (nivel 1).
- **Foto:** nueva, generada con Figma AI (una imagen): celular, laptop, audífonos y tablet sobre una mesa de madera, sin
  temporada, sin logos y sin texto. Se reflejó en horizontal para que los productos queden a la derecha, como en los
  demás banners.
- **Medida:** 1088 × 458 px, la de Page Designer, que es la que Naye carga.
- **Con texto:** el banner como se ve en la CLP, con ícono y mensaje dentro de la imagen.
- **Sin texto:** la misma imagen sin ícono ni mensaje, para poner el texto desde Page Designer. Conserva el degradado
  morado y el aro verde, por indicación de Alan.
- Los dos archivos van sin los puntos del carrusel (los pone el componente) y sin esquinas redondeadas (PNG opaco).
- El hero de las pantallas A y B de «ejemplo banner» se reemplazó por este banner (en B, a 908 × 240 px) y las notas de
  lógica de navegación de las dos pantallas se actualizaron.

Archivos para compartir, en `portal-web/paginas-de-categoria/`:

| Archivo | Qué es |
|---|---|
| `Banner-generico-Tecnologia.zip` | las dos imágenes y un `LEEME.md` |
| `Banner-generico-Tecnologia/banner-hero-tecnologia_con-texto_1088x458.png` | con texto |
| `Banner-generico-Tecnologia/banner-hero-tecnologia_sin-texto_1088x458.png` | sin texto |

Figma `WyaiH0YVrlOXPQfnQgemSO`, página «ejemplo banner»: marcos `257:41123` (con texto) y `257:41144` (sin texto), debajo
de la pantalla A; hero de A `242:40026` y hero de B `239:55911`.

## Qué se modificó

- Figma: página «ejemplo banner» (dos marcos nuevos, hero de A y de B reemplazados, dos notas actualizadas).
- Repositorio: la carpeta y el zip de arriba, más esta entrada.

## Por qué

Que el banner principal no dependa de una temporada ya vencida y que Naye tenga la imagen lista en la medida de Page
Designer, con y sin texto.

**Pendiente:**
- Mandar el zip a Naye y pedirle confirmación de recibido.
- En la versión de B (908 × 240) el mensaje tapa un poco la laptop; si molesta, se baja el tamaño del texto o se
  recorre la foto.
- En el banner de 1088 × 458 el celular queda cortado por el borde derecho, por el aro verde.
