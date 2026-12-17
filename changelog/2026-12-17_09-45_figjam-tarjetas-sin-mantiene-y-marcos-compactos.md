# FigJam: tarjetas sin «Mantiene/Confianza/Por confirmar» y marcos ajustados a la esquina superior izquierda

**Fecha:** 2026-12-17 09:45
**Tipo:** Documentación
**Requisitos:** Ninguno (orden del tablero de trabajo)

## Qué se hizo

Tres cambios en el FigJam `xdXZPedLkF2EelrSyUwPVK`, a pedido de Alan:

1. **Sticky de «90 · NOTION backlog» devuelto a su sitio.** «Portabilidad solo para…» (`1:209`) volvió a su posición original (x 176, y 2961). Ya no se sale del borde izquierdo ni su flecha sobresale, pero **se cruza otra vez con dos notas** (`1:227` y `1:228`), como estaba antes de ordenar.
2. **Líneas quitadas de las 67 tarjetas de lectura.** Se borró «Mantiene: … · Confianza: …» (66 tarjetas la tenían) y «Por confirmar: …» (39 la tenían). Se recortó el espacio en blanco del final y se ajustó el alto de cada tarjeta; las que están encima de su sección conservan su borde inferior. No se tocó nada más del texto: los «(por confirmar)» que van dentro de «Estado y fecha» siguen ahí.
3. **Marcos ajustados al contenido.** En cada sección el contenido se llevó a la esquina superior izquierda (80 px de margen) y el marco se ajustó a él, sin mover la esquina del marco. Resultado de las 67: **43** movidas y ajustadas, **7** solo recortadas por la derecha y abajo, **12** ya estaban ajustadas, **3** sin tocar y **2** sin tocar por sus flechas. Tres tarjetas que están a la derecha o debajo de su sección se acercaron lo mismo que se encogió su marco.

**Cómo se verificó.** Cada sección se comprobó por separado: todos sus nodos se movieron igual, las flechas siguen unidas a los mismos extremos y su forma no cambia (más de 4 px de diferencia y se revertía sola), nada quedó fuera del marco que no estuviera ya fuera. En todo el tablero: 22 nodos de primer nivel, 67 secciones, 67 tarjetas, ninguna tarjeta toca otra cosa. Capturas de zona 10, «RF · MCP FIGMA/DS», «30 · hallazgos · selección» y «90 · NOTION backlog» revisadas a ojo.

**Qué no se hizo y por qué:**
- «90 · REPOSITORIO GITHUB», «90 · Flujo ajustado · Explorador» y «10 · page designer/sesion Nalle»: su contenido es más grande que el marco y agrandarlo chocaría con otro elemento de la zona.
- «90 · Diagrama web del equipo de producto» y «40 · prueba de compra TPGO … nuevo cliente»: al mover su contenido una flecha cambiaba de forma.
- Los 11 contenedores de zona no se tocaron: los huecos **entre** secciones, dentro de cada zona, ahora son mayores que antes.
- Las notas de Jess de «60 · project sellers» se movieron junto con toda la sección (mismo desplazamiento para todo, su orden relativo no cambió).

## Qué se modificó

- Tablero FigJam: 67 tarjetas (texto y alto), 50 secciones (marco y, en 43, su contenido), 3 tarjetas acercadas y el sticky `1:209`.
- `docs/figjam-scratchpad-marcos-ajustados-respaldo.json` (nuevo): tamaño antes y después de cada sección, cuánto se movió su contenido y las tarjetas, y cómo deshacerlo.
- `docs/figjam-scratchpad-orden-interno-respaldo.json`: nota de que `1:209` volvió a su sitio.
- `docs/figjam-scratchpad-fichas.md` y `docs/figjam-scratchpad-fichas-tarjetas.json`: aviso de que esas líneas ya no van en las tarjetas (siguen en el md como notas de trabajo).
- `docs/figjam-scratchpad-mapa.md` y `docs/README.md`: sección nueva y fila del respaldo.

## Por qué

Las tarjetas tenían datos de gestión interna («quién la mantiene», «qué tan seguro estoy») que no le sirven a quien solo quiere saber qué hay en una sección, y las secciones tenían tanto espacio vacío que costaba encontrar su contenido al alejar la vista.

## Qué queda pendiente

- Si Alan quiere, juntar las secciones de cada zona hacia la esquina superior izquierda de su contenedor y ajustar los contenedores: es otro reacomodo, más grande.
- Las 4 secciones que aún tienen algo fuera de su marco: «90 · Flujo ajustado · Explorador», «40 · prueba de compra TPGO … nuevo cliente», «40 · prueba de compra TPGO … cliente Telco» (una flecha) y «10 · page designer/sesion Nalle».
- Avisar a Jess de que se movieron notas en secciones que ella también edita.
- Nada de esto está en un commit.
