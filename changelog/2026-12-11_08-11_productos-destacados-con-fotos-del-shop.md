# Productos destacados vuelven a las fotos del Shop

**Fecha:** 2026-12-11 08:11
**Tipo:** Diseño (prototipo en Figma)
**Requisitos:** ninguno

## Qué se hizo

Alan revisó la versión navideña del nivel 1 de Experiencias (Navegabilidad
`MWkhxOKC4UyTPqy5XH61sA`, nivel 1 `1190:13688`). Pidió que las tarjetas de Productos destacados
regresaran a fotos reales de productos de Totalplay Shop. También pidió guardar las imágenes
navideñas para usarlas en otros niveles.

Antes de empezar se le confirmó lo siguiente:
- **Productos:** se quedan las 19 experiencias distintas. Solo cambia la imagen.
- **Promo exclusiva:** conserva la imagen minimalista de la columna vertebral.
- **Imágenes navideñas:** se guardan también en Figma.

1. **Banco de imágenes** (`1251:2`): es el frame «Banco de imágenes · Navidad (IA)», en la página
   «🖍️ UI caos de uso», a la derecha del frame «Sportium».
   - Tiene las 19 imágenes navideñas de producto, cada una con su nombre.
   - Está fuera del flujo, para arrastrarlas a otros niveles.
   - Las copias locales siguen en `img_tpshop/experiencias/navidad/`.
2. **Productos destacados** (`1190:14422`): las 19 tarjetas de producto llevan otra vez la foto de
   catálogo de su producto en el Shop, tomada el 11 dic.
   - **Fotos nuevas:** 14 se descargaron del Shop.
   - **Fotos ya usadas el 10 dic:** las otras 5 se volvieron a descargar y coincidieron con las
     que ya estaban en el archivo. Son Piernas Cansadas, Totalplay Priority, la app de mascota,
     Perfil Prenatal y Myst.
3. **Check Up Mujer → Check Up Quiropráctico Familiar** ($2,499.00): el Shop usa la misma foto de
   laboratorio LABKOB en todos los estudios de ese vendedor, incluidos Perfil Prenatal y Check Up
   Mujer. Para que no se repitiera la foto, se cambió por un producto de Salud de otro vendedor.
4. **Nota del nivel 1:** se actualizaron las viñetas de Imágenes y de Productos destacados.

## Archivos modificados

- Figma Navegabilidad:
  - el nivel 1 `1190:13688`, en Productos destacados;
  - el frame nuevo `1251:2`.
- `docs/roadmap.md` y `CLAUDE.md`: estado del prototipo.

## Notas

- **Verificación:** se revisaron los hashes de imagen de las 20 tarjetas de Productos
  destacados, promo incluida, y los 20 son distintos. Se tomó una captura de la sección.
- **Créditos de IA:** este cambio no usó créditos de IA de Figma.

## Por qué

Productos destacados tiene que mostrar el producto tal como se vende en el Shop. Las imágenes
navideñas sirven para otras pantallas de la campaña y se conservan para reutilizarlas.
