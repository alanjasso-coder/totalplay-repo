# Inventario de componentes · Portal de afiliación de Dev

Fuente: FigJam «Scratchpad del sprint» (`xdXZPedLkF2EelrSyUwPVK`), sección `655:13870` «auditoria profunda registro sellers». Son 74 capturas, revisadas el 9 nov 2026 por 3 agentes. Los datos personales están anonimizados.

## Estilo común observado

**Header**
- Barra con degradado de berenjena a morado.
- Logo «Totalplay Shop», un divisor y un texto que cambia según la pantalla: «Portal administrativo» en el login, «Administración de mi negocio» en el registro.

**Barra de progreso**
- Línea fina con relleno en degradado azul.
- El texto «Paso N de 5» aparece solo en algunos builds.

**Tarjeta del formulario**
- Fondo gris muy claro, radio de unos 16 px, borde sutil y sombra.

**Títulos**
- «Paso N: …» en bold muy grueso, con un subtítulo gris.

**Etiquetas**
- En bold pequeño. El asterisco de obligatorio va en magenta. Los opcionales llevan «(opcional)», pero no de forma uniforme.

**Inputs**
- Blancos, con borde gris lavanda y radio de unos 8 px. En la pantalla de recuperar contraseña son grises y sin borde.

**Botones**
- Primario: píldora con degradado de cian a periwinkle y texto navy en bold. Tiene tres radios distintos.
- Secundario: píldora blanca con borde y texto morado.
- De texto: morado, con flecha a la izquierda («← Cancelar», «← Atrás»).

**Color de acento**
- Magenta o morado en checkbox, foco de los select, chip activo y opción seleccionada.

**Enlaces**
- Azules en «Editar», «Siguiente en cargar», «+ Agregar rango», «Términos» y en el login.
- Morados en «selecciona un archivo» y «Empezar de nuevo».

**Sello de build visible**
- «f4a9140», «380f329» y «cf9176d»: las capturas vienen de builds distintos.

## Componentes únicos

### Átomos

| Componente | Estados vistos | Dónde aparece | Notas |
|---|---|---|---|
| Etiqueta de campo | obligatoria (*), opcional | todo | «Correo de integrador», «Núm. int.» y «Uso de CFDI» no llevan ni * ni «(opcional)» |
| Texto de ayuda | estático | Paso 1 paquetería, CURP, Cuenta bancaria | Unas veces va debajo del campo y otras encima |
| Input de texto | vacío, placeholder, lleno, foco (solo login, azul), autollenado deshabilitado, desbordado | todo | Anchos 1/1, 1/2 y 1/3 |
| Input de hora | habilitado, deshabilitado | Paso 4, horario | — |
| Checkbox | sin marcar, marcado (magenta), foco con anillo morado | Paso 1, Paso 4, términos | Radio de unos 4 px |
| Indicador de opción (círculo) | vacío, relleno morado | lista de categorías | Usa radio en una selección múltiple |
| Botón primario degradado | por defecto, deshabilitado (degradado pálido, texto gris: «Validar» en el OTP, «Enviar solicitud») | todo | Radios de ~6, ~12 px y píldora |
| Icono en baldosa | — | OTP (sobre), afiliación pendiente (historial), dropzone (nube), recuperar contraseña (llave) | Baldosa lavanda/azul claro con radio; el mismo patrón en 4 lugares |
| Botón secundario con contorno | habilitado, deshabilitado (texto gris) | footer, éxito, seguimiento | El estado de «Guardar» es inconsistente |
| Botón de texto | por defecto | «← Cancelar», «← Atrás», «Empezar de nuevo» | — |
| Enlace | — | — | Dos colores |
| Chip de estado | Pendiente (ámbar), vacío | seguimiento | — |
| Barra de progreso | 10–100 % | pasos 1–5 | — |
| Logo | grande a color; pequeño en blanco | login, header | — |
| Encabezado de sección | — | Domicilio fiscal, Representante legal, Documentos | — |

### Moléculas

| Componente | Estados vistos | Dónde aparece | Notas |
|---|---|---|---|
| Input de teléfono con prefijo «(+ 52 )» | vacío, lleno | Paso 1, representante, sucursal | Obligatorio u opcional |
| Input de código (OTP) | vacío con placeholder de puntos, cursor | modal «Confirma tu correo» | Un solo campo centrado, no casillas separadas; el placeholder muestra 6 puntos (en la revisión del 3 nov se habló de 4 dígitos: confirmar) |
| Input con validación correcta | éxito «Código postal válido.» con check verde | CP en el Paso 2 y en el Paso 4 | — |
| Select simple | placeholder «Seleccionar», lleno, abierto (borde magenta), deshabilitado, autollenado deshabilitado | Tipo de negocio, Integrador, Tipo de envío, Modalidad de menú, Tipo de persona, Régimen, CFDI, Colonia, Estado, Banco | «Seleccionar» aparece como opción; valores del SAT en MAYÚSCULAS y cortados con «…» |
| Lista desplegable | opción seleccionada (lila + magenta), hover, normal | todos los select | Scroll rosa; sin buscador |
| Multi-select (Categoría) | placeholder, abierto, seleccionado, foco de opción azul, lleno separado por comas | Paso 1 | Sin chips; 21 categorías de productos y 21 cocinas |
| Panel del select dependiente | «Selecciona primero el tipo de negocio» | Paso 1 | El campo no se deshabilita |
| Aviso de seguridad / info | estático | Paso 1 («Tus datos se almacenan de forma segura.») y Paso 2 (facturación) | Lavanda, icono de escudo |
| Aviso informativo con enlace | estático | Paso 1 («descarga la plantilla de productos») | — |
| Aviso de comisión | estático | Paso 5 («Condición de venta: Comisión del 15% + IVA sobre ventas.») | — |
| Aviso descartable (X) | abierto | Paso 3 (el nombre del representante debe coincidir con la INE) | — |
| Aviso de éxito | — | Paso 3 («¡Listo! Ya están cargados todos tus documentos») | — |
| Dropzone | vacía | Paso 1 (XLS/XLSX), Paso 2 (PDF), Paso 3 (una sola zona para 5 documentos) | El icono es de descarga; acepta JPG aunque dice «PDF» |
| Archivo cargado | éxito, verde, con X | menú de restaurante, Constancia | «1.2 MB · Cargado» |
| Fila de documento con estado | «Siguiente en cargar», «Cargada» con X | Paso 3, Paso 5 | — |
| Pestañas de sucursal (chips) | activa, «Agregar sucursal +» | Paso 4 | La etiqueta cambia al nombre de la sucursal |
| Pestañas subrayadas | activa magenta, inactiva gris | horario | — |
| Fila de horario por día | abierto, cerrado | Paso 4 | Checkbox, «Abierto»/«Cerrado», hora inicio «a» hora fin, «+ Agregar rango» |
| Casilla de términos | sin marcar, marcada | Paso 5 | Bloquea «Enviar solicitud»; «aviso de privacidad» no tiene enlace |
| Loader modal | «Validando direcciones», «Enviando tu solicitud» | Paso 4, Paso 5 | Fondo desenfocado |
| Caja clave/valor | — | éxito (folio y fecha) | — |
| Barra de acciones | — | todos los pasos | «← Cancelar» · «Guardar» · «Continuar» / «Enviar solicitud» |
| Encabezado de paso | — | todos los pasos | — |

### Organismos

| Componente | Notas |
|---|---|
| Header de la app | Sin usuario (registro y seguimiento) |
| Tarjeta de autenticación | Login (solo correo, con «¿Olvidaste tu contraseña?») y recuperar contraseña (icono de llave, «Enviar código») |
| Grupo condicional del integrador | Integrador, Nombre, Teléfono y Correo |
| Sección «Tipo de paquetería» | Checkboxes y campos condicionales |
| Configuración adicional para restaurante | Sucursales, tipo de tienda, modalidad de menú, menú y delivery; varía según el build |
| Grupo de domicilio con CP | El CP no va primero; Colonia y Estado deshabilitados hasta capturarlo; opción «Otro» |
| Grupo de representante legal | También se pide a persona física |
| Lista de documentos | — |
| Mapa con pin | Google Maps con pin magenta |
| Tabla de horario | Pestañas «Regulares» / «Fechas especiales» y 7 días |
| Tarjeta de resumen con «Editar» | Mi negocio, Datos fiscales, Datos bancarios, Documentación, Sucursales y horarios |
| Modal «Tienes una afiliación pendiente» | «Empezar de nuevo» / «Continuar mi afiliación»; sin X |
| Modal de verificación de correo (OTP) | Título «Confirma tu correo» con X; tarjeta interior con icono de sobre en baldosa, «Ingresa el código que enviamos a [correo]», input de código y botón «Validar» (deshabilitado hasta escribir); fondo desenfocado (Paso 1) |
| Tarjeta «Información de la solicitud» | — |
| Tarjeta «Documentos enviados» | Agrupados por negocio y por sucursal; chips «Pendiente» |
| Línea de tiempo vertical | Completado, en curso, pendiente; 4 hitos |

### Plantillas

- Autenticación.
- Paso de formulario: header, progreso, tarjeta y acciones.
- Pantalla de éxito con folio.
- Seguimiento de afiliación.
- Correo de bienvenida (fuera del portal).

## Alcance

Entra el flujo de registro (login, recuperar contraseña, OTP, pasos 1 a 5, envío), el seguimiento de afiliación y el correo. **Fuera de alcance:** la plataforma completa del seller («Mis negocios» y su menú: header con usuario y menú desplegable, menú lateral, hero, pestañas con contador, buscador y filtros, tarjetas de solicitud).

## Prioridad: UI kit

Lo que entra ahora es lo que el kit necesita: componentes, variantes y estilo. Los **estados de los componentes** (error, foco, deshabilitado, hover) los define o propone Beto en el kit; no hace falta capturarlos en Dev.

## No se vio (huecos de evidencia, no bloquean el kit)

- **Contenido de «Fechas especiales».**
- **Contrato y firma:** ya existen en Dev según la sesión del 6 de noviembre, pero no hay capturas.
- **Vistas de Mesa, Catálogo y Comercial.**
- **Versión mobile.**

## Inconsistencias para el UI kit

1. **Foco:** cambia de color según el control (azul en login y opciones, magenta en select, anillo morado en checkbox).
2. **Botón primario:** usa tres radios distintos y no tiene un estado deshabilitado claro.
3. **Inputs:** hay dos estilos, blanco con borde y gris sin borde.
4. **Enlaces:** hay dos colores, azul y morado.
5. **Multi-select:** usa radios, sin chips ni buscador.
6. **«Seleccionar»:** aparece como opción dentro de las listas.
7. **Mayúsculas:** no son homogéneas en etiquetas ni en opciones; los valores del SAT van en MAYÚSCULAS y cortados.
8. **Opcional:** se marca de forma inconsistente, y la ayuda va unas veces encima y otras debajo del campo.
9. **Icono de la dropzone:** es de descarga, no de subida.
10. **Sello de build:** queda visible para el usuario.
11. **Nombre del producto:** cambia entre «Portal administrativo», «Administración de mi negocio» y «Portal de Comercios Totalplay».
12. **Modales:** el de verificación (OTP) tiene X y el de afiliación pendiente no. Los dos usan una tarjeta dentro de la tarjeta.

## Fuera del UI kit · fallas funcionales vistas (para TI)

**Paso 2: datos fiscales**
- Uso de CFDI muestra 24 opciones, sin filtrar por persona.
- Régimen muestra 12 opciones para persona física y 8 para moral.
- Persona física pide «Razón social» como obligatorio, y también al representante legal.
- La Colonia que se elige no coincide con la calle que se autollena.

**Paso 3: documentos**
- Acepta JPG y archivos que no corresponden.
- Tiene una sola dropzone que asigna los archivos en orden.

**Paso 5: resumen**
- No retiene «Mi negocio».
- Omite el comprobante de domicilio.
- Muestra la cuenta y la CLABE sin enmascarar.

**Seguimiento**
- El RFC no coincide con el del resumen.
- Aparece «Productos del comercio», que nunca se pidió.
- El estado de cuenta se agrupa bajo la sucursal.

**Correo de bienvenida**
- Usa la plantilla de Restaurantes para un seller de Shop.
- Pide documentos que ya se subieron.
- Manda la contraseña en texto plano.
