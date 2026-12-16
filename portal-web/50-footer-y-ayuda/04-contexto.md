# 04 · Contexto del footer

Recoge lo que ya se acordó sobre el footer en las sesiones del portal, lo que exige la ley y los
frentes del proyecto con los que se cruza. Cada dato lleva su fuente.

---

## Cómo se trabaja en el portal

- **Equipo y responsabilidades:** el equipo de diseño (Iván López, que no participa desde el 3 nov,
  con Beto, Jessica y Alan) audita el portal publicado. TI lo construyó con IA tomando Amazon como
  modelo, y prueba los bugs funcionales.
- **Fichas:** cada mejora se documenta como ficha en Notion (base «Recomendaciones Diseño») y sigue
  este flujo: *Para revisión UX* → *Para priorización* → *Lista para desarrollo* → Jira. Odilia pasa
  las fichas a Jira.
- **Prioridades:** dirección (Anabel) prioriza en la revisión diaria de las 5 pm.
- **Quién decide:** Alex (Alejandro Serrano, producto Totalplay) decide qué se le pide a TI. TI no
  tiene acceso a Notion, así que se le entrega por Figma o por Jira.
- **Detalle:** [docs/roadmap.md](../../docs/roadmap.md), sección "Foco actual".

---

## Lo que ya se acordó sobre el footer

| Fecha | Qué se dijo o decidió | Quién | Fuente |
|---|---|---|---|
| 13 oct | Todos los enlaces del footer tienen destino, pero nadie ha revisado su contenido | Equipo | `fuentes/transcripciones/Avances y Prioridades Célula Transcript.txt` |
| 14 oct | Nombres inconsistentes: el buscador dice «tpmarketplace» y el footer «Explora Shop» | Alan | `fuentes/transcripciones/2026-10-14_check-point-mejoras-web.txt` |
| 20 oct | El footer se hace en **versión clara**, con la nueva estructura y los botones de descarga ya normalizados. Lo lleva Jessica | Iván | `fuentes/transcripciones/2026-10-20_tp-design-daily.txt` |
| 22 oct | Los copies deben hablar de **pago seguro, entrega confiable** y de que encuentras todo lo que buscas. Cristina los revisa. A Anabel no le gustaron los copies de entonces | Anabel | `fuentes/transcripciones/Revisión Avance Portal Web Público Transcript 22:oct:26.txt` |
| 22 oct | **Redes sociales:** todavía no se ponen. Instagram entrará cuando esté lista la cuenta; mientras, no se deja el espacio vacío | Anabel y equipo | Misma sesión |
| 23 oct | Se aprueban los copies de Cristina, con la opción de caja gris y el **teléfono arriba con «Llámanos»** | Equipo | `fuentes/transcripciones/Diseño y normalización de componentes Transcript.txt` |
| 26 oct | Jessica da por **cerrado el footer**, incluida la versión tablet | Jessica | `fuentes/transcripciones/Planeación semanal Transcript 26:10:26.txt` |
| 29 oct | Cambió la estructura del header y del footer, pero **los enlaces siguen siendo los mismos** | Equipo | `fuentes/transcripciones/Revisión Avance Portal Web Público Transcript 29:10:26.txt` |
| 29 oct | **«Vende con nosotros» en el footer es obligatorio**. La nueva landing de sellers sustituye a la de Totalplay Restaurantes | Cristina | Misma sesión |
| 3 nov | Diseño hace la página de términos y aviso de privacidad **de sellers**. El contenido lo dan Odilia y Comercial, porque el actual solo cubre restaurantes | Alex, Odilia | `fuentes/transcripciones/Revisión Avance Portal Web Público Transcript3:11:26.txt` |

**Qué falta:**
- El enlace al Figma del footer que cerró Jessica.
- La lista de copies aprobada por Cristina.

---

## Lo que exige la ley sobre el footer

Esta tabla es la lectura de la referencia legal de la skill `experto-marketplace` (§ 9 y tabla de
cruces, `.claude/skills/experto-marketplace/references/legal-mexico.md`). Hay que validarla con
Jurídico.

| Requisito | Norma | Toca en el footer |
|---|---|---|
| Dar antes de la compra un domicilio físico, teléfonos y medios para reclamar | LFPC art. 76 Bis, fr. III | Contacto |
| Identidad del proveedor: nombre comercial, razón social, domicilio en México, RFC, teléfono y correo | NMX-COE 5.2.1 | Contacto, barra legal |
| Informar las medidas de seguridad antes de la transacción | LFPC art. 76 Bis, fr. II | Franja de «pago seguro» |
| Revocación en 5 días hábiles desde la entrega | LFPC art. 56; NMX 5.2.1.4 | Cambios y Devoluciones, Preguntas frecuentes |
| Reclamaciones y devoluciones por medios similares a los de la venta | LFPC art. 53, fr. II | Servicio al cliente |
| Devoluciones, reembolsos y cómo obtener o corregir el CFDI | NMX 5.2.1 | Cambios y Devoluciones, Facturación |
| Reclamaciones con horarios y plazos | NMX 5.2.1 | Contacto, Servicio al cliente |
| Términos, contacto y ayuda | LFPC arts. 76 Bis III, 85 y 90; NMX 4.4, 5.2.1 y 10 | Barra legal, Servicio al cliente |

---

## Cruces con otros frentes

- **Sellers** ([docs/sellers.md](../../docs/sellers.md)):
  - «Vende con nosotros» debe llevar a la landing de sellers.
  - Los integradores y las comisiones de «Soluciones para Negocios» deben coincidir con el alta.
  - Los términos de sellers son una página aparte.
- **Login y Mi cuenta:** están diferidos. El footer comparte el problema de la ayuda que solo vive en
  la app.
- **Checkout:** las políticas del footer (pago, envíos, devoluciones) son las mismas que el checkout
  debería mostrar, así que hace falta una fuente única.
- **App Totalplay:** el footer promociona la app de servicios, pero el soporte de pedidos está en la
  «App Totalplay Tiendas». Hay que aclarar con negocio cuál es la app del Shop.
