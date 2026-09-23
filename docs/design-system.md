# Design System

<!-- Fuente de verdad visual del proyecto.
     Consultar antes de crear cualquier componente nuevo.
     Actualizar cuando se añadan nuevos patrones, componentes o se modifique la identidad visual. -->

---

## Fuente de verdad

El sistema de diseño **no se crea desde cero para este proyecto**: la restricción explícita del
negocio es reutilizar el sistema de diseño de la nueva app de Totalplay (definido y gobernado en
Figma) como base, adaptando componentes, patrones y tokens a una experiencia web responsiva y
manteniendo alineación visual y funcional entre web y app.

Los diseños viven en Figma; este documento se completa a medida que los tokens y componentes se
traducen a código para la web (paleta, tipografía, espaciado, etc. — **por definir**, pendientes
de extraer del archivo de Figma real).

**Link al archivo de Figma:** por añadir.

---

## Paleta de colores

<!-- Extraer del Figma del design system de la app una vez se tenga acceso al archivo. -->

| Rol | Nombre | Hex |
|-----|--------|-----|
| Primary | <!-- --> | <!-- --> |
| Secondary | <!-- --> | <!-- --> |
| Background | <!-- --> | <!-- --> |
| Text primary | <!-- --> | <!-- --> |
| Error | <!-- --> | <!-- --> |

---

## Tipografía

<!-- Extraer del Figma del design system de la app. -->

---

## Espaciado y grid

Cobertura mínima requerida: móvil, tablet y escritorio. Breakpoints exactos — por definir.

---

## Estilo de componentes

<!-- Extraer del Figma del design system de la app. -->

---

## Tono visual

El rediseño de la app (contexto compartido de marca, ver [business.md](./business.md)) busca
resolver la "falta de narrativa de marca unificada" detectada en la experiencia actual: hoy la
app se percibe como herramienta utilitaria y no como extensión de la marca Totalplay. El objetivo
declarado es que la experiencia refuerce los valores de innovación, cercanía y entretenimiento de
la marca, con un hilo conductor coherente entre módulos en lugar de sentirse fragmentada.

Para la web, esto se traduce en mantener la misma narrativa y no tratar Totalplay Shop como un
storefront genérico desconectado del resto del ecosistema.

---

## Componentes definidos

<!-- A medida que se traducen componentes del Figma de la app a código web, documentarlos aquí:
     nombre, propósito, props principales, cuándo usarlo y cuándo no. -->

---

## Estados requeridos en todos los flujos

Requisito explícito del negocio (no específico de un componente): todo flujo de la web debe
contemplar, como mínimo:

- Estado vacío
- Estado de carga
- Estado de error
- Estado de éxito
- Accesibilidad básica (objetivo sugerido: WCAG 2.1 AA, por validar — ver
  [prd.md](./prd.md#requisitos-no-funcionales))

---

## Referencias visuales

- Diseños existentes de la app de Totalplay en Figma (fase de refinamiento actual, base de la
  visión "Super App" — ver [business.md](./business.md)).
- Referencia de mercado citada por negocio: Baz (Grupo Salinas), como ejemplo de super app que
  integra banca, retail y contenido en una sola experiencia coherente.
