# Cómo está ordenado el repo

**Para quién:** el equipo que consulta el repo para dar seguimiento al trabajo de diseño del portal web
Marketplace (Totalplay Shop). **Reordenado el 2026-12-16** (carpetas y, en una segunda pasada ese mismo día, los nombres de archivos de dentro). Si buscas algo, usa la sección
[«Dónde encuentro qué»](#dónde-encuentro-qué); si vas a agregar algo, [«Dónde va lo nuevo»](#dónde-va-lo-nuevo).

---

## La lógica en una frase

El repo se ordena por **qué es cada cosa** (lo que sabemos, lo que hacemos, lo que recibimos, lo que está
en pausa) y, dentro de lo que hacemos, por **etapa del recorrido de compra**: es el mismo orden en que una persona
usa la tienda y el mismo en que dirección prioriza (lo que bloquea la compra primero).

## Los cuatro cajones

| Cajón | Pregunta que responde | Se edita… | Carpeta |
|---|---|---|---|
| **Síntesis** | ¿Qué sabemos y qué se decidió? | Sí, con fecha y quién decidió | `docs/` |
| **Trabajo** | ¿Qué estamos diseñando y entregando? | Sí, a diario | `portal-web/` |
| **Fuentes** | ¿Qué se dijo o qué recibimos? | **No**: solo lectura | `fuentes/` |
| **Archivo** | ¿Qué está en pausa pero no se tira? | No, salvo para retomarlo | `archivo/` |

Alrededor de esos cuatro hay carpetas de apoyo: `changelog/` (qué se hizo y cuándo), `mejoras/` (ideas que no
entran al sprint), `scripts/` (verificación de cobertura) y la carpeta del video de líderes.

## El árbol

```
docs/                            SÍNTESIS · qué sabemos y qué se decidió
  README.md                      índice: qué hace cada documento y si está vigente o en pausa
  roadmap.md                     prioridades, quién decide y los frentes de cada persona
  sellers.md                     reglas y decisiones del alta de sellers
  gaps-rediseno.md               registro de gaps (técnicos, de negocio y de diseño)
  business.md  design-system.md  contexto de negocio y base del sistema de diseño
  prd.md  user-flows.md  ...     Web Commerce (en pausa; se queda aquí, ver «Excepciones»)
  features/                      fichas de features acordadas

portal-web/                      TRABAJO · el diseño del portal, una carpeta por etapa del recorrido
  README.md                      índice de etapas, cómo se entrega y dónde está el Figma
  10-catalogo-y-categorias/      descubrir: páginas de categoría (CLP), PLP, filtros, imágenes del Shop
  30-acceso-y-cuenta/            entrar: login, registro, Mi cuenta, direcciones
  40-checkout-y-pago/            pagar: checkout, Préstamo Totalplay, plazos fijos
  50-footer-y-ayuda/             después de comprar y ayuda: footer, métodos de pago, FAQ, facturación
  60-sellers/                    el otro lado del marketplace: registro y onboarding de sellers
  70-experiencias-y-salud/       categorías nuevas: Experiencias (Sportium) y servicios de salud

fuentes/                         FUENTES · solo lectura
  transcripciones/               todas las sesiones grabadas, una por archivo, con _indice.md
  documentacion-contextual/      PDFs, Excel y docx de Hibrids y de los workshops

archivo/                         ARCHIVO · en pausa, conservado como contexto
  rediseno-app/                  backlog de 135 items, investigación, flujos exportados de Figma
  repositorio-maestro-borrador/  plantilla de repo único para el equipo, sin contenido

changelog/   mejoras/   scripts/   .github/   .claude/
Presentación líderes 2026/       video y slides de la reunión de líderes (ver «Excepciones»)
```

### Por qué los números de `portal-web/` van de 10 en 10

Siguen el orden del recorrido: **descubrir (10) → ficha y tiendas (20) → entrar (30) → pagar (40)**, y después las
carpetas que no son un paso de la compra (50 en adelante). Se numeran de 10 en 10 para poder intercalar una etapa nueva
sin renombrar las demás. Por ejemplo, la ficha de producto y las tiendas oficiales hoy no tienen entregables en el
repo; cuando los haya se crea `20-ficha-de-producto-y-tiendas/` y todo lo demás queda donde está.

---

## Dónde encuentro qué

| Busco… | Voy a… |
|---|---|
| Qué se está haciendo ahora, quién decide y qué le toca a cada quien | [`docs/roadmap.md`](./roadmap.md) (sección «Frentes de Alan») |
| El trabajo de una etapa (login, categorías, checkout…) | la carpeta de esa etapa en [`portal-web/`](../portal-web/README.md) |
| Qué se dijo en una sesión | [`fuentes/transcripciones/_indice.md`](../fuentes/transcripciones/_indice.md) |
| Las reglas y decisiones de sellers | [`docs/sellers.md`](./sellers.md) |
| Las dudas de login y registro para Sistemas y DSI | [`portal-web/30-acceso-y-cuenta/dudas-abiertas-login-registro.md`](../portal-web/30-acceso-y-cuenta/dudas-abiertas-login-registro.md) |
| Qué documento está vigente y cuál en pausa | [`docs/README.md`](./README.md) |
| Los PDFs de los workshops y del research de Hibrids | [`fuentes/documentacion-contextual/`](../fuentes/documentacion-contextual/) |
| El rediseño de la app (en pausa) | [`archivo/rediseno-app/`](../archivo/README.md) |
| Qué se hizo un día concreto | `changelog/`: los archivos empiezan por fecha y hora |
| El video o las slides de la reunión de líderes | [`Presentación líderes 2026/`](<../Presentación líderes 2026/README.md>) |

### Cómo seguir lo que hace Alan

1. **Qué le toca:** [`docs/roadmap.md`](./roadmap.md), sección «Frentes de Alan». Es la fuente; las demás páginas solo dicen dónde mirar.
2. **Dónde vive cada frente:** la tabla de [`portal-web/README.md`](../portal-web/README.md) une cada frente con su carpeta.
3. **Qué hizo y cuándo:** lo más reciente de `changelog/` (`ls changelog | tail`), ordenado por fecha.
4. **Qué se habló:** las últimas filas de [`_indice.md`](../fuentes/transcripciones/_indice.md).
5. **El diseño en sí vive en Figma**, no en el repo. El repo guarda las notas, fichas, evidencias y decisiones; los enlaces a los archivos de Figma están en `portal-web/README.md`.

---

## Dónde va lo nuevo

| Llega… | Va a… | Cómo se nombra |
|---|---|---|
| Una grabación o transcripción | `fuentes/transcripciones/` | `AAAA-MM-DD_tema.txt` y una fila en `_indice.md` |
| Un PDF, Excel o presentación recibido como insumo | `fuentes/documentacion-contextual/` | nombre normalizado (minúsculas, guiones) y una fila en su `_indice.md` con el nombre original |
| Una ficha, wireframe, captura o análisis de una etapa | la carpeta de esa etapa en `portal-web/` | minúsculas con guiones; las imágenes de referencia, en `wireframes/` |
| Una imagen para producción (Page Designer, banners) | `10-catalogo-y-categorias/` (Experiencias: `70-…/imagenes/`) | `nombre_ancho×alto.png` si lleva medidas |
| Una decisión o regla confirmada | el documento de `docs/` que corresponda, **con fecha y quién la tomó** | — |
| Una duda para negocio o Sistemas | `portal-web/30-acceso-y-cuenta/dudas-abiertas-login-registro.md` si es de login; si no, en la ficha de la etapa | — |
| Algo del rediseño de la app o de Web Commerce | `archivo/` | — |
| Un cambio importante | `changelog/` con `/changelog` | `AAAA-MM-DD_HH-MM_titulo.md` |
| Una idea que no entra al sprint | `mejoras/backlog.md` con `/mejora` | — |

## Reglas de nombres

1. **Carpetas:** minúsculas, sin acentos ni espacios, con guiones. Las etapas de `portal-web/` llevan prefijo numérico de dos cifras.
2. **Archivos:** igual, y con la fecha ISO (`AAAA-MM-DD`) al inicio si tienen fecha (sesiones, capturas, versiones). Así el orden alfabético es el cronológico. Una captura de pantalla se renombra `AAAA-MM-DD_HH-MM-SS_captura.png`. La regla vale para todo el repo salvo las excepciones de abajo.
3. **Nunca** `:` ni `/` en un nombre: rompen en macOS y en Windows.
4. **Una fuente de verdad por dato.** Si otra carpeta necesita ver una transcripción o una ficha, **enlaza** con ruta relativa; no la copies. Las copias se desfasan sin que nadie lo note.
5. **Enlaces relativos** entre documentos del repo (`../../docs/roadmap.md`), nunca rutas absolutas.
6. **No se crean carpetas vacías.** Una etapa nueva nace cuando hay un entregable que meter. Al crearla, se agrega a la tabla de `portal-web/README.md`, a este documento y a «Estructura de carpetas» de `CLAUDE.md`.
7. **Lo que se pausa se archiva, no se borra.** Lo que nunca aplicó (un documento que el tamaño del proyecto no pide) se borra, como dice `CLAUDE.md`.
8. **Lo repetido no se borra a la ligera: va a `_duplicados/`** de su carpeta, con un README que dice de qué es copia, hasta que alguien confirme que se puede eliminar. Hoy existen `fuentes/transcripciones/_duplicados/` y `portal-web/10-catalogo-y-categorias/_duplicados/`.
9. **Cuando un archivo se renombra, su nombre original se conserva en un índice** (`fuentes/transcripciones/_indice.md`, `fuentes/documentacion-contextual/_indice.md`), para poder reconocerlo si alguien lo menciona con el nombre de origen.
10. **Lo que pesa más de 100 MB no se versiona.** Es el límite de archivo de GitHub. El archivo se queda en el Drive, el índice de su carpeta lo enlaza y se agrega al `.gitignore` con su ruta exacta. Hoy son cuatro PDFs de Hibrids: ver [`fuentes/documentacion-contextual/_indice.md`](../fuentes/documentacion-contextual/_indice.md).

## Excepciones, y por qué

- **`Presentación líderes 2026/` se queda en la raíz.** Pesa unos 15 GB y sus scripts de render (por ejemplo `cine-v2/fuente/herramientas/render_por_tramos_ejemplo.sh`) usan rutas absolutas; además es una carpeta de proyecto con un render que sigue generando archivos. Moverla rompería los scripts. Cuando el video se cierre, se mueve a una carpeta `comunicacion/`. Sus dos transcripciones se quedan dentro, y el índice las apunta.
- **Los documentos de Web Commerce y del rediseño siguen en `docs/`** aunque estén en pausa (`prd.md`, `user-flows.md`, `data-model.md`, `architecture.md`, `testing.md`, `features/`, `perfilamiento-progresivo.md`). `CLAUDE.md`, el script `scripts/verificar-cobertura.mjs` y el workflow de CI dependen de esas rutas, y `gaps-rediseno.md` sigue citándose desde login y registro. `docs/README.md` marca el estado de cada uno.
- **Nombres que no siguen la regla de minúsculas, a propósito:**
  - `README.md`, `LEEME.md` y `FUENTES.md`: son convención (el documento que explica la carpeta).
  - Los paquetes de imágenes entregados a TI en `10-catalogo-y-categorias/paginas-de-categoria/` (`Banner-generico-Tecnologia/`, `Imagenes-Page-Designer_Tecnologia/`, `Tiendas-oficiales-385x209/` y sus `.zip`): conservan el nombre con el que se entregaron, que es el que TI conoce.
  - `60-sellers/capturas-correos/`: las capturas llevan un identificador de exportación (UUID) como nombre; se renombrarán cuando alguien las identifique una por una.
  - `archivo/repositorio-maestro-borrador/`: conserva su estructura, porque está pensado para moverse tal cual a su propio repositorio.
  - `Presentación líderes 2026/`: conserva su estructura y sus nombres por lo que dice su excepción.
- **`changelog/` no se reescribió.** Sus 176 entradas conservan las rutas que existían el día que se escribieron. Para traducirlas, usa el mapa de abajo.

---

## Mapa de rutas antiguas

Si una nota, un changelog o un mensaje menciona una ruta anterior al 16 dic 2026:

| Antes | Ahora |
|---|---|
| `Dudas abiertas – Login y registro (web y app).md` (raíz) | `portal-web/30-acceso-y-cuenta/dudas-abiertas-login-registro.md` |
| `login-registro-creditototalplay-plazosfijos/README.md` | `portal-web/30-acceso-y-cuenta/discovery-login-registro-y-credito.md` |
| `login-registro-creditototalplay-plazosfijos/capturas-plazos-fijos/` | `portal-web/40-checkout-y-pago/capturas-plazos-fijos/` |
| `login-registro-creditototalplay-plazosfijos/transcripciones/` (17 copias) | `fuentes/transcripciones/_duplicados/copias-del-tema-login-y-credito/` |
| `portal-web/recomendaciones-visuales/checkout-*.png` | `portal-web/40-checkout-y-pago/wireframes/` |
| `portal-web/recomendaciones-visuales/` (el resto) | `portal-web/30-acceso-y-cuenta/wireframes/` |
| `portal-web/fichas-checkout-cliente-nuevo.md` | `portal-web/40-checkout-y-pago/fichas-checkout-cliente-nuevo.md` |
| `portal-web/paginas-de-categoria/` | `portal-web/10-catalogo-y-categorias/paginas-de-categoria/` |
| `Manual PD CLP.pdf` (raíz) | `portal-web/10-catalogo-y-categorias/manual-page-designer-clp.pdf` |
| `img_tpshop/` | `portal-web/10-catalogo-y-categorias/imagenes-shop/` |
| `img_tpshop/experiencias/` | `portal-web/70-experiencias-y-salud/imagenes/` |
| `Footer/` | `portal-web/50-footer-y-ayuda/` |
| `Sellers/` | `portal-web/60-sellers/` |
| `Servicios/` | `portal-web/70-experiencias-y-salud/` |
| `transcripciones web/`, `transcripciones_sesiones/`, `Sellers/TRANSCRIPCIONES/`, y las de `Servicios/` | `fuentes/transcripciones/` (nombre original en `_indice.md`) |
| `Documentación contextual/` | `fuentes/documentacion-contextual/` |
| `sesion-workshop/` | `archivo/rediseno-app/sesion-workshop/` |
| `research_notes/` | `archivo/rediseno-app/research-notes/` |
| `reports/` | `archivo/rediseno-app/reports/` |
| `flows figma/` | `archivo/rediseno-app/flujos-figma/` |
| `repositorio-maestro-borrador/` | `archivo/repositorio-maestro-borrador/` |

### Segunda pasada (16 dic): nombres de archivos y carpetas de dentro

| Antes | Ahora |
|---|---|
| `fuentes/documentacion-contextual/Documentos Workshhops Negocio/` (15 PDFs `Xxx - Documento de retroalimentacion consolidada-N.pdf`) | `fuentes/documentacion-contextual/workshops-negocio/` (`retroalimentacion-consolidada_xxx-N.pdf`) |
| `…/Documentos estratégicos/` con `Research/`, `Tech y Personalización/` y `Visión Estratégica/` (`Hibrids I Entregable I Xxx.pdf`) | `…/documentos-estrategicos/` con `research/`, `tech-y-personalizacion/` y `vision-estrategica/` (`hibrids_entregable_xxx.pdf`) |
| Los 5 archivos sueltos de `fuentes/documentacion-contextual/` | normalizados; cada nombre original está en [`fuentes/documentacion-contextual/_indice.md`](../fuentes/documentacion-contextual/_indice.md) |
| `portal-web/60-sellers/doc sellers/` | `portal-web/60-sellers/documentos-de-afiliacion/` |
| `portal-web/60-sellers/capturas pantalla de maillings/` | `portal-web/60-sellers/capturas-correos/` |
| `paginas-de-categoria/Revisión de preprod - categorías contra lo solicitado (27 nov).md` y `revision-preprod-2026-11-27.csv` | `2026-11-27_revision-preprod-categorias-contra-lo-solicitado.md` y `2026-11-27_revision-preprod-categorias.csv` |
| `Categorías Shop - Nalle.xlsx` (en `paginas-de-categoria/` y en `70-experiencias-y-salud/`, idénticos) | una sola copia: `paginas-de-categoria/categorias-shop-nalle.xlsx`; la de `70-…` está en `10-catalogo-y-categorias/_duplicados/` |
| `70-experiencias-y-salud/SERVICIOS -WORKSHOP SEPTIEMBRE 2026.xlsx` | `70-experiencias-y-salud/2026-09_servicios-workshop.xlsx` |
| `40-checkout-y-pago/capturas-plazos-fijos/Captura de pantalla 2026-12-10 a la(s) 1.44.54 pm.png` (8 capturas) | `…/2026-12-10_13-44-54_captura.png` (hora en 24 h) |
| `10-…/imagenes-shop/pantallas 31-.png`, `32 a 36`, `37a 46`, `47 a 54`, `55 a 64`, `65+` | `pantallas-31.png`, `pantallas-32-a-36.png`, `pantallas-37-a-46.png`, `pantallas-47-a-54.png`, `pantallas-55-a-64.png`, `pantallas-65-en-adelante.png` |
| `paginas-de-categoria/Banner-generico-Tecnologia 2/`, `… 2.zip` y `Tiendas-oficiales-385x209 2.zip` | `10-catalogo-y-categorias/_duplicados/` (copias con menos contenido que el original) |
| `archivo/rediseno-app/flujos-figma/inicio sesión.pdf` | `inicio-sesion.pdf` |
| `archivo/rediseno-app/research-notes/Perfilamiento progresivo y fricción UX/` y `reports/Perfilamiento progresivo y fricción UX.md` | `perfilamiento-progresivo-y-friccion-ux/` y `perfilamiento-progresivo-y-friccion-ux.md` |
| `50-footer-y-ayuda/16-metodos-de-pago-v6.md` | `11-metodos-de-pago-v6.md` (ahora los métodos de pago quedan juntos, del 06 al 11) |
| `50-footer-y-ayuda/11` a `15` (FAQ y facturación) | `12-preguntas-frecuentes-texto-pdf`, `13-preguntas-frecuentes-v1`, `14-facturacion-texto-pdf`, `15-facturacion-v1`, `16-facturacion-v2` |

---

## Pendientes de orden

Quedan fuera porque no son de acomodo sino decisiones o riesgos que conviene resolver con el equipo:

1. **Respaldo remoto.** Resuelto el 17 dic: `main` está en el repo privado `alanjasso-coder/totalplay-repo` y cada commit se sube solo (ver «Dónde vive y cómo se sube» en el [`README`](../README.md)). Queda abierto que es una cuenta personal: si el equipo o Totalplay piden otro lugar (por ejemplo, la organización de Multiplica), hay que mover el repo; el hook y la llave se vuelven a montar ahí.
2. **Peso de `.git`.** Ocupa unos 9 GB en packs. La mayor parte viene de un ref que creó otra herramienta (`refs/codex/turn-diffs/…`) y que apunta a un árbol con los videos de `Presentación líderes 2026/`. `main` no los tiene y `git push origin main` no los envía. No se tocó: borrar ese ref y compactar es irreversible y se confirma antes.
3. **Copias que esperan confirmación para borrarse.** `fuentes/transcripciones/_duplicados/` (19 transcripciones idénticas) y `portal-web/10-catalogo-y-categorias/_duplicados/` (la carpeta de banners y dos zips «2», que tienen las mismas imágenes pero sin el `LEEME.md`, y la copia del Excel de categorías). Se borran de una vez cuando alguien confirme.
4. **Zips junto a las carpetas.** `paginas-de-categoria/` guarda tres `.zip` con el mismo contenido que sus carpetas (son los paquetes que se entregaron a TI). Decidir si se conservan o se dejan solo las carpetas.
5. **Capturas de correos de sellers con nombre UUID.** `portal-web/60-sellers/capturas-correos/` tiene 19 capturas con identificador de exportación y una con nombre propio (`20-tu-ejecutivo-te-contacta.png`). Hay que verlas una por una para nombrarlas por el correo que muestran.
6. **Interior de `Presentación líderes 2026/`.** Tiene archivos sueltos en la raíz (`image.png`, `image (1).png`, láminas, un PPT y un PDF) y mezcla documentos con material de render. No se ordenó por lo que dice su excepción; conviene hacerlo cuando el video se cierre.
7. **`portal-web/hallazgos.csv`.** La skill `experto-marketplace` lo nombra como registro de respaldo, pero no existe; se crea con el primer hallazgo.
8. **`docs/roadmap.md`** (unos 39 KB) mezcla el estado vigente con la bitácora día a día (sobre todo el prototipo de Sportium). Conviene separar el estado vigente de la bitácora.
