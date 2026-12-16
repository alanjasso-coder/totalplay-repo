# Móvil con 8 facets (Bebés y Belleza)

**Fecha:** 2026-11-27 11:11
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Continuación de `2026-11-27_11-00_tablet-con-8-facets-bebes-y-belleza.md`. Los boards de escritorio ya tenían
8 facets por página y la tablet nueva también. Ahora también el móvil.

**Cómo es el filtro en móvil.** Es una barra de píldoras (Precio, Marca, Envío y una más), que se desliza hacia
los lados, encima de la cuadrícula. Jess dejaba 4 píldoras; con 8 son más anchas que la pantalla.

**Qué se hizo:** dos secciones nuevas, debajo de las de tablet con 8 facets:
- «Caso de uso MOBILE 8 facets» (Bebés, `117:35605`): `117:35606`, `117:36972` y `117:38304`.
- «Caso de uso MOBILE 8 facets belleza» (`117:39428`): `117:39429`, `117:40795` y `117:42127`.

Son copias del móvil vigente, con 8 píldoras en el mismo orden y con los mismos nombres que los boards de
escritorio. La excepción es «Marcas», que en móvil queda «Marca», como en Jess. Los móviles de 4 píldoras no se
tocaron.

| Página | Píldoras (8) |
|---|---|
| Bebés · nivel 1 | Precio · Marca · Envío · Edad · Género · Colores · Material · Descuento |
| Bebés · nivel 2 | Precio · Marca · Envío · Etapa · Material · Libre de BPA · Apto para · Descuento |
| Bebés · nivel 3 | Precio · Marca · Envío · Capacidad · Material · Flujo de tetina · Edad · Descuento |
| Belleza · nivel 1 | Precio · Marca · Envío · Tipo de piel · Beneficio · Público · Características · Descuento |
| Belleza · nivel 2 | Precio · Marca · Envío · Tono de piel · Acabado · Tipo de piel · Libre de · Descuento |
| Belleza · nivel 3 | Precio · Marca · Envío · Tono de piel · Acabado · Cobertura · Tipo de piel · Descuento |

**Que se note que se desliza.** Con las medidas de Jess (32 px a la izquierda y 12 px entre píldoras), en
Bebés nivel 3 las 4 primeras llenaban justo el ancho y las demás quedaban fuera, sin ninguna pista. En
Belleza, la cuarta píldora quedaba apenas rozando el borde. Por eso, siguiendo la regla del 26 nov (dejar ver
un fragmento del siguiente componente), en las 6 páginas:
- la barra empieza a 16 px del borde, en lugar de 32;
- las píldoras van a 6 px una de otra, en lugar de 12.
Así se asoma una parte de la siguiente píldora: entre 22 y 76 px. En Bebés nivel 3 se ve «Mat…», y en
Belleza nivel 2, «Ac…».

## Qué se modificó

- Figma `WyaiH0YVrlOXPQfnQgemSO`: dos secciones nuevas con 6 frames móvil. Los móviles anteriores y los boards
  de escritorio y tablet no se tocaron.
- Ningún archivo del repositorio, salvo esta entrada.

## Por qué

Alan pidió llevar los 8 facets también a móvil.

**Pendiente:**
- **Espaciado de la barra:** la barra de píldoras con 16 px y 6 px se aparta de la de Jess. Conviene
  confirmarlo con ella.
- **Realidad del Shop:** de los 8 facets, solo Marca y Precio existen hoy en el Shop.
- **Boards de escritorio:** siguen pendientes los tres detalles de la entrada de tablet (chips de Moda en
  Bebés nivel 2, nombres largos del bento de Belleza, «Libre de BPA» repetido).
