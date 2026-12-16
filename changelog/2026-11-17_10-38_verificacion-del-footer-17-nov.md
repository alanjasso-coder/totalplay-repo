# Verificación del footer (17 nov)

**Fecha:** 2026-11-17 10:38
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

Se volvió a revisar el sitio publicado (totalplayshop.mx) para comprobar si siguen los hallazgos del
11 nov:
- el footer y sus 23 enlaces;
- los seis PDF, con la huella de cada archivo y las frases citadas de los dos que tienen texto;
- las rutas de ayuda;
- las páginas legales.

**Resultado:** todo sigue igual, y hay tres hallazgos nuevos:
- **F-17:** `/ayuda`, `/contacto` y `/preguntas-frecuentes` existen, pero están vacías y nada
  las enlaza.
- **F-18:** Políticas de compra está vacía.
- **F-19:** el Aviso de privacidad es el del crédito de TP GO, de junio de 2022, y cita la ley de
  2010 y al INAI.

**Se ampliaron dos hallazgos:**
- **F-03:** los Términos son una cuarta versión de los métodos de pago (crédito TP GO, llamada de
  validación).
- **F-06:** el domicilio y el correo existen, pero solo dentro de los Términos.

**Se corrigió F-16:** los PDF no cambiaron. La fecha del 16 nov venía de una consulta en caché.

## Qué se modificó

- `Footer/03-hallazgos.md`: tabla de estado al 17 nov, F-03, F-06 y F-16 al día, y F-17, F-18 y F-19
  nuevos.
- `Footer/01-inventario.md`: huellas de los PDF, rutas que el footer no enlaza y sitemap.
- `Footer/02-contenido-pdf.md`: nota de verificación y la fila de los Términos en la tabla de
  contradicciones.
- `Footer/README.md`: estado, resumen y pendientes.

## Por qué

Alan va a compartir el análisis con el equipo en Notion y pidió confirmar antes, en el sitio y el
mismo día, que lo documentado sigue siendo cierto.

**Límites:**
- El navegador estaba oculto, así que no se volvió a medir el footer en móvil. Su código es idéntico.
- De los Términos solo se leyeron las partes de pago, contacto, domicilio y devoluciones.
