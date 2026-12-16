# Métodos de pago va en «Servicio al cliente», no en «Ayuda»

**Fecha:** 2026-11-19 12:24
**Tipo:** Fix
**Requisitos:** Ninguno (proyecto Footer del portal web, fuera del PRD de Web Commerce)

## Qué se hizo

- **La corrección de Alan:** Métodos de pago no corresponde a «Ayuda». En el footer está en el bloque
  «Servicio al cliente» (ver `Footer/01-inventario.md`).
- **Lo que cambió en Figma** (marketplace-UX-UI-refinement, página 09):
  - las migas de pan pasaron de «Inicio › Ayuda › Métodos de pago» a «Inicio › Servicio al cliente ›
    Métodos de pago»;
  - la etiqueta del encabezado pasó de «CENTRO DE AYUDA» a «SERVICIO AL CLIENTE».
- **Dónde se aplicó:**
  - en la v1, la v2 (incluido el frame de 360) y el frame suelto «escritorio 1281», con 13 instancias
    cambiadas;
  - en los valores por defecto de `mp/breadcrumb`, `mp/breadcrumb-v2` y `mp/section-heading`;
  - en la descripción de `mp/breadcrumb-v2`;
  - en la nota «Accesibilidad · para TI» de la v2.

  La v4, la v5 y la alternativa sin BAZ no tenían «Ayuda». Una búsqueda final no encontró ningún
  «Ayuda» ni «Centro de ayuda» en la página.
- **Slides de estatus (Figma Slides `1ivXvj9TTNIR55ATcQAvWe`):**
  - **2/3:** la captura de la propuesta se volvió a exportar de la v2 ya corregida y se reemplazó.
  - **3/3:**
    - Alex: «Visto bueno a la sección Servicio al cliente».
    - TI: «Qué prepara en sus páginas vacías de ayuda y contacto», que son las rutas de TI.
    - TI bloquea: «Servicio al cliente y la ficha para TI».
- **Términos y condiciones:** quedó anotado dónde está. Es la página «03 - 👨‍⚖️ Legales»
  (`375:2341`) del archivo «Landing onboarding y correos».
- **Un cambio de otra persona:** en el slide 3/3 alguien quitó la tarjeta de Beto. Se ajustó el
  subtítulo a «9 temas abiertos en tres frentes» y se alinearon las tarjetas.

## Qué se modificó

- `Footer/README.md`: dónde está Términos y la corrección de la categoría.
- `Footer/06-propuesta-metodos-de-pago.md` y `Footer/07-metodos-de-pago-v2.md`: menciones a
  «Ayuda».

## Por qué

En el footer publicado, Métodos de pago está en «Servicio al cliente». Usar «Ayuda» o «Centro de
ayuda» contradecía el análisis del footer.
