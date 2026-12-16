# Incidencia 1 · La barra de navegación de la categoría no trae las subcategorías del Excel

| Campo | Detalle |
|---|---|
| Entorno | Preprod, escritorio |
| Dónde | Páginas de categoría con productos. Ejemplo: Tecnología |
| Liga | https://preprod.dmhbuqgejs35v.amplifyapp.com/categoria/SF_totalplaymall-tecnología |
| Referencia | Excel «Categorías Shop - Nalle», hoja 1 |
| Revisado | 27 de noviembre de 2026 |

## Qué pasa

En Tecnología, la barra que está debajo del header (la que se ve en azul en la captura 1) muestra Tecnología y
después Autos, Bebés, Belleza e Higiene, Bienestar Sexual, Deportes… hasta 20 categorías de nivel 1. Ninguna
pertenece a la rama de Tecnología en el Excel.

En los otros niveles, la barra muestra las categorías hermanas de la página:
- En Comida para bebé y lactancia (nivel 2) muestra las demás categorías de nivel 2 de Bebés (captura 2).
- En Biberones y tetinas (nivel 3) muestra las demás categorías de nivel 3 de Comida para bebé y lactancia
  (captura 3).

## Qué debe pasar

La barra se llena con las categorías de segundo nivel de la categoría que se visita, tomadas del Excel. En
Tecnología son 8:

Audio · Audio instrumentos musicales · Casa inteligente · Celulares y telefonía · Computadoras y tablets ·
Fotografía · TV y video · Videojuegos

## Por qué

- El Excel es la jerarquía de la tienda. Las 8 subcategorías de arriba son las filas de nivel 2 bajo Tecnología.
- Hoy la barra repite categorías de nivel 1, que ya están en el menú «Todo» y en la fila de arriba. Desde
  Tecnología no se puede pasar a Audio o a Celulares con la barra.
- Las 8 subcategorías ya existen en preprod y tienen productos, así que la barra puede llevar a páginas que
  funcionan.

## Evidencia

### 1. Excel (hoja 1, columnas «Id categoría», «Nivel 1» y «Nivel 2»)

Archivo: `categorias-shop-nalle.xlsx`. Filas de Tecnología en el nivel 1 y el nivel 2:

| Fila | Id categoría | Nivel 1 | Nivel 2 |
|---:|---|---|---|
| 3149 | totalplaymall-tecnología | tecnología | |
| 3150 | totalplaymall-tecnología-audio | tecnología | audio |
| 3151 | totalplaymall-tecnología-audio_instrumentos_musicales | tecnología | audio instrumentos musicales |
| 3225 | totalplaymall-tecnología-casa_inteligente | tecnología | casa inteligente |
| 3244 | totalplaymall-tecnología-celulares_y_telefonía | tecnología | celulares y telefonía |
| 3278 | totalplaymall-tecnología-computadoras_y_tablets | tecnología | computadoras y tablets |
| 3336 | totalplaymall-tecnología-fotografía | tecnología | fotografía |
| 3367 | totalplaymall-tecnología-tv_y_video | tecnología | tv y video |
| 3389 | totalplaymall-tecnología-videojuegos | tecnología | videojuegos |

### 2. Esas mismas categorías en preprod

La liga de cada una es `https://preprod.dmhbuqgejs35v.amplifyapp.com/categoria/SF_` más el id del Excel.

| Nivel 2 en el Excel | Nombre en preprod | Productos |
|---|---|---:|
| audio | Audio | 12,227 |
| audio instrumentos musicales | Instrumentos Musicales | 1,745 |
| casa inteligente | Casa Inteligente | 3,568 |
| celulares y telefonía | Celulares y Telefonía | 17,846 |
| computadoras y tablets | Computadoras y Tablets | 28,841 |
| fotografía | Fotografía | 5,559 |
| tv y video | TV y Video | 1,054 |
| videojuegos | Videojuegos | 4,222 |

### 3. Capturas de preprod

1. **Tecnología (nivel 1):** la barra trae las otras 20 categorías de nivel 1.
   Archivo `01-preprod-tecnologia-nivel1.jpg`.
2. **Comida para bebé y lactancia (nivel 2):** la barra trae las demás categorías de nivel 2 de Bebés.
   https://preprod.dmhbuqgejs35v.amplifyapp.com/categoria/SF_totalplaymall-bebés-comida_para_bebé_y_lactancia
   Archivo `02-preprod-comida-para-bebe-nivel2.jpg`.
3. **Biberones y tetinas (nivel 3):** la barra trae las demás categorías de nivel 3 de Comida para bebé y
   lactancia.
   https://preprod.dmhbuqgejs35v.amplifyapp.com/categoria/SF_totalplaymall-bebés-comida_para_bebé_y_lactancia-biberones_y_tetinas
   Archivo `03-preprod-biberones-nivel3.jpg`.

### 4. Revisión completa

Archivo `2026-11-27_revision-preprod-categorias.csv`: una fila por cada categoría del Excel (3,459), con su estado en
preprod, sus productos y la barra que muestra.

## Cómo comprobar que quedó bien

- En Tecnología, la barra muestra Tecnología y sus 8 subcategorías, y ninguna de las otras categorías de nivel 1.
- Cada opción abre una página con productos. Del Excel, 78 categorías de nivel 2 no existen en preprod y 120
  existen sin productos, así que la barra solo debe incluir las que tienen productos.
- Repetir en Moda y en Bebés y comparar la barra con sus filas del Excel.

## Por definir

El Excel solo trae la jerarquía. No define qué muestra la barra en los niveles 2 a 4, ni el orden de las
opciones, ni quién las configura. Hay que confirmarlo con negocio antes de pedir el cambio.
