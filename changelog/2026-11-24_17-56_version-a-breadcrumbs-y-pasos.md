# Versión A: breadcrumb de regreso e indicador de pasos

**Fecha:** 2026-11-24 17:56
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

En la versión A del acceso (Figma `C3CXTEKITTvZQWXsqnwSg9`, página «01-login-registration») se agregaron dos elementos para que la persona sepa dónde está y cómo volver. Ambos salen de tp-design-system, la librería que ya usa la A.

**1. Breadcrumb de regreso**
- **Componente:** `section header breadcrumb`, con el paso anterior y el actual.
- **Dónde:** login, restablecer y dirección del cliente. Escritorio y móvil, 36 pantallas.
- **Por qué sin contador:** en el login, «elegir cuenta» y «dirección» solo aparecen en algunos casos.
- **Cómo se ve:** va como barra debajo del encabezado. Lleva la flecha de regreso, que se quitó del encabezado. El logo y la X se quedan.
- **Prototipo:** tocar la barra regresa al paso anterior.
- **Pares:**
  - Celular / Código
  - Código / Contraseña
  - Contraseña / Elige tu cuenta
  - Contraseña / Nueva contraseña
  - Elige tu cuenta / Dirección
  - Dirección / Nueva dirección
- **Colores:** el componente trae colores fijos para fondo oscuro (flecha blanca, paso anterior en gris claro). En cada instancia se asignaron `text/primary` y `text/secondary`. El componente del sistema de diseño no se tocó.

**2. Indicador «Paso X de 5»**
- **Componente:** `stepper simple`, con 5 de sus 6 puntos visibles.
- **Dónde:** pantallas del registro y de dirección de cuenta nueva, en escritorio y móvil (22 pantallas):
  - «Paso 3 de 5 · Tus datos»
  - «Paso 4 de 5 · Contraseña»
  - «Paso 5 de 5 · Dirección»
- **Por qué empieza en el paso 3:** celular y código son las mismas pantallas para login y registro. El sistema sabe que es un registro hasta después del código, así que ahí no se muestra contador. En esas pantallas va el breadcrumb.

**Ajuste de espacios**
- **Escritorio:** el contenido no se movió, porque se recortó el margen superior del cuerpo.
- **Móvil:** el contenido bajó 32 px.

**Sin breadcrumb**
- El primer paso (celular), porque no hay paso anterior.
- Las pantallas posteriores a cambiar la contraseña (restablecer 7 y 8), porque ahí no tiene sentido regresar.

**Cómo se comprobó:** con capturas de login, registro, dirección y elegir cuenta, en escritorio y en móvil.

## Qué se modificó

- Figma `C3CXTEKITTvZQWXsqnwSg9`, página «01-login-registration», secciones de la versión A:
  - **escritorio:** entrada, login, registro, restablecer, dirección y las copias del inicio del registro;
  - **móvil:** entrada, login, registro, restablecer y dirección.
- Ningún archivo del repositorio.

## Por qué

Alan pidió agregar breadcrumbs a la versión A «de manera lógica». En un flujo de acceso no hay jerarquía de páginas, así que se aplicaron así:
- donde el número de pasos cambia, una ruta de regreso;
- donde el flujo es lineal (registro), un contador de pasos.

En el FigJam de producción, la nota de Alan sobre el registro ya pedía «breadcrumbs y/o steppers» para comunicar el estado del sistema.
