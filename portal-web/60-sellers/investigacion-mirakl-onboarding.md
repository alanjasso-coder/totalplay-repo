# Investigación: Mirakl y el alta de sellers

**Fecha:** 2026-10-27 · **Para:** Alan Jasso (responsable del registro y onboarding de sellers)

> **Corrección (2026-11-11).** La equivalencia «tienda de Mirakl = RFC / acreedor» de este
> documento es incorrecta. En la demo de Mirakl del 27 oct (seller Endomex), varias tiendas
> compartían el mismo RFC. En Mirakl, una tienda es una marca, y un RFC puede tener varias.
> Ver [docs/sellers.md](../../docs/sellers.md).
**Versión para compartir (página privada):** https://claude.ai/artifact/HBqveFoLRdGuU9JbqgzZxn
**Pregunta de partida:** ¿qué resuelve Mirakl para dar de alta a un seller y cómo organiza su
identidad (persona, empresa, tienda)? Con eso se decide qué parte del flujo de afiliación se apoya en
Mirakl y cuál se diseña desde cero.

**Cómo leer las fuentes:** cada dato lleva su número de fuente [n] (lista al final). Se marca el tipo:
**oficial** (documentación técnica de Mirakl), **marketing** (páginas comerciales de Mirakl),
**operador** (guías de marketplaces reales que usan Mirakl) o **tercero** (conectores de pago u otros
proveedores). "Leído" = abrí la fuente; "buscador" = solo vi el resumen del buscador. La
documentación de ayuda de Mirakl (help.mirakl.com) pide acceso de cliente: no la pude leer.

---

## 1. Respuestas cortas

| Pregunta | Respuesta | Confianza |
|---|---|---|
| ¿Mirakl tiene onboarding? | **Sí, pero parcial.** Invitación o autorregistro con formulario, contraseña, aceptación de términos, lista de tareas, carga de documentos y aprobación del operador. El KYC formal va aparte (Mirakl Payout o conectores de pago). | Media: patrón confirmado en operadores reales y marketing; la configuración exacta está en la ayuda cerrada. |
| ¿Un usuario puede manejar varias tiendas (caso Alsea)? | **Sí, a nivel plataforma.** La API oficial de seller lo prevé: "Use this parameter when your user has access to several shops" [1]. Si no se indica tienda, se usa la tienda por defecto del usuario. | Alta (oficial). Falta ver cómo lo resuelve la interfaz. |
| ¿Qué es una "tienda" en Mirakl? | La entidad que vende. Guarda razón social, identificador fiscal, contacto, datos bancarios y campos adicionales. **Equivale a un RFC / acreedor de Totalplay.** | Alta en los campos [1]; la equivalencia es inferencia. |
| ¿Existe "creado pero sin acceso"? | **Sí:** una tienda puede quedar suspendida desde su creación en espera de aprobación (`PENDING_APPROVAL`) o porque le faltan campos obligatorios (`INCOMPLETE_PROFILE`). [1] | Alta (oficial). |
| ¿Cubre lo propio de Totalplay? | **No:** Mesa de control con documentos mexicanos, contrato con cuatro firmas, gobierno de proveedores y número de acreedor no aparecen en ninguna fuente. | Alta (ausencia en todas las fuentes). |

---

## 2. El onboarding de Mirakl

### 2.1 Qué trae

- **Invitación y autoservicio.** Mirakl ofrece herramientas para invitar a sellers propios y portales
  de autoservicio donde el seller corrige sus errores antes de que lleguen al operador [2, marketing,
  leído].
- **Reglas de aceptación.** Reglas configurables, calificación automática de calidad, seguimiento de
  niveles de servicio y suspensión automática [2].
- **Formulario, contraseña, términos y lista de tareas.** En Best Buy (opera sobre Mirakl), el seller
  recibe un correo de bienvenida, crea su cuenta y, en el formulario de Mirakl, configura su perfil,
  crea su contraseña, acepta los términos y abre la lista de tareas de onboarding [3, operador, leído].
  MediaMarktSaturn sigue el mismo patrón: formulario con documentos, términos y un correo de
  confirmación para crear la contraseña; el login es correo + contraseña [4, operador, buscador].
- **Documentos por tienda.** La API del operador permite listar, descargar y borrar documentos de
  cada tienda (S30, S31, S33) [5, oficial, leído] y subirlos (S32, `POST /api/shops/documents`, un
  archivo por tipo de documento) [6, oficial, leído]. Los tipos de documento son configurables (DO01) [5].
- **Campos a medida.** El operador puede añadir campos propios a la tienda (AF01) de tipo texto,
  fecha, número, sí/no, enlace, lista o expresión regular, y decidir si el seller los ve y edita
  (`READ_WRITE`) o si solo los ve el operador (`INVISIBLE`) [5].
- **Estados de la tienda.** `suspension_type` admite: `PENDING_APPROVAL` (suspendida desde su
  creación), `INCOMPLETE_PROFILE` (faltan campos obligatorios en el perfil), `MANUAL` y
  `AUTOMATIC_SUSPENSION` [1]. Un integrador lee las solicitudes nuevas con
  `GET /api/shops?shop_states=WAITING_FOR_APPROVAL` [7, tercero, leído].
- **KYC.** La tienda tiene un bloque `kyc` con `status` y `reason` (motivo de rechazo), disponible
  solo si la función de KYC está activa [1]. La verificación la hace Mirakl Payout (Mirakl promete
  verificar en minutos) [2] o un conector de pagos (Stripe, Adyen, Mollie, Mangopay) que escribe el
  resultado en Mirakl [8, 9, 10, tercero, buscador]. Cada conector nombra sus estados a su manera; en
  Adyen son "esperando datos", "esperando verificación" y "fallido" [9].

### 2.2 Módulos aparte

- **Mirakl Connect (FastTrack Onboarding):** red de sellers ya verificados. Cuatro pasos: perfil con
  documentos, KYC, inventario y precios, envíos. Se completa una vez y se reutiliza en varios
  marketplaces [11, marketing, leído]. Está pensado para sellers que venden en muchos marketplaces; no
  resuelve el alta de un comercio local en Totalplay.
- **Mirakl Payout:** KYC y pagos a sellers. No encontré confirmación de que funcione en México [12,
  marketing, buscador].

### 2.3 Qué no trae (lo propio de Totalplay)

Ninguna fuente menciona: validación de Mesa de control con OCR de documentos mexicanos (CSF, acta
constitutiva, poder), contrato con firma de seller, Director, Jurídico y Apoderado Legal, alta en
gobierno de proveedores de Grupo Salinas, lista negra ni número de acreedor. **Esa parte es tuya.**

---

## 3. Modelo de identidad: Mirakl ↔ Totalplay

| Totalplay (Cristina, 26 oct) | Mirakl | Relación | Fuente y confianza |
|---|---|---|---|
| **Usuario** (correo + contraseña) | Usuario de la tienda (login correo + contraseña [4]) | 1 usuario → varias tiendas, con una tienda por defecto | [1] oficial |
| **Acreedor = RFC = razón social** | **Tienda (shop)**: `corporate_name`, `tax_identification_number`, `identification_number` (en Francia sería el SIRET), `VAT_number` [1] | 1 tienda = 1 RFC | Campos: oficial. Equivalencia: inferencia |
| **Número de acreedor** | No existe como campo nativo; se puede guardar como campo adicional (así escriben datos de verificación otros integradores [7]) | Atributo de la tienda | Inferencia |
| **Comercio** (nombre comercial que abarca varios RFC, p. ej. La Universal) | No encontré una entidad que agrupe tiendas. `shop_name` es el nombre visible de cada tienda [1] | Varias tiendas con el mismo nombre comercial | No verificado |
| **Sucursales** | No encontré una entidad "sucursal" en la API pública. En Mirakl Connect un seller puede tener varias tiendas, por ejemplo una por país, idioma o unidad de negocio [13] | Por definir | No verificado |
| **Roles** (Mesa de control, catálogo, etc.) | Hay roles de usuario de tienda (RO02, `GET /api/users/shops/roles`) [5]; un usuario puede tener varios roles a la vez [14, operador, buscador] | — | Oficial (existencia) |

**Ojo con el nombre:** Mirakl tiene un modelo de tienda llamado `ONE_CREDITOR` [1]. Es una forma de
facturación del operador, no el número de acreedor de gobierno de proveedores. No conviene mezclarlos
en conversaciones con Sistemas.

**Caso Alsea:** la plataforma lo soporta (un usuario con acceso a varias tiendas [1]). Lo que no está
claro es la interfaz. Best Buy pide cerrar sesión y volver a entrar para elegir otra tienda o perfil
[3], y Akeneo indica que cada cuenta de seller (shopID) se autentica por separado [15, tercero,
buscador]. Es decir, puede que la interfaz de Mirakl obligue a elegir una tienda a la vez.
**Si Alsea necesita ver todas sus razones sociales juntas, probablemente tenga que resolverlo tu
portal de afiliación, no Mirakl.**

---

## 4. Qué cubre Mirakl de cada etapa del flujo de Totalplay

| Etapa (diagrama H5.1-FL-002) | Mirakl | Te toca diseñar |
|---|---|---|
| 1. Registro (pasos 1–15) | Formulario, contraseña, términos, estado "pendiente de aprobación" | Token, duplicados, datos mínimos, varios RFC por usuario |
| 2. Documentos (pasos 16–40) | Tipos de documento y carga por tienda, campos a medida, motivo de rechazo en KYC | Validación por documento, ciclo de corrección de Mesa de control, persona física vs moral, sucursales |
| 3. Contrato (pasos 41–54) | Nada | Contrato, firmas, gobierno de proveedores, número de acreedor |
| 4. Alta y catálogo (pasos 55–66) | Sí: catálogo, ofertas y un asistente para mapear productos [16, marketing, buscador] | Fuera de tu alcance |

---

## 5. Qué significa para tu flujo (para que decidas)

1. **Usuario primero, luego razones sociales.** La plataforma lo permite [1]. Tu flujo puede crear el
   usuario al inicio y que después agregue uno o varios RFC, cada uno con su propio proceso y estado.
2. **"Creado sin acceso" ya existe en Mirakl** (`PENDING_APPROVAL`). Pregunta clave para Sistemas: en
   Mirakl el usuario va ligado a una tienda por defecto [1], así que **¿qué crean hoy en el primer
   registro: un usuario suelto o una tienda pendiente?** Si es una tienda, ya hay un RFC implícito, y
   eso choca con un usuario que todavía no ha dado ningún RFC.
3. **Datos por momento.** Lo mínimo para crear al usuario (nombre, correo, contraseña) al inicio. Los
   datos de la tienda (razón social, RFC, contacto, banco) cuando el seller agrega cada RFC.
4. **Estados.** Mirakl ya distingue "pendiente de aprobación", "perfil incompleto" y "KYC con motivo de
   rechazo". Sirven de base para unificar los dos juegos de estados de Odilia.
5. **Catálogo fuera de la afiliación.** Mirakl tiene su propio onboarding de catálogo [2, 16]: es un
   argumento para quitarlo del flujo, como pide Iván.
6. **Correos.** Mirakl manda sus propios correos (confirmación para crear contraseña, bienvenida)
   [3, 4]. Hay que saber cuáles tiene activos Totalplay antes de rediseñar los tres de Odilia. El
   correo de "contraseña temporal que caduca en 3 días" podría ser uno de ellos (no verificado).
7. **Usar o no el onboarding nativo.** Tres caminos, según lo que tenga contratado Totalplay:
   - **Portal propio + Mirakl al final** (lo que construye Sistemas hoy). Control total; más
     desarrollo.
   - **Registro y aprobación nativos de Mirakl + portal propio para contrato y acreedor.** Menos
     desarrollo; depende de la configuración disponible.
   - **Mirakl Connect.** Poco adecuado: está pensado para sellers multimarketplace, no para comercios
     locales con contrato propio.

---

## 6. Lo que no pude verificar

- La ayuda oficial de Mirakl (configuración del onboarding, formularios, correos): pide acceso de
  cliente.
- La API pública no incluye el endpoint de creación de tiendas (S20) ni los valores del estado KYC.
- Si un usuario puede existir en Mirakl sin ninguna tienda.
- Si la interfaz de Mirakl deja ver varias tiendas sin cambiar de sesión.
- Cómo se modelan las sucursales.
- Si Mirakl Payout funciona en México.

## 7. Qué pedir

**A Sistemas u Odilia:**
- Acceso a la documentación de Mirakl de Totalplay (help.mirakl.com) o a la cuenta de operador.
- Qué módulos tiene contratados Totalplay (onboarding, KYC, Payout, Connect).
- Qué crean en Mirakl en el primer registro y en qué estado queda.
- El Excel de campos obligatorios de Mirakl (Odilia).
- Qué correos de Mirakl están activos.
- Cómo modelan sucursales y la "creación de tiendas en picker" (paso 60 del diagrama).

**A Cristina (checkpoint de las 5 pm):**
- ¿Confirma usuario → varios RFC (una tienda de Mirakl por RFC) → sucursales?
- El "comercio" que abarca varios RFC (La Universal), ¿necesita existir como entidad o basta con el
  nombre comercial?
- ¿Alsea necesita ver todas sus razones sociales a la vez, o le basta con elegir una al entrar?

---

## Fuentes (consultadas el 2026-10-27)

1. Mirakl, API de seller (especificación OpenAPI, versión "latest-release"): campos de la tienda (A01), `shop_id`, `suspension_type`, `kyc`, `pro_details`. **Oficial, leído.** https://developer.mirakl.com/content/product/mmp/rest/seller/openapi3 · archivo: https://developer.mirakl.com/specs/content/product/mmp/rest/seller/openapi3-download.json?download
2. Mirakl, página de Mirakl Marketplace Platform. **Marketing, leído.** https://www.mirakl.com/products/mirakl-marketplace-platform
3. Best Buy Marketplace, "Creating your Mirakl store". **Operador, leído.** https://partners.bestbuy.com/-/seller-hub/set-up-your-store/store-setup/creating-mirakl-store
4. MediaMarktSaturn Marketplace, "Registration". **Operador, buscador** (la página devolvió 403). https://sell.mediamarktsaturn.com/en-DE/registration-and-shop-setup/1-registration
5. Mirakl, API de operador (especificación OpenAPI): AF01, DO01, S30, S31, S33, RO02. **Oficial, leído.** https://developer.mirakl.com/content/product/mmp/rest/operator/openapi3 · archivo: https://developer.mirakl.com/specs/content/product/mmp/rest/operator/openapi3-download.json?download
6. Mirakl, API de operador, sección Stores (documentos de tienda, S32). **Oficial, leído.** https://developer.mirakl.com/content/product/mmp/rest/operator/openapi3/stores
7. 1Kosmos, integración con Mirakl. **Tercero, leído.** https://www.1kosmos.com/platform/resources/integrations/mirakl
8. Stripe, conector de Mirakl, "Onboarding sellers". **Tercero, buscador.** https://docs.stripe.com/use-stripe-apps/mirakl/onboarding-sellers
9. Adyen, plugin de Mirakl, "Onboard sellers". **Tercero, buscador.** https://docs.adyen.com/plugins/mirakl/onboard-sellers
10. Mollie, "Mirakl: Seller KYC". **Tercero, buscador.** https://docs.mollie.com/docs/mirakl-seller-kyc
11. Mirakl, "FastTrack Onboarding From Mirakl Connect". **Marketing, leído.** https://www.mirakl.com/blogs/marketplace/fast-track-onboarding-mirakl-connect-scale-your-multi-marketplace-business/
12. Mirakl, página de Mirakl Payout. **Marketing, buscador.** https://www.mirakl.com/products/payout/
13. Mirakl, guía de desarrollador de Mirakl Connect, "Stores". **Oficial, leído.** https://developer.mirakl.com/content/product/connect-channel-platform/developer-guide/stores
14. Conrad Marketplace, "Benutzerverwaltung und Benachrichtigungen". **Operador, buscador.** https://platform.conrad.de/en/seller/invoice-from-conrad-one-creditor-model/start/benutzerverwaltung-und-benachrichtigungen.html
15. Akeneo, "Mirakl-based channel guide". **Tercero, buscador.** https://help.akeneo.com/akeneo-activation-retailers-and-marketplaces-specific-requirements/mirakl-based-channel-guide
16. Mirakl, página para sellers del ecosistema. **Marketing, buscador** (la página devolvió 404 al abrirla). https://mirakl.com/sellers
