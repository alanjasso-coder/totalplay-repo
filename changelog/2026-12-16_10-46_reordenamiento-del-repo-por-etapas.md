# Reordenamiento del repo por etapa del recorrido de compra

**Fecha:** 2026-12-16 10:46
**Tipo:** Refactor
**Requisitos:** Ninguno (cambio interno de organización)

## Qué se hizo

Se reordenó todo el repo para que el equipo lo consulte y dé seguimiento al trabajo de diseño. La lógica: cuatro
cajones según **qué es cada cosa** (síntesis, trabajo, fuentes, archivo) y, dentro del trabajo, una carpeta por **etapa del
recorrido de compra**, numerada de 10 en 10 para poder intercalar etapas nuevas.

- **`portal-web/`** quedó dividido en `10-catalogo-y-categorias/`, `30-acceso-y-cuenta/`, `40-checkout-y-pago/`,
  `50-footer-y-ayuda/` (antes `Footer/`), `60-sellers/` (antes `Sellers/`) y `70-experiencias-y-salud/` (antes `Servicios/`).
- **`fuentes/`** (solo lectura): todas las transcripciones en una sola carpeta (`fuentes/transcripciones/`), renombradas
  `AAAA-MM-DD_tema.txt`, con `_indice.md`; y `documentacion-contextual/`.
- **`archivo/`**: el rediseño de la app (`sesion-workshop/`, `research-notes/`, `reports/`, `flujos-figma/`) y el repo maestro borrador.
- **Transcripciones:** 74 archivos → 55 contenidos únicos. Las 19 copias idénticas se movieron a
  `fuentes/transcripciones/_duplicados/` **sin borrarlas**. Se quitaron los `:` de los nombres.
- **Documentación nueva:** `docs/estructura-del-repo.md` (la lógica, reglas de nombres, mapa de rutas antiguas y pendientes),
  `docs/README.md` (índice con el estado de cada documento) y un README en cada carpeta nueva.
- **Enlaces:** se recalcularon los enlaces relativos y las rutas citadas en `docs/`, `CLAUDE.md`, `README.md`, la skill
  `experto-marketplace` y los README de las carpetas movidas.

## Qué se modificó

- Movidas y renombradas: `Footer/`, `Sellers/`, `Servicios/`, `img_tpshop/` (dividida: Catálogo y Experiencias),
  `Manual PD CLP.pdf`, `portal-web/paginas-de-categoria/`, `portal-web/recomendaciones-visuales/` (dividida por etapa),
  `portal-web/fichas-checkout-cliente-nuevo.md`, `Dudas abiertas – Login y registro (web y app).md`,
  `login-registro-creditototalplay-plazosfijos/` (su README y capturas), `Documentación contextual/`, `sesion-workshop/`,
  `research_notes/`, `reports/`, `flows figma/`, `repositorio-maestro-borrador/`, `transcripciones web/`, `transcripciones_sesiones/`.
- Editados: `CLAUDE.md` (sección «Estructura de carpetas» y dos referencias), `README.md` (tabla de documentos y «Estructura»),
  `docs/roadmap.md`, `docs/sellers.md`, `docs/gaps-rediseno.md`, `docs/perfilamiento-progresivo.md`, `docs/prd.md`, `docs/business.md`,
  `.claude/skills/experto-marketplace/references/contexto-totalplay.md`, los README y notas de `50-footer-y-ayuda/`, `60-sellers/`,
  `30-acceso-y-cuenta/`, `fuentes/` y `archivo/`.
- Sin tocar: `Presentación líderes 2026/` (sus scripts de render usan rutas absolutas y hay un render en curso; solo se
  actualizó un enlace en su README y una ruta en una nota), `changelog/` (conserva las rutas de su fecha; el mapa está en
  `docs/estructura-del-repo.md`), `scripts/`, `.github/`.

## Por qué

El repo estaba ordenado por tema y fecha: lo que se decide junto vivía separado, había 18 grupos de transcripciones duplicadas en
5 carpetas, nombres con `:` y varios documentos que repetían el mismo estado. Ahora cada cosa tiene un cajón y una etapa, y
quien da seguimiento a las actividades de Alan encuentra cada frente en una carpeta con su README.

## Verificación

- Los 13.423 archivos del inventario previo existen en su ubicación nueva (0 faltantes); no se borró contenido.
- 371 enlaces relativos revisados en los `.md` (sin changelog ni la carpeta de video): 0 rotos.
- `node scripts/verificar-cobertura.mjs`: «Sin fichas de feature todavía: nada que verificar».
- Se hizo un commit local con todo (732 archivos). El `.gitignore` ahora deja fuera los videos, audio y frames de
  `Presentación líderes 2026/` y las transcripciones (conversaciones internas). Siguen pendientes, en «Pendientes de orden» de
  `docs/estructura-del-repo.md`: sin remoto, `.git` de unos 13 GB y cuatro PDFs de más de 100 MB ya en el historial.
