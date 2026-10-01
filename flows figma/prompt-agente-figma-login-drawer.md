# Prompt para agente de Figma — Pantalla de identificación (Login/Registro Web Commerce)

<!-- Prompt listo para copiar/pegar a un agente con acceso a Figma (ej. con MCP funcional).
     Generado a partir de research de UX (Baymard, Smashing Magazine), tokens reales extraídos
     de tp-foundations vía API REST, y el inventario real de componentes de tp-design-system. -->

## Objetivo

Maquetar la pantalla **"Captura de celular / Identificación inteligente"** del flujo de
login-registro de **Totalplay Shop** (web commerce), en 4 breakpoints, usando componentes reales
de `tp-design-system` y tokens reales de `tp-foundations`. Usar auto-layout en todo.

## Contexto del flujo

Esta pantalla aparece **solo** cuando un visitante hace clic en "Proceder al pago" desde el
carrito — navegar y agregar al carrito **no** requiere identificación previa (el Explorador puede
hacerlo libremente, confirmado por la matriz de accesos de la app). Es el primer paso del flujo:
capturar el teléfono a 10 dígitos para que el sistema detecte si es cliente Totalplay o no, y
continuar el flujo según corresponda (esa ramificación posterior no es parte de este entregable).

## Contenido de la pantalla

- Encabezado breve (ej. "Identifícate para continuar" — el copy final debe seguir el tono de
  marca: tuteo, directo, sin tecnicismos, máx. 25 palabras, sin mayúsculas sostenidas).
- Campo de teléfono: selector de código de país (México +52 por defecto) + input numérico de
  10 dígitos.
- Botón primario "Continuar" (deshabilitado hasta que el número sea válido).
- Estado de error inline si el número no es válido (usar el estado `error` del componente
  `input`).

## Patrón de componente: Drawer / Bottom Sheet

**No existe un componente "drawer" en `tp-design-system`** (se verificó: `dialog` es un alert
simple, `pop up` es un menú desplegable, `smart access` son tarjetas de acceso rápido — ninguno
es un panel lateral). Se compone desde cero con `figma.createAutoLayout()`, usando estos átomos
ya existentes de la librería:

- `input` (componente `219:1496`) — estado `default` en reposo, `error` si aplica.
- `dropdown` variante "micro dropdown" — selector de código de país.
- `button` (componente set `9:9557`) — variante `primary`, estado `default`→`disabled` según
  validez, tamaño `md`.

## Especificaciones por breakpoint

| Breakpoint | Ancho | Posición | Comportamiento |
|---|---|---|---|
| Mobile | 100% del viewport | Bottom sheet — desliza desde abajo | CTA y campo dentro del 40% inferior de la pantalla ("thumb zone" — más fácil de alcanzar con el pulgar) |
| md (768px / 48rem) | ~420-480px fijo | Drawer lateral derecho | Overlay semitransparente sobre el contenido de fondo (carrito/producto siguen visibles, atenuados) |
| lg (1024px / 64rem) | Mismo ancho fijo que md | Drawer lateral derecho | Sin cambio respecto a md |
| 1280px máximo | Mismo ancho fijo | Drawer lateral derecho | Solo cambia el contenedor de fondo (se centra/limita a 1280px); el drawer no crece |

**Por qué bottom sheet en mobile y no modal/pantalla completa:** el research de UX 2026 confirma
que los bottom sheets son más fáciles de alcanzar con el pulgar que los modales centrados (75% de
las interacciones mobile dependen del pulgar). Mismo componente que el drawer de desktop/tablet,
solo con variante de posición — no son dos flujos distintos.

## Tokens exactos a usar (de `tp-foundations`, extraídos vía API, no aproximados)

- **Color de fondo del drawer:** `neutral-1000` `#141414`
- **Color de texto principal:** `white` `#fcfcfc`
- **Color primario (botón, foco de input):** `blue-500` `#14daff`
- **Color de error:** `danger-100` `#fb3748`
- **Border radius del drawer:** `borderRadius/xl` (12px) en las esquinas visibles
- **Sombra de elevación:** `shadow/lg` — `0px 20px 25px -5px #000000 10%` + `0px 8px 10px -6px #000000 10%`
- **Tipografía:** Manrope (única tipografía del producto — no Montserrat) — tamaño `md` (16px)
  para el label del input, `sm`/`xs` para hints
- **Espaciado interno:** usar escala `sizing` (`8`, `12`, `16`, `20`, `24`) para padding y gaps
  del auto-layout — no valores libres

## Requisitos técnicos

- Auto-layout en el contenedor del drawer y en cada fila de contenido (label + input, etc.).
- Nombrar las 4 variantes de forma consistente: `login-drawer/mobile`, `login-drawer/md`,
  `login-drawer/lg`, `login-drawer/1280` — para poder referenciarlas después.
- Guardar en el archivo **`Sin título`** (`A5b8m755x46FlWW2Qb5YXL`), página
  **"registro / inicio sesión"**.

## Fuera de alcance de este entregable

- La ramificación posterior (cliente Totalplay vs. no-cliente) — pantallas separadas, no parte
  de esta maqueta.
- El copy final exacto — placeholder aceptable, sujeto a validación con el equipo de contenido.
- Compra como invitado (guest checkout) — discusión de negocio pendiente, no bloquea esta pantalla.
