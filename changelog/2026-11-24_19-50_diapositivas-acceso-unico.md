# Tres diapositivas de contexto: Acceso único Totalplay

**Fecha:** 2026-11-24 19:50
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

Se armaron tres diapositivas para abrir la sesión del 25 de noviembre con negocio antes de mostrar los prototipos de login y registro.
- **Dónde están:** en el deck que Alan va a presentar, «Una cuenta, tres puertas» (Figma Slides `hcpMuTIulBzY4ApTIUrUnu`). Ocupan una sección nueva al inicio, «Sesión 25 nov · Acceso único», con las diapositivas 1 a 3. Las 13 diapositivas anteriores quedaron intactas después.
- **Look & feel:** el del deck «Product Design Status» (`JjK4hsq5apNuzuKYSxxVev`): fondo #141414, logo de Totalplay Shop exportado como SVG, acento cian, Manrope y brillo de marca morado → cian.
- **Cambio de ubicación:** primero se armaron como diapositivas 19 a 21 de «Product Design Status». A pedido de Alan se rehicieron en su archivo de presentación y se quitaron de ese deck, que volvió a sus 52 diapositivas originales.

**Las tres diapositivas:**
1. **Una persona, tres puertas** (`52:3`): 5.07 M de cuentas Totalplay. El 48 % usa la app cada mes. Mi Totalplay, el Shop y la app piden datos distintos y tienen 2, 3 y 4 pasos para entrar.
2. **Cada puerta vuelve a pedir lo mismo** (`52:59`): lo medido en dos recorridos de compra (cliente nuevo y cliente Telco), con la comparación hoy → con acceso único.
   - La dirección se capturó 3 veces (con acceso único sería 1).
   - Hubo que volver a buscar el producto 2 veces (con acceso único, 0).
   - La misma persona tiene 3 accesos distintos (con acceso único, 1).
   - Referencias externas: Baymard 2026 (18 % abandona cuando le exigen crear cuenta) y WCAG 2.2, criterio 3.3.7 de nivel A (no pedir dos veces el mismo dato).
3. **Tres plataformas, el mismo trabajo tres veces** (`55:2`), agregada después a pedido de Alan. Muestra el costo para Totalplay.
   - Tabla de 7 funciones que existen en Mi Totalplay, el Shop y la app (saldos y pagos, formas de pago, mi plan, WiFi, contrata adicionales, portabilidad, e inicio de sesión y seguridad). Cada columna lleva la captura real de su plataforma, tomada de la diapositiva de las tres plataformas del mismo deck. Otras 4 funciones están en dos plataformas.
   - Métricas: 21 → 7 versiones que mantener (−67 %) y 3 → 1 inicios de sesión.
   - Referencia: el estudio de impacto económico de Forrester encargado por Auth0 (548 % de ROI y +15 % de conversión en una empresa modelo).
   - Fórmula del ROI con los cuatro datos que faltan de TI y negocio para llevarlo a pesos.
   - Se descartó el costo de 70 dólares por reseteo de contraseña porque solo aparece en blogs de proveedores y es de 2011.
4. **La decisión** (`52:115`): opción 1, Acceso único Totalplay (recomendada), contra opción 2, vestir lo actual. Cada una dice qué resuelve, su esfuerzo y su impacto.

Cada diapositiva lleva notas del presentador con la transición a la siguiente y las fuentes. Se revisó con un script que buscó encimados y textos cortados, y con capturas.

## Versión final para Dirección (mismo día)

A pedido de Alan, la sección quedó en **3 diapositivas visuales** para sentarse con Dirección. Las 13 diapositivas anteriores del deck se **ocultaron** (no se borraron).
1. **Una persona, tres puertas** (`52:3`)
   - Capturas grandes de Mi Totalplay, el Shop y la app, cada una con cómo se entra y cuántos pasos tiene.
   - Indicadores: 5.07 M de cuentas, 3 accesos, 21 versiones de 7 funciones y 48 % que usa la app cada mes.
   - Se integró aquí lo de la diapositiva de costo (`55:2`), que se quitó.
2. **La misma dirección, tres veces** (`52:59`)
   - Tres capturas reales de la prueba de compra: registro, Mi cuenta y dirección de facturación de la tarjeta.
   - Se recortaron para que no salgan el correo ni el teléfono personales.
   - Indicadores: 3 → 1, 2 → 0 y 18 % (Baymard).
3. **La decisión** (`52:115`)
   - Captura de cada prototipo: opción 1 (versión A) y opción 2 (versión B).
   - Lo que resuelve cada una y su esfuerzo.
   - Franja «Pedimos»: aprobar la opción 1, la referencia de ROI de Forrester y los 4 datos para el ROI en pesos.

En las capturas de las cuentas reales se difuminaron el nombre, el número de cuenta y la dirección. Las capturas de la prueba de compra se subieron con `upload_assets`.

## Portada y versión minimalista (25 nov)

**Portada nueva** como diapositiva 1 de la sección (`58:2`). Sigue el layout de la portada de «Product Design Status»:
- Ilustración a sangre completa con fondo morado oscuro y brillo neón.
- Logo de Totalplay Shop, acento cian, título «Acceso único Totalplay», subtítulo y fecha de la sesión.
- La ilustración se generó con Figma AI (gpt-image-2.5-flare): un celular con escudo y código de verificación que conecta tres paneles de vidrio (web, tienda y app).

**Diapositivas de contenido, más minimalistas** (un mensaje por diapositiva, sin subtítulos):
- **Una persona, tres puertas:** capturas más grandes, cada una con su nombre y número de pasos, y dos cifras: 5.07 M y 21 → 7.
- **La misma dirección, tres veces:** capturas numeradas 1–3 y dos cifras: 2× y 18 %.
- **¿Por dónde empezamos?:** dos tarjetas con captura, promesa en una línea, tres puntos y etiquetas de esfuerzo e impacto. Cierra con «Pedimos: aprobar la opción 1 y empezar por el Shop».

**Captura de la opción 1:** se cambió por el login de la versión A sin reglas de contraseña («login · 1 contraseña vacía», `408:3`). Antes se usaba «contraseña lista», que mostraba las reglas de creación.

**Diapositiva nueva: «Una cuenta al centro de todo»** (`62:2`, 25 nov), entre la evidencia y la decisión. Presenta Mi Totalplay como plataforma matriz.
- Al centro, un círculo con brillo («Mi Totalplay · tu cuenta, una sola vez») que lista las funciones compartidas.
- Conexiones hacia Totalplay Shop (comprar), la app (usar tus servicios) y totalplay.com.mx (conocer y contratar).
- Dos beneficios: experiencia (1 acceso, datos una sola vez) y desarrollo y soporte (21 → 7).
- Se presenta como consecuencia del acceso único, no como rediseño de Mi cuenta, que Anabel pausó el 22 de octubre. El nombre final (Mi Totalplay o Cuenta Totalplay) queda abierto en las notas.

**Copy de la portada** (25 nov), alineado con la diapositiva de la cuenta matriz:
- Título: «Una cuenta para todo Totalplay», a 84 px para que no se cruce con la ilustración.
- Subtítulo: «Mi Totalplay al centro: un solo acceso para el Shop, la app y la web».
- La imagen se conservó.

**Pasaron a las notas del presentador:** el 48 %, 3 → 1, WCAG, la referencia de Forrester y los 4 datos para el ROI en pesos.

## Qué se modificó

- Figma Slides `hcpMuTIulBzY4ApTIUrUnu`: sección nueva al inicio con las tres diapositivas.
- Figma Slides `JjK4hsq5apNuzuKYSxxVev`: se quitaron las tres diapositivas que se habían agregado ahí y el deck quedó como estaba.
- Ningún archivo del repositorio.

## Por qué

En la preparación del 24 de noviembre, Jessica y Beto recomendaron abrir con la visión del acceso centralizado (unas tres diapositivas), recomendar la opción 1 y evitar términos técnicos como «single sign-on». Alan pidió datos duros y verificables: por eso las cifras de pruebas propias se marcan como internas, y las de Baymard, como encuesta en EE. UU.
