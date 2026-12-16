# Preguntas para Rafa — viabilidad técnica para Web

Sesión técnica sobre los 24 ítems del backlog (Fase 1 de Usuario, Invitar usuarios y Perfilamiento) y
el diagrama deseado de Marketplace (`2026-09-07_log-in-marketplace-web_v2-pre-revisado-ilg.pdf`).
Objetivo: saber qué es viable para **web**, qué depende de otros sistemas y cuánto pesa.

**Cómo registrar cada respuesta** (columna "Técnicamente viable?" del FigJam):
**Sí** · **Con dependencia** (anotar cuál) · **No** · **Por validar**. El esfuerzo lo pone Rafa; aquí no hay
valores pre-llenados.

Glosario mínimo: **CIAM** = sistema de identidad de clientes (hoy no existe). **BFF** = capa entre el front
y los servicios (hoy no existe). **Passkeys** = entrar con huella, cara o PIN del dispositivo. **OTP** = código
de un solo uso, por SMS.

---

## 0. Preguntas de base (abrir con estas)

1. ¿CIAM y BFF son prerrequisito real para Web Commerce, o Shop puede consumir servicios que ya existen?
2. ¿Qué servicios hay hoy y con qué disponibilidad: contratos por teléfono, crédito (Préstamo Totalplay),
   notificaciones push/SMS, envío de correo?
3. ¿El stack del storefront ya está decidido (Storefront Next o stack propio en AWS)? Condiciona todo lo demás.
4. ¿Cómo mide el equipo "chico, mediano, grande" para estimar?

## 1. Autenticación y registro

| ID | Pregunta técnica |
|---|---|
| **USR-FR-05** | La app pide registro solo con OTP, y el diagrama de Marketplace usa teléfono + OTP + contraseña. Web Commerce tiene Passkeys como principal. ¿Qué es viable en web hoy? ¿Passkeys necesita CIAM? |
| Diagrama | ¿Cómo se haría la recuperación de contraseña (la nota roja del diagrama)? ¿Sin depender solo de OTP? |
| **USR-NR-04** | ¿Cuántas sesiones activas por usuario y en distintos dispositivos? Está pendiente de Totalplay. ¿Quién lo controla, CIAM o el backend actual? |
| **USR-NR-05** | ¿Cómo se valida y se guarda un "dispositivo principal"? ¿Qué servicio lo soporta? |
| **USR-FR-04**, **USR-NR-02** | Aviso de privacidad y campo "cómo quieres que te llamemos": ¿dónde se guardan y quién consume el dato? |

## 2. Vinculación de contratos

| ID | Pregunta técnica |
|---|---|
| **USR-FR-06** | Vincular automáticamente con match al 100%: ¿qué servicio y qué datos hacen el match (nombre, correo, teléfono)? ¿Qué devuelve si no coincide? |
| **USR-NR-01** | Reglas por nivel de match: ¿el servicio devuelve un porcentaje o solo coincide o no? ¿Se puede en web, donde no hay Face ID? |
| **USR-FR-07** | Vincular varios contratos a la vez: ¿lo soporta el servicio de contratos? ¿Qué pasa si falla uno? El diagrama hoy vincula uno por vez. |
| **USR-FR-08** | Con varios contratos, ¿cómo se define y se guarda la cuenta activa en la sesión? |
| **USR-FR-14** | Face ID al vincular: ¿existe un equivalente en web? ¿Se hace pasando por la app (QR o push)? |
| **USR-FR-15**, **USR-FR-13** | Reglas de edición de datos y CURP: ¿qué campos bloquea el sistema de origen? ¿Hay validación de CURP (RENAPO u otro)? |

## 3. Reglas por tipo de usuario

| ID | Pregunta técnica |
|---|---|
| **USR-FR-01** | Préstamo solo para clientes Telco: ¿cómo sabe la web, antes de mostrar el método de pago, que el usuario es Telco y elegible? ¿Cuánto tarda esa consulta? |
| **USR-FR-10**, **USR-FR-11** | Contenido y portabilidad según plan Telco: ¿qué dato del contrato indica el plan y el tipo de usuario? |
| **USR-FR-02** | Paquetes en el Home para explorador: ¿vienen del catálogo de la tienda o de un servicio distinto? |

## 4. Invitados y perfilamiento

| ID | Pregunta técnica |
|---|---|
| **INV-FR-03** | Canal de invitación (correo o SMS): ¿hay servicio de envío de SMS y correo listo? ¿Costo por mensaje? |
| **INV-FR-04**, **INV-FR-05** | Límite de 5 invitados e invitado recurrente: ¿dónde vive la relación titular–invitado y se puede consultar desde web? |
| **PRF-FR-01** | Proceso de Addressable (preguntas para perfilar): ¿ya lo compartieron? ¿Se puede reutilizar en web? |
| **USR-NR-03** | Validación de cobertura al cambiar de domicilio: ¿hay un servicio de cobertura? ¿Se reutiliza el del flujo de agendar técnico? |

## 5. Del diagrama de Marketplace, lo que pesa en viabilidad web

1. **Autorización del pago:** compras mayores a $2,500 con reconocimiento facial en la app, y menores con
   OTP. ¿Es viable? ¿Cómo se sincroniza el resultado de la app con el checkout web, sin perderlo ni duplicar
   el cargo? (Idempotencia.)
2. **Métodos de pago:** Mercado Pago, PayPal, Préstamo BAZ, tarjeta y Préstamo Totalplay. ¿Cuáles tienen
   integración hoy? ¿Qué pasarela?
3. **Préstamo Totalplay sin línea activa:** manda a onboarding en la app. ¿Cómo vuelve el usuario al checkout
   web después?
4. **Antifraude:** el diagrama nombra 3DS y Signifyd. ¿Ya están contratados e integrados?
5. **Multicaptura multi-seller:** el diagrama no la muestra. ¿Cómo se cobraría un carrito con varios sellers?
6. **Geolocalización al inicio y tiendas multistore (express y delivery):** ¿hay servicio de cobertura por
   código postal o radio de 4 km?

---

## Lo que sale de esta sesión

- Columna "Técnicamente viable?" rellena para los 24 ítems.
- Lista de dependencias (CIAM, BFF, servicios) con responsable.
- Esfuerzo por ítem según el criterio de Rafa.
- Decisiones técnicas que necesitan a Alejandro (por ejemplo Passkeys frente a OTP + contraseña).
