# Alta de sellers: portal de desarrollo (Sistemas) vs. propuesta v2

**Fecha:** 2026-10-28 · **Autor:** Alan Jasso

> **Superada en parte (actualizado el 2026-11-11).** Desde el 3 nov, el set de datos de Dev se toma
> como definitivo. Así quedaron las peticiones de la sección 3:
> 1. **Quitar el Excel obligatorio:** Dev lo mantiene (carga XLS, 6 nov). Sigue abierto.
> 2. **Crear la cuenta al inicio:** **TI lo rechazó** (6 nov). Solo se acepta pedir el correo
>    primero para recuperar el avance.
> 3. **Varias marcas y RFC con un solo correo:** «Mis negocios» de Dev ya permite varios negocios
>    por cuenta. El administrador de grupo sigue abierto.
> 4. **«¿Cómo operas hoy?»:** el integrador se pregunta una vez, con el catálogo de TI, y no se
>    mencionan otras plataformas (3 nov).
> 5. **Explicar los tipos de negocio:** se diseñan tres modalidades, contra los dos tipos de Dev.
>    Sigue abierto.
> 6. **Prellenar con la Constancia y deducir el tipo de persona:** **rechazado** (3 nov). El tipo
>    de persona se elige antes del RFC.
> 7. **Correos:** se rediseñaron los 20, con entrega el 10 nov.
>
> Los pasos 3 a 5 de Dev se capturaron el 5 y el 6 nov (FigJam, sección `655:13870`). Estado vigente
> en [docs/sellers.md](../../docs/sellers.md).
**Qué compara:** lo que construyó Sistemas en el ambiente de desarrollo (portal-sellers-dev, recorrido en
FigJam *Scratchpad del sprint → Section 1*, pasos 1 y 2 de 5) contra la propuesta de flujo v2 (FigJam,
sección *v2*).
**Límite:** solo se capturaron los pasos 1 y 2 del portal. Los pasos 3 a 5 (documentos, contrato y lo
que siga) y todo lo que pasa detrás (Mesa de control, correcciones) quedan como "sin ver" hasta
capturarlos o ver la demo de Sistemas.

Leyenda: ✅ coincide · 🟡 coincide en parte · ❌ cambia · ⬜ sin ver en dev

---

## 1. Comparación por tema

| # | Tema | Dev (hoy) | v2 (propuesta) | | Qué pedir a Sistemas |
|---|---|---|---|---|---|
| 1 | Portal | Un solo portal: "Tu negocio, en un solo lugar" (pedidos, pagos, facturas y seguimiento de la afiliación) con "Quiero afiliar mi negocio" | Un solo portal; se llega desde "Vende con nosotros" (footer) y la landing | ✅ | Enlazar la landing directo al registro |
| 2 | Cuenta | No hay cuenta al inicio: se llena todo el paso 1 y al final se verifica el correo | Cuenta primero (correo, nombre, celular, contraseña) y verificación al inicio | ❌ | Crear la cuenta y verificar el correo **antes** del formulario largo, para poder guardar y retomar |
| 3 | Verificación | Modal "Confirma tu correo" con código de 4 dígitos; correo de informacion@totalplay.com.mx con marca Totalplay y "codigo" sin acento | Código con vigencia y reenvío visibles | 🟡 | Marca Totalplay Shop, ortografía, vigencia y botón de reenviar |
| 4 | Tipo de negocio | "Seller" o "Restaurante", sin explicar qué es cada uno | Shop, Restaurantes y On Demand con descripción; además tipo de seller (marca, distribuidor, servicio) | ❌ | Explicar cada opción; definir On Demand |
| 5 | Categoría | Selección múltiple dibujada con botones de opción única (radio) | Categoría por marca | ❌ | Casillas o chips para selección múltiple |
| 6 | Contacto | Nombre, apellidos, dos teléfonos de contacto, teléfono del negocio, "¿Quién te recomendó?", correo de contacto | El correo es la llave; datos mínimos al inicio | 🟡 | Quitar el segundo teléfono de contacto; mantener "¿Quién te recomendó?" como opcional |
| 7 | Integrador | Casilla "Trabajo con un integrador tecnológico" dentro de contacto; abre integrador, contacto, teléfono y correo. En restaurante, aparte: "Opero en otras plataformas de delivery" | Un bloque "¿Cómo operas hoy?": dónde vendes → si usas integrador → define la carga | ❌ | Agrupar las dos preguntas, explicar el término y usar la respuesta para definir la modalidad de carga |
| 8 | Logística | Tipo de paquetería: por paquetería (registra su CEDIS) o entrega de sucursales (registra cada sucursal); tipo de envío (p. ej. Estafeta) | Solo sucursales en el desvío de Restaurantes y On Demand; envío en la negociación | ❌ (**hueco de la v2**) | — · **Agregar a la v2** un paso "Cómo entregas" |
| 9 | Catálogo | "¿Cuántos productos tienes?" y **Excel de productos obligatorio** (plantilla técnica: yuju-id, product-id-type, update-delete, URLs de imágenes) | Cantidad de productos para clasificar; método de carga; **catálogo después del alta** | ❌ | **Quitar el Excel obligatorio** de la afiliación (acuerdo de Cristina, 27 oct) |
| 10 | Restaurante | Sucursales, tipo de tienda, modalidad de carga de menú (obligatoria) y "Opero en otras plataformas de delivery" | Desvío con sucursales, horarios y número de marcas | 🟡 | Menú también después del alta; confirmar si piden horarios |
| 11 | Marcas y RFC | Un nombre comercial por registro; en los pasos 1 y 2 no se ve manejo de varias marcas o RFC | Panel "Mis marcas": marca primero, luego RFC (nuevo o ya registrado); administrador del grupo | ❌ ⬜ | Confirmar si el portal permite varias marcas y RFC con un solo correo |
| 12 | Datos fiscales | Paso 2: tipo de persona, RFC, CURP (opcional), razón social, régimen fiscal, uso de CFDI, correo administrativo, domicilio fiscal. Aviso útil: nombre comercial y razón social son distintos | Subir la Constancia de Situación Fiscal y prellenar; persona física o moral deducida del RFC | 🟡 | Prellenar con la Constancia (la APK ya tiene reglas de OCR) y deducir el tipo de persona |
| 13 | Progreso | Barra "Paso 1 de 5" | Panel con estado por marca y RFC, y siguiente paso | 🟡 | Mostrar estado y siguiente paso fuera del formulario |
| 14 | Retomar | No se ve en las capturas. Odilia dijo que al volver con el mismo correo ofrece continuar | Guardar y retomar en cualquier momento | ⬜ | Confirmar cómo funciona |
| 15 | Documentos | ⬜ (pasos 3 a 5 sin capturar) | Lista por persona, validación al subir, avance "3 de 5" | ⬜ | — |
| 16 | Revisión, contrato, alta y acceso a Mirakl | ⬜ (demo pendiente) | Correcciones por documento, firma con avance, aclaración o rechazo con motivo, botón "Entrar a Mirakl" | ⬜ | — |
| 17 | Mensaje de confianza | "Tus datos se almacenan de forma segura" | — | ✅ | Mantenerlo |

---

## 2. Lo que dev tiene y la v2 no (hay que sumarlo a la v2)

1. **Logística:** paquetería con CEDIS o entrega desde sucursales, y tipo de envío.
2. **"¿Quién te recomendó?"**: origen del lead, útil para el hunter.
3. **Datos fiscales finos:** régimen fiscal, uso de CFDI y CURP.
4. **Correo de contacto administrativo**, distinto del correo de acceso.
5. **Tipo de tienda** (departamental, boutique, cafetería…), opcional.

Hipótesis por confirmar con Odilia: "entrega de sucursales" en Seller podría ser lo que llaman **On Demand**.

---

## 3. Qué pedir a Sistemas (por prioridad)

1. **Quitar el Excel de productos y el menú obligatorios** de la afiliación; van después del alta.
2. **Crear la cuenta y verificar el correo al inicio**, con guardar y retomar.
3. **Varias marcas y RFC con un solo correo**, con un administrador del grupo (confirmar si ya existe).
4. **Un bloque "¿Cómo operas hoy?"** que junte el integrador y las otras plataformas y defina la modalidad de carga.
5. **Explicar los tipos de negocio** y usar selección múltiple real en categoría.
6. **Prellenar los datos fiscales** con la Constancia y deducir el tipo de persona del RFC.
7. **Correos con marca Totalplay Shop**, vigencia del código y botón de reenviar.

## 4. Pendiente para completar la comparación

- Capturar los pasos 3 a 5 del ambiente de desarrollo.
- Ver la demo de Sistemas (correcciones, contrato, alta).
- Revisar las opciones del desplegable "Modalidad de carga de menú".
