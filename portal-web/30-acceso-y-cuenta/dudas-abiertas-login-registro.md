# **Dudas abiertas – Login y registro web y super app**

## **Para qué es este documento**

Este documento junta las dudas que necesitamos resolver para poder retomarlos sin diseñar a ciegas.  
Cada pregunta trae un *contexto* corto para entender a qué se refiere y una sugerencia de *quién puede responderla, de acuerdo a nuestro entendimiento*. Todo lo descrito es lo observado o dicho por el equipo, no una decisión tomada.

## **Flujos de referencia (Figma)**

> * [Propuesta web de login y registro – desktop (con prototipo)](https://www.figma.com/design/C3CXTEKITTvZQWXsqnwSg9/marketplace-UX-UI-refinement?node-id=380-15887)  
> * [Propuesta web de login y registro – móvil](https://www.figma.com/design/C3CXTEKITTvZQWXsqnwSg9/marketplace-UX-UI-refinement?node-id=380-15632)  
> * [Flujo base de la app (página Base-flow)](https://www.figma.com/design/5OjCjUutYclXyc7PZ5DZKn/tp-web-sprint-04?node-id=73-6921)

> 

# **Preguntas de fondo**

**1\. ¿Quién es el responsable de definir los requerimientos de cada flujo (login, registro, vinculación, checkout)?**  
*Contexto:* Diseño no define reglas de negocio ni procesos; necesita que alguien las entregue ya validadas. Se mencionó acercarse a ciertas personas, pero no quedó claro quién responde por cada flujo.  
*Quién puede responder:* Liderazgo de producto.

**2\. ¿Diseñamos adaptándonos a lo que Sistemas ya tiene, o proponemos el flujo ideal para que Sistemas se adapte?**  
*Contexto:* El flujo de la app ya está diseñado completo, pero tampoco ha sido validado por Sistemas. Necesitamos saber desde dónde partir para no rehacer el trabajo.  
*Quién puede responder:* Liderazgo de producto y Sistemas.

# **Parte A – Web: login y registro**

## **Autenticación**

**1\. ¿Cuál es el orden correcto de los pasos de acceso: código (OTP) y luego contraseña, contraseña y luego código, o solo código? ¿Por qué se implementó así?**  
*Contexto:* Hoy la web pide teléfono, luego código por OTP (entre estos se selecciona un contrato) y después contraseña.   
*Quién puede responder:* Sistemas y Seguridad de Información.

Se validó con sistemas el punto y lo que se comentó es que se adaptaron a lo que actualmente está en la app y cumpliendo con requerimientos de DSI, sin embargo, están construyendo un nuevo flujo para adaptarlo al requerimiento de auth 0\.

Comentan que el flujo que se defina para web aplicará para la super app, en este entendido, se seguririó que de nuestro lado se diseñe el flujo pensando en como debe funcionar en app y web partiendo que se tiene definido ya un flujo en super app. Una vez que se tenga este diseño se validará en conjunto con DSI para su aprobación.

Por lo tanto, les compartiremos el flujo que tenemos en web, encontrar  la mejor experiencia basado en la definición de la super app. Una vez que se tenga la propuesta generamos una sesión con DSI y Sistemas para la aprobación y solicitud de la mejora.

**2\. ¿La contraseña de la web es la misma que la de la app? ¿Debe validarse contra la existente?**  
*Contexto:* En pruebas internas, a una persona que ya tenía cuenta en la app la web le dejó crear una contraseña distinta sin marcar error; en otra prueba sí marcó error por no coincidir con la de la app. No queda claro si la web está creando una cuenta nueva ligada a la existente.  
*Quién puede responder:* Sistemas.

Se verificó con Sistemas y si debe ser la misma contraseña. 

**3\. ¿El acceso será solo con OTP más contraseña, o se incorporan passkeys / biometría?**  
*Contexto:* Seguridad de Información pidió no depender únicamente del OTP (en el rediseño de hibrids) para iniciar sesión por riesgo de fraude. El flujo web actual usa teléfono, OTP y contraseña, y la estrategia del ecosistema contempla passkeys.  
*Quién puede responder:* Seguridad de Información y Sistemas.

Se tiene la propuesta auth 0

**4\. ¿Cómo se recupera la contraseña en la web?**  
*Contexto:* En la app existe la recuperación (enlace al correo); en la web no está definida. Diseñamos una propuesta (“Olvidé mi contraseña” y crear una nueva), pero depende de las respuestas a 1, 2 y 3 y no debería apoyarse solo en el OTP.  
*Quién puede responder:* Seguridad de Información y Sistemas.

Hacer la propuesta y en conjunto se validará con DSI 

## **Cuentas y vinculación**

**5\. ¿La selección de cuenta o servicio se pide solo la primera vez y después queda como predeterminada? ¿Dónde se cambia?**  
*Contexto:* Después del código, la persona elige qué contrato/cuenta usar; un usuario puede tener varios . Hoy se le pide cada vez que entra. En la super app se asociaba una sola vez y quedaba guardada.   
Negocio indicó que debe confirmarse al menos la primera vez porque eso activa la opción de pago a crédito. Propusimos una casilla “Usar esta cuenta como predeterminada” y cambiarla desde Mi cuenta.  
*Quién puede responder:* Producto, Negocio y Sistemas.

Manejar la propuesta indicada.  
**5.1 ¿Cuál podría ser el tope de cuentas que podría tener una persona?**  
**[odilia.gomezv@gmail.com](mailto:odilia.gomezv@gmail.com)**

**6\. ¿Podemos mostrar en la lista de cuentas si tiene crédito y si su dirección está validada para entrega? ¿De qué servicio sale ese dato?**  
*Contexto:* Para que la persona elija bien, propusimos indicar en cada cuenta “Con crédito” y “Dirección validada” (aún no diseñada pantalla). Necesitamos saber si el sistema devuelve esos datos al listar las cuentas y qué significa exactamente cada uno.  
*Quién puede responder:* Sistemas y Negocio.

Si los devuelve, actualmente se puede ver en la app el disponible del crédito.

**7\. ¿Qué validación convierte una dirección de servicio Telco en una dirección de entrega? ¿Es obligatoria y cuántas veces se pide?**  
*Contexto:* La dirección del servicio Telco no siempre es donde se entrega una compra. Diseñamos un paso opcional (“Confirma tu dirección de entrega”, con “Más tarde”). En una prueba de compra como usuario nuevo, la dirección se pidió en varios momentos del flujo.  
*Quién puede responder:* Negocio y Sistemas.

Cuando el cliente Telco entra por primera vez a marketplace puede navegar y al entrar a checkout se pide confirmar y validar la dirección, en este momento se guarda como dirección de marketplace. En las siguientes compras ya no debe validarse la dirección dado que ya se encuentra guardada.

**8\. Al registrarse con un teléfono sin contrato, el sistema crea una cuenta Telco con un nombre de prueba. ¿Es un error o una regla?**  
*Contexto:* En una prueba interna de registro desde cero apareció la pantalla “Dirección de instalación” con un número de cuenta, aunque la persona no tenía contrato. Ya se reportó como incidencia. Necesitamos saber qué debe pasar en ese caso.  
*Quién puede responder:* Sistemas.  
![][image1]img referencia

Se validó con sistemas y para efectos de Back es necesario crear una cuenta con la misma estructura que los clientes TELCO, validar si a nivel experiencia es necesario ocultarlo o no , ya que cuando el cliente hace la compra es el número de cuenta con el que daremos seguimiento en Mirakl y en Diferentes plataformas.

No debería llamarse Dirección de Instalación ya que no es cuenta Telco, validar la mejor experiencia para no confundir al cliente.

**9\. ¿Cómo se detecta a una persona que ya está registrada, y cómo se evita vincularle el contrato equivocado?**  
*Contexto:* Según lo reportado, en la beta web el registro dejó continuar a un usuario existente en lugar de llevarlo a iniciar sesión, y en un caso vinculó el contrato de otra persona. Se desconoce la causa.  
*Quién puede responder:* Sistemas y Negocio.

Se validó con Sistema al parecer sucedio en las primeras liberaciones y ya corrigieron estos errores sin embargo, van a desvincular la cuenta en Back y validar que ya no suceda.

## **Contexto del flujo**

**10\. ¿El inicio de sesión se pide solo al llegar al checkout?**  
*Contexto:* El flujo acordado con negocio es no pedir sesión hasta el checkout. En la web actual, a quienes ya son clientes Total Play se les pide antes de eso.  
*Quién puede responder:* Negocio y Sistemas.

El requerimiento se mantiene, habrá que preparar el diseño y hacer la solictud de mejora.

**11\. ¿Qué datos mínimos se piden al registrarse una persona nueva? ¿Se envía un correo de confirmación o bienvenida? (en super app)**  
*Contexto:* La propuesta pide nombre, apellidos y correo, con el segundo apellido opcional. Otros datos (fecha de nacimiento, género) se pedirían después, de forma progresiva. Falta confirmar si eso es suficiente y si el sistema de correos enviará un mensaje al crear la cuenta.  
*Quién puede responder:* Negocio y Producto.

Se puede hacer la mejora con la propuesta de diseño y experiencia progresiva para causar menos fricción.   
**11.1 ¿El segundo apellido el sistema no lo necesitará para registros subsecuentes?**

Se valida con sistemas, sin embargo no todas las personas tienen apellido materno.

**12\. ¿Se separará el espacio de cuenta de la tienda (inicio de sesión, direcciones, servicios, pedidos)? ¿Qué pertenece a cada uno?**  
*Contexto:* Se planteó separar la experiencia de compra de la gestión de la cuenta, como Gmail y Google Account. El equipo en la última sesión coincidió en que administrar la cuenta Telco no debería hacerse dentro de la tienda, pero que la selección de cuenta se queda en el flujo por el crédito.  
*Quién puede responder:* Negocio, Producto y Sistemas.  
No entiendo el punto de gmail y google account. Pero la administración de la cuenta se podría validar con Anabel.. Válido con Rafa si puede tocar este punto con ella

**13\. ¿Por qué el carrito no se conservó tras el registro en la segunda prueba?**  
*Contexto:* En una prueba de compra como usuario nuevo, el carrito se retuvo la primera vez pero no la segunda; hubo que volver a buscar el producto. Además, en esas pruebas no fue posible completar el pago.  
*Quién puede responder:* Sistemas.

Levantar el issue en Notion con pantallas para levantar incidencia.

# **Parte B – Super App: flujo base y propuesto**

**1\. ¿El identificador del usuario es el teléfono o el correo? ¿Cómo entra quien cambió de teléfono?**  
*Contexto:* El diseño de la super app se basa en el teléfono; ¿la web en algún momento podría usar el correo?. Esto podría cambiar el flujo completo de registro y la vinculación de contratos para quien ya no tiene el número registrado.  
*Quién puede responder:* Técnica y Negocio.

Si el teléfono es llave. No se tiene considerado usar el correo.  
   
**2\. ¿Actualmente existe el sistema de identidad de cliente, con qué proveedor y con qué alcance?**  
*Contexto:* Hoy  existe o está “en definición”. Condiciona el login, la vinculación de contratos y las sesiones, así que varias decisiones de diseño podrían depender de él.  
*Quién puede responder:* Técnico.

Sií, Caralundi. Las validaciones dependen del flujo pero se hace prueba de vida, validación de identificación oficial vs diferentes sistemas como RENAPO, validaciones PLD, Círculo de crédito

**3\. ¿Cómo  llaman internamente la cuenta Totalplay y la cuenta digital?**  
*Contexto:* La cuenta Totalplay (ligada al titular) y la cuenta digital (identidad individual, sea o no cliente) se confunden en el onboarding. No hay nombres finales ni se sabe a dónde transita la persona después.  
*Quién puede responder:* Negocio y Producto.  
*\*\*estamos trabajando para recomendar algún concepto que centralice el naming, pero internamente podría haber un avance de esto, podría ayudarnos a alinearnos a eso o seguir con la propuesta*

Si se tiene definido igual a la super app:   
Usuario Explorador: Que no se ha registrado.   
Usuario Registrado: Usuario sin contrato telco ya registrado.   
Usuario Telco: Cliente con contrato telco. 

**4\. ¿Cuál es el orden de pasos oficial del registro y el login?**  
*Contexto:* La app va código, datos, legales y contraseña opcional; la web tiene dos versiones distintas en los diagramas de Marketplace (código, datos y contraseña, o contraseña, datos y código). En el login, una versión pide contraseña y luego código, y otra al revés. Falta fijar uno solo.  
*Quién puede responder:* Negocio y Seguridad de Información.

Hacer la propuesta con la mejor experiencia y homologada a la super app y en conjunto validarla con sistemas y DSI

# **Actualización del 7 dic 2026**

*Fuentes:* la sesión «Dudas | Reglas de negocio» con Cristina Taboada
(`fuentes/transcripciones/2026-12-07_dudas-reglas-de-negocio.txt`) y la sesión con Diego Díaz
(`fuentes/transcripciones/2026-12-07_solicitud-de-data-login-marketplace-tp.txt`). Es lo dicho en
sesión, no decisiones cerradas.

* **Acceso (A1, A3 y B4).** Cristina prefiere quedarse con teléfono y OTP, como se planteó al
  principio. Tensión: Seguridad de la Información pidió no depender solo del OTP (contexto de A3), y
  Sistemas trabaja en un flujo nuevo con Auth0 (respuesta de A1).
* **Datos del registro (A11 y B1).** Sobre pedir teléfono y correo, Cristina respondió «ustedes
  propongan». La respuesta de B1 dice que el teléfono es la llave y que no se contempla el correo.
* **Cuándo pedir el registro (A10).** No al agregar al carrito: hay que esperar a que haya intención
  real de compra.
* **Préstamo Totalplay (A5 y A6).** Reglas que dio Cristina:
  * Es solo por invitación, para clientes Telco con al menos 6 meses. El monto preaprobado va de
    2,000 a 40,000 pesos, con excepciones.
  * Se activa en la app, con INE y reconocimiento facial.
  * Un pago con préstamo de más de 2,000 pesos se aprueba con la cara.
  * En la sesión, la web dejó a Cristina comprar con préstamo sin pedir biometría, y ella lo calificó
    de error.
  * El dueño del tema es Roberto, no Cristina (daily del 7 dic).
* **Medición.** Según Diego Díaz, la web no mide login ni registro: Google Analytics solo mide la
  conversión. No hay datos de dónde abandona la gente.

[image1]: <data:image/png;base64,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>