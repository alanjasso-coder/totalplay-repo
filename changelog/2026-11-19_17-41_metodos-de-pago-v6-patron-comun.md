# Métodos de pago: propuesta v6 con el patrón común

**Fecha:** 2026-11-19 17:41
**Tipo:** Documentación
**Requisitos:** Ninguno (proyecto Footer del portal web, fuera del PRD de Web Commerce)

## Qué se hizo

- **La v6 de Métodos de pago** está en la página 09, sección `3843:1527`, frame `3843:1528`. Tiene el
  mismo patrón que Preguntas frecuentes y Facturación v2:
  - encabezado de Términos y migas de dos niveles;
  - navegación del documento y fila de lectura;
  - un título de sección por método («APARTADO N DE 3»), con el contenido directo en la página;
  - texto literal del PDF, el de la v4, con «Antes de finalizar tu compra».
- **Anotaciones:** las recomendaciones de la auditoría (MP-04, MP-07 y MP-08) y lo que está por
  confirmar van fuera de la página, en 9 anotaciones con su línea.
- **Lo que no se tocó:** la v4, la v5 y el frame «escritorio 1281».
- **Cómo se comprobó:**
  - con capturas;
  - con un script que no encontró hijos que se salen de su contenedor ni anotaciones encimadas.

## Qué se modificó

- `Footer/16-metodos-de-pago-v6.md` (nuevo).
- `Footer/README.md`: tabla de archivos y cobertura en Figma.

## Por qué

Alan la pidió para que se note la consistencia ahora que ya están las demás páginas del footer.
