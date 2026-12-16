# Versión B de login, registro y restablecer (escritorio)

**Fecha:** 2026-11-24 17:12
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Se armó en Figma la **versión B** del acceso: el flujo que hoy está en producción en totalplayshop.mx, sin cambiar pasos ni lógica, vestido con «Shop — Components». Servirá para validarlo con negocio junto a la versión A (mejora de UX).

**Dónde está:** archivo `marketplace-UX-UI-refinement` (`C3CXTEKITTvZQWXsqnwSg9`), página «01-login-registration», sección «login/registro-dev» (`3989:5568`). Antes era un frame vacío y se convirtió en sección para que el prototipo funcione.

**Pantallas de escritorio (1024 px, 18 en total):**
- **Login (7):** celular → código (y código incorrecto) → elegir cuenta (sin selección / elegida) → contraseña (y contraseña incorrecta).
- **Registro (6):** celular → datos → código → dirección → crea tu contraseña → creando cuenta.
- **Restablecer (5), propuesta nueva:** código, solo si la verificación de la sesión ya venció → nueva contraseña (y no coinciden, y error del servicio) → actualizando.

**Componentes del kit usados:**
- `navbar-primary` en variante login, con la parte derecha transparente;
- `input-phone`, `input` con el ícono `icon/visibility`, `otp-code`, `option-card`, `branch-address`, `button` y `alert-notice`;
- el logo `imagotipo total play` de tp-vectors;
- colores, espaciados, radios y estilos de texto de Shop — Foundations.

**Datos:** todos ficticios (celular 55 1234 5678, Ana López Hernández).

**Prototipo:**
- 38 interacciones, más dos esperas automáticas después de los estados de carga.
- Tres puntos de inicio nuevos: «B · Login», «B · Registro» y «B · Restablecer sin sesión vigente».
- Los dos flujos de la versión A se conservaron.
- El destino final es el home de la versión A (`392:19390`).

**Nota de pendientes** en la sección (`4000:6965`):
- home de producción sin datos personales;
- campo «Ciudad», que no existe en el kit;
- reglas de contraseña;
- ventana de vigencia del código para restablecer;
- textos de error propuestos;
- barra superior.

**Cómo se comprobó:** con capturas de las pantallas clave. Se corrigieron tres cosas:
- el logo de la barra, que estaba centrado;
- el ícono del ojo, que aparecía como «+»;
- el ancho de las tarjetas, porque el campo de celular del kit mide 367 px.

**Ajuste pedido por Alan (mismo día):** se agregó el enlace «Modificar» junto a «Celular terminado en 5678» en 10 pantallas: contraseña (2), recupera (4) y código (4). Usa `button` terciario sm del kit.
- El enlace regresa a capturar el celular: en el registro vuelve a «datos»; en los demás casos, a «Inicia sesión».
- Sustituye al botón «Usar otro número».
- Primero se probó un lápiz (`icon/edit`) y luego el texto «Editar número»; Alan eligió «Modificar».
- En las pantallas de código, el texto del envío se separó del número y la columna izquierda pasó a 360 px para que el enlace quepa junto al número.

**Reglas de contraseña:** a pedido de Alan, se tomaron de la versión A y se agregaron como lista debajo de «Confirmar contraseña». Están en 6 pantallas: crea tu contraseña y creando cuenta (registro), y nueva contraseña, no coinciden, error del servicio y actualizando (restablecer).
- Las cuatro reglas: mínimo 8 caracteres, una mayúscula, un número y un carácter especial.
- Usan `icon/check` de Shop — Icons en green/700 y texto Caption/Regular.
- Todas aparecen cumplidas, porque son pantallas con la contraseña ya escrita.
- Se corrigió «caracter» de A por «carácter».

**Falta:** tablet y móvil.

## Qué se modificó

- Figma `C3CXTEKITTvZQWXsqnwSg9`, página «01-login-registration»: sección `3989:5568`, que sustituye al frame `3987:6152`, con 18 pantallas, etiquetas y la nota de pendientes; además, los puntos de inicio del prototipo.
- Ningún archivo del repositorio.

## Por qué

Alan necesita validar el login y el registro con negocio en dos versiones:
- **A:** la mejora de UX que ya estaba en la misma página.
- **B:** lo que está en producción, solo vestido con el kit de componentes.

La versión B se basa en las capturas de producción del FigJam «Scratchpad del sprint» (`228:9110`, `246:10244`, `232:10072`, `318:8795`, `418:12467`). Restablecer contraseña se propuso con los mismos mecanismos que login y registro: el código de 4 dígitos por WhatsApp, la tarjeta con logo y el par nueva/confirmar contraseña.
