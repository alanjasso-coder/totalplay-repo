# Versión A: prototipo móvil conectado con microinteracciones

**Fecha:** 2026-11-25 10:20
**Tipo:** Documentación
**Requisitos:** Ninguno (portal web Marketplace publicado, fuera del PRD de Web Commerce)

## Qué se hizo

El prototipo móvil de la versión A (Figma `C3CXTEKITTvZQWXsqnwSg9`, página «01-login-registration») solo tenía conectados los breadcrumbs. Ahora se recorre completo, como el de escritorio, con Smart Animate (0.3 s, ease out) en todas las transiciones.

**10 pantallas móviles nuevas** para los estados que en móvil no existían. Son copias de las pantallas móviles que ya había, con los valores de escritorio. Están en dos secciones nuevas dentro de «04-propuesta-login/registro-light/moble»:

- «6 · Prototipo móvil · estados de captura y carga» (`4060:7360`):
  - **teléfono con número:** el número capturado y el botón Continuar activo;
  - **código a medio llenar;**
  - **código validando:** con el loader y «Validando código…»;
  - **iniciando sesión:** con «Iniciando sesión…»;
  - **creando cuenta:** con «Creando tu cuenta…».
- «7 · Prototipo móvil · inicio del flujo de registro (copia de teléfono y código)» (`4060:7361`): de 0a teléfono a 0e código validando. Las pantallas de celular y código son las mismas para login y registro, así que, como en escritorio, el registro necesita su propia copia para terminar en «registro · 1 datos vacío».

El loader y su texto se tomaron de las pantallas de escritorio. El botón Continuar se copió del botón «Iniciar sesión» móvil para que tenga el mismo estilo que el resto.

**Recorridos conectados (77 interacciones):**
- **Login:**
  1. teléfono → teléfono con número → código → código a medio llenar
  2. validando (avanza solo) → contraseña → iniciando sesión (avanza solo)
  3. elegir cuenta → confirmar dirección → dirección guardada → home
  - También se conectaron:
    - «Agregar otra dirección»;
    - «Más tarde»;
    - la cuenta única;
    - «Solicitar de nuevo» en el código con error.
- **Registro:**
  1. copia de teléfono y código → datos → datos completos → contraseña → contraseña lista
  2. creando cuenta (avanza solo) → agrega tu dirección → formulario lleno → dirección guardada → cuenta creada
  - «Más tarde» va directo a cuenta creada.
- **Restablecer:** «Olvidé mi contraseña» → nueva contraseña → lista → acceder con la nueva contraseña → iniciando sesión → elegir cuenta.

**Ajustes en las pantallas que ya existían:**
- **Flechas de regreso:** las del encabezado regresan a la pantalla anterior.
- **Breadcrumbs del código:** regresan a «teléfono con número», igual que en escritorio.

**Puntos de inicio:**
- **Nuevos:** «Login móvil · happy path con dirección» (`286:25076`) y «Registro móvil · happy path con dirección» (`4060:7767`).
- **Duplicados borrados:** las copias generaron 3 puntos de inicio «Flow 1». Se borraron.
- **Sin tocar:** el «Flow 1» que ya existía (`286:25064`).

**Cómo se comprobó:**
- **Recorrido del prototipo con un script:**
  - Desde el inicio del login se llega a la contraseña en el paso 5, al home en el paso 11 y a restablecer.
  - Desde el inicio del registro se llega a «cuenta creada» en el paso 11.
- **Transiciones:** las 72 de las secciones móviles usan Smart Animate.
- **Capturas:** de las dos secciones nuevas.

**Pendiente:** no se probó en modo presentación de Figma. La comprobación fue con el script y con capturas.

## Qué se modificó

- Figma `C3CXTEKITTvZQWXsqnwSg9`, página «01-login-registration»:
  - dos secciones nuevas con 10 pantallas;
  - interacciones en las secciones móviles de la versión A;
  - dos puntos de inicio nuevos.
- Ningún archivo del repositorio.

## Por qué

Alan aceptó conectar el prototipo móvil para que las microinteracciones de la captura también se vean en móvil. Además, según el equipo, en el Shop dominan los dispositivos móviles.
