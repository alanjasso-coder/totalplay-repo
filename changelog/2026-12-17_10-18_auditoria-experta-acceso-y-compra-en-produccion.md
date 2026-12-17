# Auditoría experta del acceso y la compra en producción

**Fecha:** 2026-12-17 10:18
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

- Se recorrió totalplayshop.mx en producción, en escritorio (1440 × 900) y celular (390 × 844):
  - login desde el header;
  - compra con login, de la ficha como invitado al checkout, sin pagar;
  - registro hasta el formulario;
  - Mi cuenta.
- Alan escribió su celular y los códigos. No se pagó ni se guardaron datos. Los carritos quedaron vacíos
  y la sesión cerrada.
- 42 capturas, con nombre, dirección, cuenta, teléfono y tarjetas difuminados. El difuminado se
  verificó con un segundo OCR sobre las imágenes finales: no quedó texto personal legible.
- 20 hallazgos con la skill `experto-marketplace`: 1 🔴, 16 🟡 y 3 🟢. Cada uno trae su
  fundamento, propuesta y criterio de aceptación.
- La auditoría trae también:
  - qué cambió desde noviembre;
  - 9 áreas de oportunidad para el rediseño;
  - lo que no es de diseño, para TI;
  - lo que falta validar.
- FigJam nuevo «Auditoría experta · acceso y compra en producción · 17 dic 2026»
  (`eH03dJnjau0Jwc2WFo0AfA`). Lo que contiene:
  - portada con método, leyenda y límites;
  - tabla de hallazgos;
  - cambios desde noviembre y oportunidades;
  - pendientes;
  - cuatro filas de flujo (F1 login escritorio, F2 compra escritorio, F3 registro, F4 celular), con
    cada pantalla en orden y sus notas encima.

Lo más relevante:
- El login **ya no pide contraseña**: entra solo con el código por WhatsApp. «Inicio de sesión y
  seguridad» no tiene nada que activar.
- Se sigue pidiendo elegir cuenta aun con una sola.
- El límite de 3 códigos al día se alcanzó con uso normal y deja sin salida.
- Los toques de invitado se suman al carrito: entró con 2 unidades en lugar de 1.
- El checkout ofrece «Préstamo Banco Azteca» a cualquiera y no muestra Préstamo Totalplay.

## Qué se modificó

- `portal-web/30-acceso-y-cuenta/auditoria-experta-acceso-y-compra.md` (nuevo)
- `portal-web/30-acceso-y-cuenta/capturas-auditoria-2026-12-17/` (nuevo, 42 PNG ya difuminados)
- `portal-web/30-acceso-y-cuenta/README.md` (fila de la auditoría)
- `docs/roadmap.md` (Login y registro: auditoría del 17 dic)

## Por qué

No llegó la telemetría que se le pidió a Jorge, así que había que volver a validar en producción el
login, el registro y la compra que depende de ellos. Esto sirve de punto de partida para que un
product designer rediseñe el flujo. El registro completo queda pendiente de un número de prueba
de TI.
