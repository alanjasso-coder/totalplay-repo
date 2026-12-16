# Brief para Figma Make — login y registro del portal (desktop · tablet · mobile)

Para pegar en el chat de Figma Make junto con los frames de Figma. Los frames mandan en lo visual; este
documento manda en el comportamiento, los textos y las reglas de negocio. Si algo no está aquí ni en un frame,
**no lo inventes: déjalo como un marcador visible** ("pendiente de definir").

Archivo de Figma: `marketplace-UX-UI-refinement` · página `01-login-registration` · sección `02-propuesta-login-light`
(`https://www.figma.com/design/C3CXTEKITTvZQWXsqnwSg9/marketplace-UX-UI-refinement`).

---

## 1. Qué se construye

Un prototipo web **responsive** del acceso al portal Totalplay Shop. Una sola entrada por número de teléfono:
el sistema detecta si la persona ya tiene cuenta Totalplay y la manda a entrar, o a crear su cuenta.

```
Teléfono → Código (OTP de 4 dígitos) ─┬─ una cuenta ──→ 3A  → contraseña (PENDIENTE)
                                       ├─ varias cuentas → 3B  → contraseña (PENDIENTE)
                                       └─ sin cuenta ───→ R1 datos → R2 contraseña → R3 cuenta creada → regreso al origen
```

Todo en **modo claro**. Es un prototipo: sin backend, datos de ejemplo, OTP simulado.

## 2. Frames a pegar (de uno en uno, en este orden)

Pega cada frame con su nombre; no pegues enlaces. Para cada pantalla se da el frame de desktop y el de mobile; el
de tablet solo existe para la primera pantalla (ver sección 3).

| # | Pantalla | Desktop 1024×768 | Mobile 440×956 | Tablet 768×1024 |
|---|----------|------------------|----------------|-----------------|
| 1 | Teléfono | `64:2399` | `139:4386` | `158:2725` |
| 2 | Código (en espera) | `47:1311` | `145:2089` | — |
| 2a | Código · validando | `53:1390` | `147:2124` | — |
| 2b | Código · incorrecto | `53:1594` | `147:2256` | — |
| 2c | Código · vencido | `75:3916` | `147:2344` | — |
| 3A | Una cuenta | `110:1778` | `148:2380` | — |
| 3B | Varias cuentas | `110:1818` | `148:2462` | — |
| R1 | Registro · datos | `132:2542` | `148:2580` | — |
| R1-e | Error: correo inválido | `136:2233` | `148:2846` | — |
| R1-e | Error: correo ya registrado | `136:2374` | — (usar el de correo inválido como guía) | — |
| R2 | Registro · contraseña | `134:2058` | `148:2686` | — |
| R2-e | Error: contraseña no cumple | `136:2509` | `148:3060` | — |
| R3 | Cuenta creada | `135:2147` | `148:2775` | — |

Enlace a un frame: `…/marketplace-UX-UI-refinement?node-id=64-2399` (cambiar `:` por `-`).

## 3. Responsive: tres anchos

| Ancho de ventana | Layout |
|------------------|--------|
| **≥ 1024 px** (desktop) | Dos paneles 50/50. Izquierda: banner de 512 px de ancho a toda la altura. Derecha: panel de 512 px con el contenido de **392 px** de ancho. |
| **768 – 1023 px** (tablet) | Dos paneles, el banner **sigue visible pero más angosto: 384 px** (se recorta el centro de la imagen, no se escala). Panel derecho de 384 px con 24 px de margen: contenido de **336 px**. Altura = alto de ventana. |
| **< 768 px** (mobile) | **Sin banner.** Una sola columna a pantalla completa, margen de 24 px, contenido de 392 px como máximo (si la ventana es más ancha que 440, la columna se centra). El botón × arriba a la derecha y, si hay paso previo, el botón volver arriba a la izquierda. |

Reglas comunes a los tres:
- El título empieza a 150 px del borde superior (mobile: bajo la barra de estado, que **no** forma parte de la web).
- Lo que va "al pie" (texto legal, tarjeta de Préstamo, tarjeta de seguimiento) queda pegado abajo del panel.
- Contenido siempre en una columna; los campos de apellidos son la única fila de dos.
- Objetivos táctiles de al menos 44 px en mobile y tablet (en los frames los botones × y volver miden 36 px:
  **hazlos de 44 px de zona táctil** aunque el icono siga igual).

**Banner (panel izquierdo).** Carrusel de 3 imágenes verticales con puntos y avance automático (el ritmo no está
definido en diseño: usa 5 s como valor de prueba y márcalo como parámetro). Mientras no haya imágenes finales usa la imagen del frame como marcador. Texto encima de la imagen:
no lo inventes; en los frames no hay.

## 4. Sistema visual (modo claro)

Respeta lo que se ve en los frames; estos son los valores de referencia.

| Uso | Valor |
|-----|-------|
| Fuente | Manrope |
| Fondo de pantalla | `#fcfcfc` |
| Relleno de input | `#e8e8e8` |
| Texto principal / secundario / placeholder | `#1a1f28` / `#494949` / `#8694af` |
| Input **default** | borde `#d1d1d1`, 1,5 px |
| Input **activo** (foco) | borde degradado `#3b4559 → #b5bdce`, 2 px, **sin** colores de universo |
| Input con error | borde `#d00416`; texto de ayuda en `#d00416` (contraste 5,5:1) |
| Botón principal | degradado turquesa `#59cbe8 → #13728a` (como en los frames), texto blanco |
| Color por lógica de producto | Cuenta Totalplay / servicio = verde `#a9ce02 → #02a432` · Pagos y Préstamo = turquesa `#59cbe8 → #13728a` · Marketplace / compras = violeta→cian `#9410ff → #00caf0` |
| Gris | elemento inactivo |

Uso del color: verde para la cuenta Totalplay (borde de la cuenta activa, check, iconos de casa); turquesa para
pagos y para el indicador de progreso; violeta→cian para momentos de Marketplace (indicador de pasos del
registro, tarjeta "Sigue tus pedidos"). No restes color por minimalismo, pero **no uses degradado en inputs
vacíos**.

## 5. Comportamiento y datos simulados

**Teléfono.** Selector `MX +52` y campo de 10 dígitos (`inputmode="tel"`). El botón "Continuar" queda activo con
10 dígitos. Detección simulada:

| Número | Resultado |
|--------|-----------|
| `55 1234 5678` | una cuenta → 3A (nombre "Guillermo") |
| `55 2222 3333` | varias cuentas → 3B |
| cualquier otro de 10 dígitos | sin cuenta → registro (R1) |

**Código.** 4 casillas, una por dígito, avance automático y pegado del código completo (`autocomplete="one-time-code"`).
Mensaje fijo: "Lo enviamos por WhatsApp a +52 55 1234 5678." (usar el número tecleado). Temporizador "Reenviar código en 45 s".
- `1234` → "Validando código…" (1,5 s) → siguiente pantalla según la tabla anterior.
- `0000` → vencido: casillas deshabilitadas, "El código venció. Pide uno nuevo." y botón "Reenviar código".
- cualquier otro → incorrecto: casillas en rojo, "El código no es correcto. Inténtalo de nuevo."
- Reenviar vuelve al estado de espera y reinicia los 45 s.

**3A · una cuenta.** Sin clic: la cuenta aparece seleccionada y una barra de progreso avanza 3 s con el texto
"Entrando con esta cuenta…". "Usar otro número" cancela y vuelve a la pantalla de teléfono.

**3B · varias cuentas.** Tres cuentas (primera preseleccionada), enlace "Ver más", botón "Continuar con esta cuenta" y
"Usar otro número".

**Después de 3A/3B** va la contraseña, **que todavía no está diseñada**. Muestra una pantalla marcador:
"Aquí sigue la contraseña — pendiente de definir". No diseñes tú un login con contraseña.

**Registro.**
- R1: el celular llega verificado (campo no editable con check). Campos: Correo electrónico, Nombre, Apellido paterno,
  Apellido materno (opcional). Indicador de 3 pasos. Texto legal solo mencionado, **sin casilla**.
  Errores: correo con formato inválido y `correo@ejemplo.com` simula "ya registrado".
- R2: un solo campo de contraseña (con ojo para ver/ocultar) y cuatro reglas que se marcan en vivo: mínimo 8
  caracteres, una mayúscula y una minúscula, un número, un carácter especial. Al intentar crear la cuenta sin
  cumplirlas, error de campo y reglas faltantes en rojo. **Las reglas definitivas las define Sistemas**: déjalas
  como parámetros fáciles de cambiar.
- R3: confirmación y barra de progreso de ~3 s con "Volviendo a lo que hacías…"; después, pantalla marcador
  "Aquí vuelve la persona a la página de origen". "Ir al inicio" salta ese regreso.

**Botón ×** en todas las pantallas: cierra el acceso (pantalla marcador "Se cierra el acceso").
**Botón volver**: paso anterior (código → teléfono, contraseña → datos).

## 6. Textos exactos

Usa estos textos tal cual; los de los frames mandan si difieren.

- **Teléfono:** "Ingresa tu número de teléfono" / "Inicia sesión o crea tu cuenta." / "Usa el número de tu **cuenta Totalplay** y accede a **más formas de pagar**" / "Continuar" / "Al continuar, aceptas las **Condiciones de uso** y el **Aviso de privacidad** de Totalplay Shop."
- **Código:** "Ingresa el código" / "Lo enviamos por WhatsApp a +52 55 1234 5678." / "Reenviar código en 45 s" / "Validando código…" / "El código no es correcto. Inténtalo de nuevo." / "El código venció. Pide uno nuevo." / "Reenviar código"
- **3A:** "¡Hola Guillermo!" / "Encontramos tu cuenta Totalplay." / "Entrando con esta cuenta…" / "Usar otro número"
- **3B:** "¡Hola Guillermo!" / "Elige con qué cuenta Totalplay quieres entrar." / "Ver más" / "Continuar con esta cuenta" / "Usar otro número"
- **Tarjeta al pie de 3A/3B:** "Paga con Préstamo Totalplay*" / "Más beneficios con tu cuenta Totalplay" / "*Sujeto a aprobación"
- **R1:** "Crea tu cuenta" / "Completa tus datos para comenzar a comprar." / Celular · Correo electrónico · Nombre · Apellido paterno · Apellido materno (opcional) / "Continuar" / errores: "Escribe un correo válido, por ejemplo nombre@correo.com." · "Este correo ya tiene una cuenta. Usa otro correo o inicia sesión."
- **R2:** "Crea tu contraseña" / "Será la clave para entrar a tu cuenta Totalplay." / "Mínimo 8 caracteres" · "Una mayúscula y una minúscula" · "Un número" · "Un carácter especial" / "Crear cuenta" / error: "Tu contraseña aún no cumple las reglas."
- **R3:** "¡Tu cuenta está lista!" / "Te llevamos de regreso a lo que estabas haciendo." / "Volviendo a lo que hacías…" / "Ir al inicio" / tarjeta "Sigue tus pedidos desde tu cuenta" · "Todo en un solo lugar"

Las cuentas de 3A/3B son ejemplos (dirección y plan ficticios, como en los frames): no uses datos reales de clientes.

## 7. Reglas de negocio que no se pueden romper

1. **Préstamo Totalplay nunca se muestra a una persona no identificada.** Aparece solo en 3A y 3B (ya identificada),
   siempre con "*Sujeto a aprobación". En teléfono, código y registro no se menciona.
2. No se compra sin cuenta: el registro es la única vía para quien no la tiene.
3. No dependas solo del OTP para entrar: por eso existe el paso de contraseña tras 3A/3B (pendiente de diseñar; la
   decisión entre OTP solo, OTP + contraseña u OTP + contraseña según riesgo sigue abierta).
4. Sin cuentas regresivas, escasez ni mensajes de pérdida en ningún texto.

## 8. Accesibilidad mínima

- Contraste de texto ≥ 4,5:1 (los frames ya lo cumplen salvo el placeholder `#8694af` sobre `#e8e8e8`, ≈ 2,5:1:
  si puedes, oscurécelo ligeramente en el prototipo y avísalo).
- Etiquetas visibles en todos los campos; errores asociados al campo con `aria-describedby`.
- Orden de foco lógico; el foco visible usa el degradado de 2 px del input activo.
- Teclados correctos: `tel` para teléfono y código, `email` para correo, `new-password` para la contraseña.

## 9. Fuera de alcance (no lo construyas)

Pantalla de contraseña del login · selección de preferencias o perfilamiento · recuperación de contraseña · estado
con teclado del sistema · tablet de las pantallas 2 a R3 (se derivan de la regla de la sección 3) · cualquier
conexión a servicios reales.

## 10. Cómo usarlo en Make

1. En Figma: Make → archivo nuevo. Pega primero este documento como mensaje.
2. Pega los frames **de uno en uno**, en el orden de la tabla, indicando cada vez el nombre de la pantalla.
3. Pide una primera versión de las pantallas 1–2 y revisa el responsive antes de continuar con las demás.
4. Si tu plan incluye modo de plan, úsalo para revisar el plan antes de que escriba código.
5. Abre el enlace de preview y reduce la ventana a 1024, 768 y 440 px para comprobar los tres layouts.

**Pendientes que este brief no cierra:** contraseña del login; reglas de contraseña (Sistemas); redacción del
Préstamo (Negocio y Jurídico); imágenes finales del banner; diseño de tablet para las pantallas 2 a R3.
