# Versión A: el acceso ya no muestra las reglas de contraseña y el prototipo tiene microinteracciones

**Fecha:** 2026-11-25 10:08
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Hay dos ajustes en la versión A del acceso (Figma `C3CXTEKITTvZQWXsqnwSg9`, página «01-login-registration»).

**1. Reglas de contraseña solo donde se crea la contraseña**

Se ocultó la lista de reglas en las pantallas donde la persona escribe una contraseña que ya tiene («Accede a tu cuenta»). Son 5 pantallas:
- login 2, en escritorio (`408:145`) y en móvil (`286:25538`);
- login 2b, en escritorio (`470:11122`);
- restablecer 8, en escritorio (`425:935`) y en móvil (`372:12306`).

Las listas se ocultaron sin borrarse, así que se pueden volver a mostrar.

Las reglas se quedan donde la persona crea o cambia su contraseña: en el registro («Crea tu contraseña») y en la nueva contraseña de restablecer.

**2. Microinteracciones en el prototipo**

- **Transiciones:** 117 interacciones de la versión A pasaron de disolver o de cambio instantáneo a Smart Animate (0.3 s, ease out). Al cambiar de pantalla, los campos, los botones y los mensajes se animan en vez de aparecer de golpe.
- **Avances automáticos:** se agregaron 6, para que el prototipo muestre cómo responde el sistema mientras la persona llena sus datos:

| De | A | Espera |
|---|---|---|
| código a medio llenar | validando | 0.9 s |
| validando | login 1 | 1.6 s |
| login 2b, iniciando sesión | 3a, elegir cuenta | 1.6 s |
| registro 0d | registro 0e | 0.9 s |
| registro 0e | registro 1 | 1.6 s |
| registro 4b, creando cuenta | dirección 2a | 1.8 s |

- **Sin cambio:** las animaciones de carga, que ya usaban Smart Animate, y las flechas de regreso.

**Cómo se comprobó**
- **Script:** recorrió las secciones de la versión A y contó 117 transiciones con Smart Animate y 2 sin él.
- **Capturas:**
  - login 2 sin reglas;
  - registro 4 con las reglas.

**Pendientes**
- **Interacciones sin Smart Animate:** son 2, en el campo de correo de «registro · 2 datos completos». Apuntan a su propia pantalla, y Figma no acepta Smart Animate hacia la misma pantalla, así que se quedaron con disolver.
- **Prototipo móvil:** solo tiene conectados los breadcrumbs. No tiene el flujo hacia adelante, así que las microinteracciones se ven completas solo en escritorio.

## Qué se modificó

- Figma `C3CXTEKITTvZQWXsqnwSg9`, página «01-login-registration», secciones de la versión A en escritorio y móvil: visibilidad de 5 listas de reglas, transiciones de 111 nodos con interacciones y 6 avances automáticos nuevos.
- Ningún archivo del repositorio.

## Por qué

Alan pidió dos cosas:
- **Reglas:** quitarlas cuando la persona accede, porque solo sirven cuando configura su contraseña. Al entrar, la persona escribe una contraseña que ya existe.
- **Microinteracciones:** agregarlas en todo el flujo mientras la persona captura su información, para presentarle a Dirección un prototipo que se sienta real.
