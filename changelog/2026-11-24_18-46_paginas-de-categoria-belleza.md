# Páginas de categoría de Belleza, niveles 1 a 3 (escritorio)

**Fecha:** 2026-11-24 18:46
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

**Páginas de categoría (CLP) de Belleza en escritorio**, para la revisión del 25 nov a las 10 am.
- **Dónde:** archivo de Figma «Navegabilidad» (`MWkhxOKC4UyTPqy5XH61sA`), página «05-Belleza e higiene»,
  sección «Caso de uso DESK» (`86:2`).
- **Cómo:** se duplicaron los tres frames de la referencia de Moda de Jessica (sección `7:2`), igual que
  hizo Beto en Hogar, y se cambió todo el contenido. Se quitó de las copias la captura oculta del sitio
  publicado que traía la referencia.
- **Ruta elegida por Alan:** Belleza → Maquillaje → Rostro. Es paralela a Moda → Mujer → Zapatos.
- **Reglas aplicadas** (sesión del 24 nov, `transcripciones web/Páginas de categoría y automatización c_ Transcript.txt`):
  - la promo exclusiva va en el primer lugar de la cuadrícula y el patrocinado en el tercero (en la
    referencia de Moda estaba en el cuarto);
  - el nivel 1 no lleva filtros laterales; el nivel 2 lleva filtros generales (precio y marca); el
    nivel 3 suma uno específico.

**Frames:**

| Frame | Nodo | Contenido |
|---|---|---|
| `CLP [Belleza-Nivel_1] DESK` | `86:3` | Pestañas con 5 subcategorías; banner «El Buen Mes · Grandes ofertas en Belleza» con texto editable; 5 tarjetas de promoción (Maquillaje, Cuidado facial, Perfumes, Cuidado del cabello, Cuidado corporal); 4 accesos con % OFF; Imperdibles; Lo más visto; Tiendas oficiales; Marcas destacadas; 20 productos destacados; Completa tu rutina; Volver a comprar |
| `CLP [Belleza-Nivel_2-Maquillaje] DESK` | `86:1485` | Botones de nivel 3 (Ojos, Labios, Rostro, Corporal); Imperdibles; filtros de precio y marca; Últimas piezas a súper precio; Tiendas oficiales; Marcas destacadas; 20 productos de maquillaje |
| `CLP [Belleza-Nivel_3-Maquillaje/Rostro] DESK` | `86:2683` | «Resultados para “Maquillaje para rostro”»; árbol lateral con las 9 subcategorías de Rostro del Excel; filtros de precio, marca con conteo y **Acabado** (mate, satinado, luminoso, natural, aterciopelado); Lo más visto; 16 productos; Completa tu look; También te puede interesar |

**Imágenes:**
- **Nivel 1:** 34 imágenes generadas con la IA de Figma (`gpt-image-2.5-flare`), que gastaron créditos
  de IA del plan del archivo: el banner, las 5 tarjetas de promoción, las 5 tiendas, 3 tarjetas grandes
  de carrusel y 20 fotos de producto. Las fotos de producto se reutilizan en Imperdibles, los accesos
  con % OFF y los carruseles.
- **Niveles 2 y 3:** grises, como Hogar.
- La herramienta dejó cada imagen como un frame suelto en la portada («00-cover»). Se pasaron a su
  destino y se borraron de la portada.

**Contenido:**
- Productos, precios y conteos de marca son ficticios.
- Las marcas son reales y van escritas como texto, sin logos (L'Oréal Paris, Maybelline, Nivea,
  Garnier, Revlon, Neutrogena, Pantene, NYX, Max Factor, Rimmel, Covergirl, e.l.f.).

**Orden del repositorio:**
- El Excel del árbol de categorías pasó a `portal-web/paginas-de-categoria/`.
- La transcripción de la sesión del 24 nov pasó a `transcripciones web/`.

## Qué se modificó

- Figma `MWkhxOKC4UyTPqy5XH61sA`: página «05-Belleza e higiene» (sección nueva `86:2` con tres frames).
  La portada «00-cover» quedó como estaba, sin los frames temporales de las imágenes.
- `portal-web/paginas-de-categoria/Categorías Shop - Nalle.xlsx` (movido desde la raíz).
- `transcripciones web/Páginas de categoría y automatización c_ Transcript.txt` (movido desde la raíz).
- `CLAUDE.md`: la carpeta `paginas-de-categoria/` en la estructura.
- `docs/roadmap.md`: las reglas por nivel de las páginas de categoría, el reparto y la fecha de
  presentación (prioridad 2, «Navegación del marketplace y checkout»).

## Por qué

En la sesión del 24 nov Jessica, Beto y Alan se repartieron las categorías para presentar las páginas
de categoría el 25 nov. A Alan le tocó Belleza. Lo pendiente:
- **Por validar:**
  - las marcas reales frente a las inventadas de Hogar;
  - las imágenes en gris de los niveles 2 y 3.
- **Por hacer:** la versión móvil y tablet.
