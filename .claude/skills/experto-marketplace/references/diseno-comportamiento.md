# Diseño de comportamiento con límites éticos — marketplace en México

Archivo de referencia de la skill "experto en marketplace (e-commerce) en México". Corte: 14-oct-2026.
Marcas: `[V]` verificado en fuente primaria · `[S]` secundaria o resumen de terceros · `[B]` cita
bibliográfica clásica, no consultada en línea en esta sesión · `[NV]` no verificado.

**Para qué sirve:** explicar *por qué* un cambio de diseño debería mover una métrica, sin cruzar la
línea hacia la manipulación. Toda palanca de este archivo debe pasar la prueba ética de la sección 5.

---

## 1. Modelo de comportamiento de Fogg (B = MAP)

- **Idea central:** una conducta ocurre cuando coinciden en el mismo momento **motivación**,
  **habilidad** y un **prompt** (disparador). Si la conducta no ocurre, falta al menos uno de los
  tres `[V]` (F1).
- **Prompts:** también llamados cue, trigger o llamada a la acción. Fogg distingue tres tipos:
  *facilitador*, *señal* y *chispa*, y el tipo correcto depende de cuánta motivación y habilidad tiene
  la persona en ese momento `[V]` (F2). En el artículo de 2009: el facilitador sirve a quien quiere
  pero le cuesta (hace fácil la acción), la chispa a quien puede pero no está motivado, y la señal a
  quien ya tiene ambas cosas y solo necesita el recordatorio `[S]` (F3).
- **Habilidad = simplicidad.** La simplicidad depende del recurso más escaso de la persona en ese
  momento; el eslabón más débil manda. Formas de subir la habilidad: entrenar (la vía difícil), dar
  herramientas o hacer la conducta más pequeña (la recomendada) `[V]` (F4). Los seis factores del
  artículo de 2009: tiempo, dinero, esfuerzo físico, esfuerzo mental, desviación de la norma social y
  falta de rutina `[S]` (F3).
- **Uso para diagnóstico:** cuando una conducta no ocurre, revisar primero si hubo prompt en el
  momento correcto, luego qué la hace difícil, y solo al final la motivación. Subir la motivación es lo
  más caro y lo menos duradero (lectura del modelo; resúmenes secundarios lo plantean igual `[S]`).

**Aplicación a Totalplay**

| Conducta objetivo | Motivación | Habilidad (qué simplificar) | Prompt (cuándo y dónde) |
|-------------------|------------|-----------------------------|-------------------------|
| Primera compra de un no cliente en Buen Fin | Oferta real de campaña | Navegar y ver el total sin cuenta; envío visible | Landing de campaña con la oferta del anuncio |
| Completar registro con teléfono + código | Beneficio claro: seguimiento, ver si puede pagar con Préstamo | Un campo; autocompletar el código del SMS; reenvío visible | En el checkout, no al entrar al sitio |
| Pagar con Préstamo Totalplay | Comprar sin tarjeta, a plazos | Elegibilidad visible antes de pagar; autorización biométrica en un paso | En la ficha y en el pago, solo para cliente identificado y elegible |
| Recompra | Puntos T-Premia, reposición | "Comprar de nuevo" desde el historial | Correo o push de reposición, con consentimiento |

---

## 2. Modelo Hook (Nir Eyal) — marco de retención, con cautela

- **Fuente:** Nir Eyal con Ryan Hoover, *Hooked: How to Build Habit-Forming Products*, Portfolio /
  Penguin, 2014 `[B]`.
- **Las cuatro fases:** (1) **disparador**, externo (notificación, correo) o interno (una emoción o
  necesidad que se asocia al producto); (2) **acción**, la conducta más simple a cambio de una
  recompensa; (3) **recompensa variable** (de tribu, de caza o de uno mismo); (4) **inversión**: algo
  que el usuario aporta y que mejora el producto la siguiente vez (datos, listas, historial).
- **Cómo aplica a un marketplace:** comprar no es diario, así que el hábito realista es "cuando
  necesito algo, pienso primero en esta tienda". Disparador externo: aviso de entrega o de baja de
  precio de un artículo guardado (con consentimiento). Acción: abrir y ver. Recompensa de caza: ofertas
  que el usuario descubre. Inversión: lista de deseos, direcciones y métodos guardados. Dato: 28% de los
  compradores mexicanos guardó sus datos personales y 26% su información bancaria para futuras compras
  (AMVO 2026 `[V]`, M1).
- **Límite que el propio autor propone — "Manipulation Matrix":** dos preguntas: ¿lo usaría yo? y
  ¿mejora de forma material la vida del usuario? Sí/sí = *facilitador*; sí/no = *entretenedor*; no
  lo usaría pero cree que ayuda = *vendedor ambulante* (peddler); no/no = *dealer*. Eyal admite que,
  mal usado, el modelo es una receta de manipulación `[S]` (E1).
- **Regla para Totalplay:** no usar recompensas variables ni urgencia para empujar el uso del
  Préstamo. El crédito exige más cuidado que un producto: en mayo de 2026 se presentó en la Cámara de
  Diputados una iniciativa para prohibir diseños engañosos en servicios financieros (es iniciativa, no
  ley vigente) `[S]` (L5).

---

## 3. Sesgos y efectos con evidencia

| Efecto | Definición (1 línea) | Uso legítimo en marketplace | Versión a evitar | Fuente |
|--------|----------------------|-----------------------------|------------------|--------|
| Opción por defecto | La gente tiende a quedarse con lo que viene preseleccionado | Preseleccionar el envío más barato o la dirección guardada | Casillas premarcadas de seguro, garantía extendida, boletín o un servicio Totalplay adicional | Johnson y Goldstein, "Do Defaults Save Lives?", *Science* 302, 2003 `[S]` |
| Prueba social | Usamos lo que hacen otros como guía cuando dudamos | Reseñas de compra verificada; "más vendido" calculado con ventas reales; reputación del vendedor | Reseñas inventadas; "23 personas lo están viendo" sin dato real | Cialdini, *Influence* (1984) `[B]`; Goldstein, Cialdini y Griskevicius, *JCR* 35, 2008 (normas descriptivas en hoteles) `[S]` |
| Aversión a la pérdida | Una pérdida pesa más que una ganancia del mismo tamaño | Avisar que los puntos T-Premia vencen, si es cierto; mostrar el ahorro real | "Perderás tu descuento" cuando no es cierto; amenazas | Kahneman y Tversky, "Prospect Theory", *Econometrica* 47, 1979 `[B]` |
| Anclaje | El primer número que vemos sesga la estimación siguiente | Precio anterior real y comprobable; mensualidad mostrada **junto** al total y al costo del crédito | Inflar el precio "antes" justo antes de Hot Sale o Buen Fin; mostrar solo la mensualidad del préstamo | Tversky y Kahneman, *Science* 185, 1974 `[B]` |
| Fricción y esfuerzo | Cada paso o dato extra baja la probabilidad de la acción | Quitar fricción en lo que el usuario quiere (comprar, devolver); poner fricción buena donde protege (confirmar un préstamo) | *Sludge*: fricción para cancelar, darse de baja o devolver | Fogg 2009 `[S]`; Thaler, "Nudge, not sludge", *Science* 361, 2018 `[S]`; Baymard: 23.48 elementos de formulario vs. 12–14 posibles `[V]` |
| Progreso y gradiente de meta | El esfuerzo crece al acercarse a la meta; un avance inicial aumenta la finalización | Barra de pasos en el checkout; "te faltan 200 puntos" con progreso real; tarjeta de lealtad con avance inicial | Metas que se alejan; progreso ficticio que nunca se completa | Kivetz, Urminsky y Zheng, *JMR* 43, 2006 `[S]`; Nunes y Drèze, *JCR* 32, 2006: 34% vs. 19% de canje con avance inicial `[S]` |
| Reciprocidad | Tendemos a devolver lo que recibimos | Algo útil sin condición: guía de compra, envío gratis en la primera compra | "Regalo" que inscribe en una suscripción o pide datos con condiciones ocultas | Cialdini, *Influence* `[B]` |
| Escasez | Lo que parece escaso se valora más | Stock bajo real del vendedor; fin real de la campaña con su fecha oficial | Escasez o urgencia falsas; contadores que se reinician | Worchel, Lee y Adewole, *JPSP* 32, 1975 `[S]`; Comisión Europea 2023 `[S]` |
| Sobrecarga de elección | Demasiadas opciones pueden frenar la decisión | Filtros, comparador, recomendación explicable | Esconder la opción barata entre muchas | Scheibehenne, Greifeneder y Todd, *JCR* 37, 2010: el efecto promedio es cercano a cero y depende del contexto `[S]` |

**Contexto mexicano:** el comprador compara precios. 79% usa comparadores, 54% detecta variaciones de
precio antes de las campañas y 48% usa alertas de precio (AMVO 2026 `[V]`, M1). Anclajes inflados y
urgencias falsas tienen alta probabilidad de detectarse en Hot Sale y Buen Fin.

---

## 4. Patrones engañosos (dark patterns)

Las taxonomías y casos de esta sección son **referencias internacionales**. El marco mexicano va al
final; el análisis legal detallado corresponde a la investigación legal.

**Taxonomías:**
- **deceptive.design** (antes darkpatterns.org; sitio de Harry Brignull, quien acuñó el término
  "dark patterns" en 2010 `[B]`): 18 tipos, entre
  ellos sneaking, acción forzada, difícil de cancelar, preselección, obstrucción, suscripción oculta,
  costos ocultos, redacción engañosa, interferencia visual, prueba social falsa, urgencia falsa,
  insistencia (nagging), escasez falsa, anuncios disfrazados, confirmshaming e impedir la comparación
  `[V]` (D1).
- **OCDE (2022), "Dark commercial patterns"**, Digital Economy Papers No. 336, 26-oct-2022: prácticas
  que usan la arquitectura de elección digital para minar la autonomía o la decisión del consumidor.
  Categorías: acción forzada, interferencia de interfaz, insistencia, obstrucción, sneaking, prueba
  social y urgencia `[S]` (O1; tipología tomada de un resumen de Securiti: el PDF de la OCDE bloqueó
  la descarga).
- **FTC (15-sep-2022), "Bringing Dark Patterns to Light"**: cuatro tácticas: anuncios disfrazados y
  temporizadores falsos; dificultar la cancelación de suscripciones o cargos; enterrar términos clave y
  cargos basura (junk fees); engañar para compartir datos `[V]` (T1).

**Prevalencia:**
- Mathur et al. (2019, CSCW): en unas 53 mil páginas de producto de cerca de 11 mil tiendas en línea
  encontraron 1,818 casos de 15 tipos agrupados en 7 categorías; 183 sitios con prácticas engañosas
  `[S]` (R1).
- Comisión Europea y red CPC (30-ene-2023): 148 de 399 tiendas revisadas tenían al menos una de tres
  prácticas: temporizadores falsos (42), diseño o redacción que empuja una opción (54) e información
  oculta (70) `[S]` (R2).
- ICPEN (2024): cerca de 76% de 642 sitios y apps de suscripción usaba al menos un posible patrón
  engañoso `[S]` (R3).

**Los que más aparecen en e-commerce:**

| Patrón | Cómo se ve en un marketplace | Por qué daña al negocio | Referencias |
|--------|------------------------------|-------------------------|-------------|
| Urgencia falsa | Contador que se reinicia; "termina en 10 minutos" sin fin real | El comprador mexicano compara y lo detecta; la credibilidad de toda la campaña cae | D1, O1, T1, R2 |
| Escasez falsa | "Solo quedan 2" sin inventario real del vendedor | Profeco usa este ejemplo en su alerta; destruye la confianza en el vendedor | D1, P1 |
| Prueba social falsa | Reseñas inventadas; "500 compraron hoy" sin dato | Las reseñas son el 2º atributo más valorado en México (M1): si se descubre el engaño, se pierde la principal herramienta de confianza | D1, O1 |
| Costos ocultos (drip pricing) | Envío, comisión o seguro que aparecen al final | Es la razón #1 de abandono (Baymard 40%; AMVO "envío caro"); la ley mexicana pide el costo total antes de aceptar | D1, T1, L1, L3 |
| Preselección | Casillas premarcadas: seguro, garantía, boletín, servicio adicional | Cargos no reconocidos: aclaraciones, cancelaciones y contracargos (inferencia, sin dato público) | D1, O1, L1 |
| Colarse en el carrito | Añadir un producto o servicio que el usuario no eligió | La FTC ha demandado por añadir productos no deseados al carrito; la LFPC prohíbe servicios adicionales no solicitados | D1, O1, T1, L1 |
| Confirmshaming | Botón de rechazo "No, prefiero pagar más" | Daña la marca; Profeco lo menciona en su alerta | D1, P1 |
| Difícil de cancelar / suscripción oculta | Alta en un clic, baja solo por teléfono | Desde dic-2025 la LFPC exige consentimiento expreso para cobros recurrentes, aviso 5 días antes de renovar y cancelación inmediata | D1, O1, T1, L1 |
| Registro forzado | Pedir cuenta o datos de más para ver precios o comprar | 18% abandona por cuenta obligatoria (Baymard); Profeco lo cuenta como acción forzada. **Relevante para el registro con teléfono + código** | D1, O1, P1 |
| Interferencia visual | "Aceptar" brillante y "Rechazar" gris; condiciones en letra mínima | La FTC sancionó a LendingClub por esconder cargos en tooltips | D1, O1, T1 |
| Insistencia | Pedir permiso de notificaciones en cada visita | Usuarios que bloquean y se dan de baja; el canal de retención se quema | D1, O1 |

**Por qué dañan al negocio (resumen para defender una decisión):**
1. **Confianza:** "no me sentí seguro" es la razón #2 de abandono en México (M1); 19% de los
   compradores de EE.UU. abandona por desconfiar del sitio con su tarjeta (Baymard).
2. **Costo operativo:** compras no deseadas acaban en devoluciones, aclaraciones y contracargos
   (inferencia razonada; AMVO tiene datos de contracargos solo para afiliados `[NV]`).
3. **Riesgo legal y de reputación:** Profeco ya alerta sobre estos patrones en Buen Fin; la reforma a
   la LFPC de dic-2025 regula cobros recurrentes y cancelación; la FTC y la CE muestran cómo se
   sancionan en otros mercados.
4. **Métricas engañosas:** la conversión que sube con un truco no se sostiene en recompra ni en LTV.

**Marco mexicano (resumen; validar con la investigación legal):**
- **LFPC, art. 10** `[V]` (L1): prohíbe prácticas comerciales coercitivas y desleales, prestar
  servicios adicionales no solicitados o aceptados expresamente y aplicar cargos sin consentimiento
  previo (base directa contra "colarse en el carrito" y la preselección de cargos).
- **LFPC, art. 76 Bis** (texto vigente, últ. reforma DOF 12-12-2025) `[V]` (L1): transacciones
  electrónicas. Destacan: evitar prácticas engañosas (fr. IV); derecho a conocer términos, costos,
  cargos adicionales y formas de pago (fr. V); respetar la cantidad y calidad que el consumidor quiere
  recibir y su decisión de no recibir avisos comerciales (fr. VI); informar de forma clara y destacada
  los cobros automáticos recurrentes, con consentimiento expreso y aviso de renovación con 5 días
  naturales (fr. VIII, nueva); mecanismos de cancelación inmediata (fr. IX, nueva).
- **LFPC, art. 18 Bis** `[V]` (L1): no enviar publicidad a quien pidió no recibirla o está en el
  registro de Profeco (REPEP). El Senado aprobó el 7-oct-2026 una reforma a los arts. 18 Bis y 127
  contra comunicaciones comerciales insistentes; falta la Cámara de Diputados `[S]` (L4).
- **NMX-COE-001-SCFI-2018** `[V]` (L3): antes de aceptar la transacción se informa el costo total,
  con descuentos y todos los cargos, el envío y los cargos del medio de pago (num. 9.1); condiciones de
  cancelación, devolución y reembolso (num. 11).
- **LFPDPPP** (nueva ley, DOF 20-mar-2025): el consentimiento debe ser libre, específico e
  informado; usar los datos para otra finalidad exige pedir consentimiento de nuevo `[S]` (L2).

---

## 5. Prueba ética para validar una recomendación

Una recomendación pasa solo si responde **sí** a las cinco preguntas:

1. **Verdad:** ¿todo lo que mostramos (stock, tiempo restante, precio anterior, reseñas,
   popularidad) es cierto y sale de datos del sistema en ese momento?
2. **Simetría:** ¿rechazar, deshacer o cancelar cuesta lo mismo que aceptar, en clics y en
   visibilidad?
3. **Total y elección activa:** ¿el usuario ve el costo total (envío, comisiones, intereses o costo
   del Préstamo) antes de comprometerse, y eligió activamente cada cosa que paga o recibe?
4. **Interés del usuario:** ¿lo usaríamos nosotros y mejora la decisión del usuario, no solo la
   métrica de hoy? ¿Lo podríamos explicar sin problema en una nota de prensa o ante Profeco? (Para
   crédito: ¿empuja a endeudarse a alguien que quizá no puede pagar?)
5. **Medición del daño:** ¿definimos con qué métrica sabremos si hace daño (devoluciones, refunds,
   quejas, cancelaciones, bajas de notificaciones, recompra a 90 días) y cuándo revertimos?

---

## 6. Fuentes

- **F1** BJ Fogg, Fogg Behavior Model — https://www.behaviormodel.org/
- **F2** BJ Fogg, Prompts — https://behaviormodel.org/prompts/
- **F3** Fogg, B. J. (2009), "A Behavior Model for Persuasive Design", Persuasive '09 (ACM); resumido por fuentes secundarias, p. ej. https://thebehavioralscientist.com/?p=3058
- **F4** BJ Fogg, Ability — https://behaviormodel.org/ability/
- **E1** Eyal, *Hooked* (2014); Manipulation Matrix según resúmenes: https://www.hotjar.com/blog/what-kind-of-product-creator-are-you · https://www.impactplus.com/blog/nir-eyal-manipulation-matrix
- **D1** Deceptive Patterns, tipos — https://www.deceptive.design/types
- **O1** OECD (2022), "Dark commercial patterns", OECD Digital Economy Papers No. 336, https://doi.org/10.1787/44f5e846-en · resumen usado: https://securiti.ai/blog/oecd-report-highlighting-concerns-over-dark-patterns/
- **T1** FTC, "FTC Report Shows Rise in Sophisticated Dark Patterns…", 15-sep-2022 — https://www.ftc.gov/news-events/news/press-releases/2022/09/ftc-report-shows-rise-sophisticated-dark-patterns-designed-trick-trap-consumers · informe: https://www.ftc.gov/reports/bringing-dark-patterns-light
- **R1** Mathur et al. (2019), "Dark Patterns at Scale: Findings from a Crawl of 11K Shopping Websites", Proc. ACM HCI 3 (CSCW) — https://arxiv.org/abs/1907.07032
- **R2** Comisión Europea, IP/23/418, 30-ene-2023 — https://ec.europa.eu/commission/presscorner/detail/en/ip_23_418
- **R3** ICPEN, sweep de suscripciones 2024 — https://icpen.org/news/1360
- **P1** Xataka México, alerta de Profeco sobre patrones oscuros, 19-nov-2023 — https://www.xataka.com.mx/comercio-electronico/profeco-advierte-patrones-oscuros-que-confunden-a-mexicanos-para-comprar-tiempos-buen-fin-como-detectarlos
- **M1** AMVO, Estudio de Venta Online 2026, versión pública — https://images.produ.com/wp-content/uploads/2026/03/12132700/AMVO_Estudio-de-Venta-Online-2026-Prensa-1_compressed.pdf
- **L1** Ley Federal de Protección al Consumidor, texto vigente (últ. reforma DOF 12-12-2025), Cámara de Diputados — https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPC.pdf (leída de la copia descargada por la investigación legal paralela)
- **L2** Resúmenes de la nueva LFPDPPP (DOF 20-mar-2025): https://www.garrigues.com/es_ES/noticia/mexico-nueva-ley-federal-proteccion-datos-personales-posesion-particulares-introduce · https://basham.com.mx/nueva-ley-federal-de-proteccion-de-datos-personales-en-posesion-de-los-particulares/
- **L3** NMX-COE-001-SCFI-2018, Comercio electrónico (Secretaría de Economía) — copia local de la investigación legal
- **L4** Publimetro, "Senado aprueba multas…", 8-oct-2026 — https://www.publimetro.com.mx/nacional/2026/10/08/te-llaman-a-cada-rato-para-venderte-algo-senado-aprueba-multas/
- **L5** Crónica, iniciativa sobre "cobros oscuros" en servicios financieros, 6-may-2026 — https://www.cronica.com.mx/nacional/2026/05/06/monreal-victima-de-los-cobros-oscuros-o-dark-patterns-presenta-iniciativa/
- Bibliografía académica: Johnson y Goldstein (2003) *Science* 302:1338; Goldstein, Cialdini y Griskevicius (2008) *JCR* 35:472; Kahneman y Tversky (1979) *Econometrica* 47:263; Tversky y Kahneman (1974) *Science* 185:1124; Thaler (2018) *Science* 361:431; Kivetz, Urminsky y Zheng (2006) *JMR* 43:39; Nunes y Drèze (2006) *JCR* 32:504; Worchel, Lee y Adewole (1975) *JPSP* 32:906; Scheibehenne, Greifeneder y Todd (2010) *JCR* 37:409; Cialdini, *Influence* (1984; ed. ampliada 2021).
