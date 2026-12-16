# Orden del interior de las carpetas: nombres, duplicados y numeración

**Fecha:** 2026-12-16 11:09
**Tipo:** Refactor
**Requisitos:** Ninguno (cambio interno de organización)

## Qué se hizo

Segunda pasada del reordenamiento del mismo día ([entrada de las 10:46](./2026-12-16_10-46_reordenamiento-del-repo-por-etapas.md)):
la primera acomodó las carpetas; esta acomoda lo que hay dentro.

- **Nombres normalizados** (minúsculas, guiones, sin espacios ni acentos): 89 archivos y las carpetas que los contenían, en
  `fuentes/documentacion-contextual/` (36), `portal-web/` y `archivo/`. Ejemplos: `Documentos Workshhops Negocio/` →
  `workshops-negocio/`; `doc sellers/` → `documentos-de-afiliacion/`; las capturas `Captura de pantalla 2026-12-10 a la(s) 1.44.54 pm.png`
  → `2026-12-10_13-44-54_captura.png`.
- **Índice de nombres originales** nuevo: `fuentes/documentacion-contextual/_indice.md` (36 filas), para reconocer un documento si
  alguien lo menciona con su nombre de origen.
- **Duplicados:** se separaron en `portal-web/10-catalogo-y-categorias/_duplicados/` (con README), sin borrarlos: la carpeta
  `Banner-generico-Tecnologia 2/`, dos `.zip` «2» y la copia idéntica de `Categorías Shop - Nalle.xlsx` que estaba en
  `70-experiencias-y-salud/`. El Excel quedó en un solo lugar y las referencias apuntan a él.
- **`50-footer-y-ayuda/` reordenada por tema:** métodos de pago juntos (06–11, la v6 pasó del 16 al 11), preguntas frecuentes
  (12–13) y facturación (14–16). Se actualizaron los títulos, los enlaces y la tabla de lectura del README, que además quedó en
  orden numérico.
- Se restauró `Tiendas-oficiales-385x209/LEEME.md`, que solo existía dentro del `.zip`.
- **Documentación:** `docs/estructura-del-repo.md` ahora tiene las reglas de nombres para todo el repo, las excepciones con su
  razón, la regla de `_duplicados/`, el mapa de renombres de esta pasada y los pendientes actualizados. Se ajustaron los README de
  `fuentes/`, `10-catalogo-y-categorias/`, `60-sellers/` y `70-experiencias-y-salud/`.

## Qué se modificó

- 100 archivos movidos o renombrados: 93 sin cambio de contenido y 7 con el texto corregido (los 6 del footer, por su título y sus
  enlaces, y la revisión de preprod de categorías, por el enlace a su `.csv`).
- 12 archivos de texto editados sin moverse, para actualizar enlaces y rutas: `docs/estructura-del-repo.md`,
  `docs/perfilamiento-progresivo.md`, `docs/roadmap.md`, `docs/sellers.md`, los README de `fuentes/`, `10-…`, `50-…`, `60-…` y `70-…`, la
  incidencia 01 y dos archivos de `archivo/rediseno-app/sesion-workshop/`.
- 3 archivos nuevos: `fuentes/documentacion-contextual/_indice.md`, `portal-web/10-catalogo-y-categorias/_duplicados/README.md` y
  `Tiendas-oficiales-385x209/LEEME.md`.
- Sin tocar: `Presentación líderes 2026/`, `changelog/` (conserva las rutas de su fecha), `fuentes/transcripciones/`, `docs/` salvo lo anterior.

## Por qué

Quien da seguimiento al trabajo abre las carpetas y busca por nombre: con espacios, acentos, un typo («Workshhops») y copias «2»
era difícil saber cuál era el archivo bueno y se perdía la lógica que se había dado a las carpetas.

## Qué no se normalizó, a propósito

- Los paquetes de imágenes entregados a TI (`Banner-generico-Tecnologia/`, `Imagenes-Page-Designer_Tecnologia/`,
  `Tiendas-oficiales-385x209/` y sus `.zip`): conservan el nombre con el que TI los conoce.
- Las 19 capturas de `60-sellers/capturas-correos/` con nombre UUID: se renombrarán al identificarlas una por una.
- `archivo/repositorio-maestro-borrador/` y `Presentación líderes 2026/`: por las razones de sus excepciones en
  `docs/estructura-del-repo.md`.

## Verificación

- Los 100 archivos movidos se compararon por sha256 antes y después: 100 idénticos. Contra el commit de las 10:46 (`bc1a2ed`; era `54f58dc` antes de reescribir el historial, ver la entrada de las 17:30): 100 renombres, 12 modificados,
  3 altas (las de arriba) y 0 bajas sin pareja.
- 376 enlaces relativos revisados en los `.md` (sin changelog ni la carpeta de video): 0 rotos.
- Esta pasada se commiteó el mismo día, junto con las entradas de las 16:45 y las 17:30.
