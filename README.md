<h1 align="center">Totalplay · trabajo de Jeremy Jasso</h1>

<p align="center">
  Histórico de trabajo de Jeremy Jasso, product designer de Multiplica para Totalplay, desde septiembre de 2026.<br>
  Cada frente que tomó, qué entregó, en qué estado quedó y dónde está el material.
</p>

<p align="center">
  <b>¿Primera vez aquí?</b> 👉 <a href="./COMO-CONSULTAR.md"><b>Cómo consultar el repo y conectar tu IA</b></a><br>
  <b>¿Vas a retomar el trabajo?</b> 👉 <a href="./TRASPASO.md"><b>Traspaso: qué sigue, quién lo lleva y qué lo frena</b></a>
</p>

---

## Qué es esto

Aquí está todo el trabajo de diseño de Jeremy Jasso en Totalplay, desde que entró en septiembre de 2026
hasta hoy: login, registro, financiamiento, checkout, sellers, categorías, footer, Experiencias, el
rediseño de la app y los videos. Sirve para dos cosas:

- **Al equipo de diseño**, para retomar o continuar cualquier tarea sin reconstruir el contexto.
- **A la gente de Totalplay**, para consultar qué se decidió, qué se entregó y qué sigue pendiente.

No hay código de aplicación: son documentos, fichas de mejora, capturas y la liga a cada archivo de
Figma. El foco desde el 13 oct es el portal web Marketplace (Totalplay Shop, `totalplayshop.mx`), que
construyó Sistemas (TI) con IA. Diseño audita lo que bloquea la compra y le entrega propuestas
concretas.

**Cómo leerlo:** empieza por la tabla de frentes. Cada fila lleva a su carpeta, y cada carpeta tiene un
`README.md` que explica qué hay dentro. Las prioridades y quién decide están en
[`docs/roadmap.md`](./docs/roadmap.md). Qué se hizo y cuándo, en [`changelog/`](./changelog/).

---

## Frentes de trabajo

Estado al 17 de diciembre de 2026.

| Frente | Qué se hizo | Estado | Dónde |
|---|---|---|---|
| **Login y registro** (web) | Dudas para Sistemas y DSI (21 preguntas), prototipos A y B en Figma (25 nov) y auditoría experta en producción con 20 hallazgos (17 dic). | **En curso.** El resultado de la presentación A/B no está documentado. Falta auditar el registro completo: hace falta un número de prueba de TI. | [`portal-web/30-acceso-y-cuenta/`](./portal-web/30-acceso-y-cuenta/README.md) |
| **Financiamiento en Totalplay Shop** (Préstamo Totalplay) | Discovery de crédito y sesión «Financiamiento y experiencia de compra» con Cris y Roberto (16 dic). | **En curso.** Cris espera el journey completo de pagos fijos y préstamo, de la home al checkout, para clientes Telco y no Telco. | [Discovery de crédito](./portal-web/30-acceso-y-cuenta/discovery-login-registro-y-credito.md) y [`docs/roadmap.md`](./docs/roadmap.md) |
| **Checkout y plazos fijos** | Fichas de mejora del checkout de cliente nuevo, wireframes para precargar datos y pago, y capturas de la demo de plazos fijos (10 dic). | **En curso**, junto con financiamiento. | [`portal-web/40-checkout-y-pago/`](./portal-web/40-checkout-y-pago/README.md) |
| **Sellers** | Flujo de afiliación, wireframes, landing, correos al seller y el paso 3 del registro (Documentos) en alta fidelidad. | **Entregado a TI** (landing y correos). El registro sigue el portal que construyó TI. | [`docs/sellers.md`](./docs/sellers.md) y [`portal-web/60-sellers/`](./portal-web/60-sellers/README.md) |
| **Categorías (CLP) y PLP** | Plantilla predeterminada de categoría; Belleza y Bebés en escritorio, tablet y móvil; Tecnología y TV y Video en escritorio; imágenes para Page Designer. | **Entregado por Jira.** Faltan los 8 filtros de las secciones de referencia. Lo siguiente son los responsivos de la PLP, cuando Beto termine de curar los componentes. | [`portal-web/10-catalogo-y-categorias/`](./portal-web/10-catalogo-y-categorias/) |
| **Experiencias y salud** | Benchmark de servicios, prototipo Experiencias › Deportes › Sportium (nivel 1, nivel 2 y tienda) y taller de diseño de servicios de salud (8 dic). | **En curso.** Faltan las ligas del prototipo; el mapa de actores de salud está en borrador. | [`portal-web/70-experiencias-y-salud/`](./portal-web/70-experiencias-y-salud/) |
| **Footer y páginas de ayuda** | Levantamiento, 16 hallazgos y propuestas de Métodos de pago, FAQ y Facturación. | **Esperando la validación de Cristina.** Desde el 27 nov lo llevan Beto y Cristina. | [`portal-web/50-footer-y-ayuda/`](./portal-web/50-footer-y-ayuda/README.md) |
| **Videos** | Video de Marketplace para la reunión de líderes (v12 en 4K, 16 nov) y video de logros para la fiesta de fin de año. | **El de líderes está cerrado.** El de logros sigue en revisión (última versión del 15 dic). | [`Presentación líderes 2026/`](<./Presentación líderes 2026/README.md>) |
| **Rediseño de la app** | Backlog de 135 items, gaps técnicos y de negocio, perfilamiento progresivo y flujo base de la app. | **En pausa desde el 13 oct.** Hibrids ya no participa; el diseño y su design system son del equipo. | [`archivo/rediseno-app/`](./archivo/rediseno-app/), [`docs/gaps-rediseno.md`](./docs/gaps-rediseno.md) y [`docs/perfilamiento-progresivo.md`](./docs/perfilamiento-progresivo.md) |
| **Web Commerce** (PRD original) | PRD con carrito multi-seller y checkout con tarjeta o Préstamo Totalplay, flujos y modelo de datos. | **En pausa como documento.** No describe el portal publicado. | [`docs/prd.md`](./docs/prd.md) y [`archivo/`](./archivo/README.md) |

**Con quién se trabaja:** Jorge Castillo es el product owner de la célula de diseño desde el 24 nov.
Alex (Alejandro Serrano) conduce las revisiones de producto. Odilia lleva historias de usuario y reglas
de negocio. El front de la web es del equipo de UX de Totalplay. TI implementa y tiene la última
palabra técnica. Detalle en [`docs/roadmap.md`](./docs/roadmap.md) → «Quién coordina».

---

## Cómo consultarlo

La guía paso a paso, para personas y para su IA, está en
**[`COMO-CONSULTAR.md`](./COMO-CONSULTAR.md)**. En corto:

1. **Acepta la invitación** que te llegó por correo de GitHub. El repo es privado: sin aceptarla,
   GitHub dice que no existe.
2. **Para leer en el navegador**, la tabla de frentes lleva a cada carpeta. Con la tecla `.` se abre
   con buscador.
3. **Para que tu IA lo consulte**, pégale el texto que trae la guía. Clona el repo y responde solo
   leyendo. Claude toma sus reglas de [`CLAUDE.md`](./CLAUDE.md), y Codex, Cursor y la mayoría de las
   demás de [`AGENTS.md`](./AGENTS.md).
4. **Para tener tu copia**, usa GitHub Desktop, VS Code o `gh repo clone alanjasso-coder/totalplay-repo`.

**Si vas a cambiar algo:** avísale a Jeremy, trabaja en una rama propia y abre un pull request. No
subas directo a `main`.

---

## Estructura

El repo se ordena por **qué es cada cosa** y, dentro del trabajo de diseño, por **etapa del recorrido
de compra**. Si buscas algo, empieza por la tabla; las reglas completas están en
[`docs/estructura-del-repo.md`](./docs/estructura-del-repo.md).

| Si buscas… | Ve a |
|---|---|
| El estado, las prioridades y quién decide | [`docs/roadmap.md`](./docs/roadmap.md) |
| Qué hace cada documento y si está vigente o en pausa | [`docs/README.md`](./docs/README.md) |
| El trabajo de diseño del portal, por etapa | [`portal-web/`](./portal-web/README.md) |
| Una sesión grabada (transcripción) | [`fuentes/transcripciones/`](./fuentes/transcripciones/_indice.md) (texto completo de las 57 sesiones, con su índice por fecha y frente) |
| Los PDFs y Excel de los workshops y de Hibrids | [`fuentes/documentacion-contextual/`](./fuentes/documentacion-contextual/) |
| El rediseño de la app o Web Commerce (en pausa) | [`archivo/`](./archivo/README.md) y `docs/prd.md` |
| El video y las slides de la reunión de líderes | [`Presentación líderes 2026/`](<./Presentación líderes 2026/README.md>) |
| Qué se hizo y cuándo | [`changelog/`](./changelog/) (los nombres empiezan por fecha) |

```
docs/                        → síntesis y referencia (estado por documento en docs/README.md)
portal-web/                  → el trabajo de diseño del portal, una carpeta por etapa
  10-catalogo-y-categorias/  → páginas de categoría (CLP), PLP, imágenes del Shop
  30-acceso-y-cuenta/        → login, registro, Mi cuenta, direcciones
  40-checkout-y-pago/        → checkout, Préstamo Totalplay, plazos fijos
  50-footer-y-ayuda/         → footer y páginas de ayuda (empieza por su README)
  60-sellers/                → registro y onboarding de sellers
  70-experiencias-y-salud/   → Experiencias (Sportium) y taller de salud
fuentes/                     → material de entrada, solo lectura (transcripciones, workshops)
archivo/                     → en pausa: rediseño de la app y repo maestro borrador
changelog/  mejoras/         → registro de cambios y backlog de ideas
scripts/  .github/  .claude/ → verificación de cobertura, plantillas de PR/issues, comandos y skills
Presentación líderes 2026/   → video y slides de la reunión de líderes (se queda en la raíz a propósito)
```

---

## Dónde vive y cómo se sube

- **Repo privado en GitHub:** `alanjasso-coder/totalplay-repo` (cuenta personal de Alan; pendiente decidir
  si se pasa a la organización de Multiplica). Solo está `main`: los respaldos locales
  (`refs/original`, `refs/codex/…` y la rama `respaldo-antes-de-quitar-pdfs`, unos 9 GB) **no** se suben.
- **Drive del equipo, para lo que GitHub no aguanta:**
  [Totalplay Marketplace · Drive del equipo](https://drive.google.com/drive/folders/1s8CXZNJuCamkxvNM3yvLXL5d0V-ztKBB).
  Tiene el mismo árbol y los mismos nombres que este repo: una carpeta de Drive es la carpeta del repo con su
  ruta. Guarda los archivos de más de 100 MB (los videos y los 4 PDF de Hibrids) y los archivos de traspaso. El texto
  vive solo aquí. Cada carpeta de Drive trae un Léeme que dice qué hay y qué falta.
- **Subida automática:** cada commit en `main` se sube solo. Lo hace un hook local,
  `.git/hooks/post-commit`, con una llave de despliegue de ese repo (escritura, sin acceso a nada más).
  Corre en segundo plano, **nunca fuerza el push** y no bloquea el commit. El resultado de cada intento
  queda en `.git/subida-github.log`.
- **Cómo comprobarlo:** `git status -sb` (debe decir `main...origin/main` sin «ahead») y
  `tail .git/subida-github.log` (debe terminar en `OK`).
- **Si un push se rechaza** porque el historial cambió (por ejemplo, tras reescribirlo como con los
  PDFs de Hibrids), no se fuerza solo: lo decide una persona.
- **El hook no se versiona**, porque vive en `.git/`. En otra copia del repo hay que montarlo de nuevo.
  Para apagar la subida automática basta con borrar `.git/hooks/post-commit`; para revocar el acceso,
  borrar la llave en GitHub (Settings → Deploy keys del repo) y `~/.ssh/totalplay_repo*`.

---

## Licencia

Ver [`LICENSE`](./LICENSE).
