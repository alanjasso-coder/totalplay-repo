---
titulo: Buenas prácticas para estructurar el repositorio maestro
estado: borrador   # vigente | borrador | obsoleto
dueno: Jeremy
actualizado: 2026-10-05
fuente: ver la tabla de fuentes al final
---

# Buenas prácticas para estructurar el repositorio maestro

**Objetivo:** comprobar con fuentes de alta credibilidad si la estructura de este repositorio
sigue prácticas reconocidas, y ajustar lo que no.

**Conclusión corta:** la estructura base está respaldada. Las fuentes piden cuatro ajustes:
dar a las decisiones un ciclo de vida propio, enlazar cada publicación de la librería con su
pull request, ampliar la plantilla de componente y resolver cómo se exige la aprobación de Beto
en una cuenta gratuita.

No existe una certificación para prácticas de documentación. Lo más sólido son estándares,
documentación oficial de las herramientas y organismos de referencia, y eso es lo que se usa aquí.

---

## 1. Documentación que una IA consulte bien

**Qué dicen las fuentes**
- `AGENTS.md` es un formato abierto descrito como "a README for agents". Va en la raíz del
  repositorio; si hay varios, aplica el más cercano al archivo en uso. Lo leen Codex, Jules,
  GitHub Copilot, VS Code, Cursor, Aider y Zed, entre otras [1].
- Desde el 9 de diciembre de 2025 lo gobierna la Agentic AI Foundation, dentro de la Linux
  Foundation, con OpenAI, Anthropic y Block como fundadores [2].
- Claude Code lee `AGENTS.md` cuando no hay `CLAUDE.md`. Si existe un `CLAUDE.md`, lee solo ese,
  salvo que importe `AGENTS.md` con la sintaxis `@ruta`. Recomienda archivos de menos de 200
  líneas [3].
- La propuesta `llms.txt` (Jeremy Howard, 2024) plantea un índice en Markdown con una línea de
  descripción por enlace, para que un modelo encuentre rápido lo importante. Es una propuesta,
  no un estándar ratificado [4].
- Diátaxis separa la documentación en cuatro tipos según la necesidad: tutoriales, guías
  prácticas, referencia y explicación [5].

**Comparación con el repositorio**
- `AGENTS.md` en la raíz: **se mantiene**, coincide con [1].
- `CLAUDE.md` que importa `AGENTS.md`: **se mantiene**, es lo que indica [3] para compartir un
  solo archivo entre herramientas.
- `INDEX.md` con una línea por archivo: **se mantiene**, cumple la misma función que [4].
- Archivos cortos: **se mantiene**, coincide con [3].
- Tipos de documento: los componentes y foundations son referencia, las decisiones son
  explicación y el README es guía práctica. No hace falta crear más carpetas por ahora [5].

## 2. Revisar y aprobar cambios en GitHub

**Qué dicen las fuentes**
- "Docs as code": escribir documentación con las herramientas del código, es decir control de
  versiones, texto plano, gestor de issues y revisión antes de publicar [6].
- GitHub admite plantillas de pull request en `.github/pull_request_template.md` y plantillas de
  issue en `.github/ISSUE_TEMPLATE/` [7][8].
- El archivo de responsables (`CODEOWNERS`) y las ramas protegidas funcionan en repositorios
  privados solo con GitHub Pro, Team o Enterprise. En el plan gratuito solo funcionan en
  repositorios públicos [9][10].

**Comparación con el repositorio**
- Plantillas de issue y de pull request en `.github/`: **se mantiene**, coincide con [7][8].
- Hallazgos como issues y decisiones como archivos: **se mantiene**, es el modelo de [6].
- Aprobación obligatoria de Beto: **no se puede exigir** en un repositorio privado de cuenta
  gratuita [9][10]. Hay que elegir entre pagar GitHub Pro, respetarla por acuerdo hasta la
  transferencia, o transferir pronto a una organización con plan de pago.

## 3. Registrar decisiones

**Qué dicen las fuentes**
- El formato de Michael Nygard (2011), conocido como ADR, tiene título, estado, contexto,
  decisión y consecuencias, en archivos pequeños dentro del control de versiones [11][12].
- AWS: quien propone deja la decisión en estado "propuesta"; el equipo la acepta, la rechaza o
  pide cambios. Una decisión aceptada no se edita: si cambia, se escribe una nueva que la
  reemplaza [13].
- Microsoft: el registro de decisiones es de solo agregar. Incluye opciones consideradas,
  compensaciones y nivel de confianza, y enlaza la decisión nueva con la que reemplaza [14].

**Comparación con el repositorio**
- Una decisión por archivo con contexto, alternativas y consecuencias: **se mantiene** [11][14].
- Estado de la decisión: **se ajusta.** Hoy usa `vigente / borrador / obsoleto`, pensado para
  documentos. Las decisiones necesitan su propio ciclo: `propuesta`, `aceptada`, `rechazada` y
  `reemplazada`, más un campo "reemplaza a" [11][13].
- Regla nueva: una decisión aceptada no se edita; se escribe otra que la reemplace [13][14].
- Numerar las decisiones (`0001-...`) facilita citarlas [12].

## 4. Documentar el design system

**Qué dicen las fuentes**
- Nielsen Norman Group define un design system como "a complete set of standards intended to
  manage design at scale using reusable components and patterns", con tres partes: guía de
  estilo, librería de componentes (nombre, descripción, atributos, estados) y librería de
  patrones [15].
- GOV.UK documenta cada componente con cuándo usarlo y cuándo no, y exige cuatro criterios para
  aceptar uno nuevo: útil, único, usable y consistente [16][17].
- El formato de tokens del Design Tokens Community Group del W3C alcanzó su primera versión
  estable (2025.10) en octubre de 2025. Es un reporte de grupo comunitario, no un estándar
  oficial del W3C. Contempla temas, alias y salida para iOS, Android, web y Flutter [18][19].

**Comparación con el repositorio**
- Carpetas `foundations/`, `componentes/` y `patrones/`: **se mantiene**, coincide con las tres
  partes de [15].
- Plantilla de componente: **se ajusta un poco.** Ya tiene "cuándo usarlo y cuándo no" [16].
  Conviene agregar "cómo funciona" y "evidencia".
- Criterios para aceptar un componente en la librería: **propuesta.** Los cuatro de GOV.UK
  pueden servir como base de los criterios de aceptación de Beto [17].
- Tokens: hoy los valores viven solo en Figma, y está bien. Si más adelante se exportan para
  código, conviene usar el formato estable del W3C [18][19].

## 5. Mantener alineados Figma y los `.md`

**Qué dicen las fuentes**
- Cada vez que se publica una librería en Figma, se pide una descripción. Esa descripción se
  muestra a quien acepta la actualización y queda en el historial de versiones [20].
- El endpoint de variables de la API REST de Figma solo está disponible para miembros con asiento
  completo en organizaciones Enterprise [21].
- El servidor MCP oficial de Figma ofrece `get_variable_defs`, que devuelve las variables y
  estilos usados en una selección, con nombre y valor [22].
- Code Connect enlaza componentes de Figma con su código. Requiere plan Organization o
  Enterprise y asiento completo [23].

**Comparación con el repositorio**
- Paso "publicar y comunicar": **se ajusta.** La descripción de cada publicación de la librería
  debe incluir el número del pull request o del issue. Así un cambio se sigue de punta a punta,
  que es uno de los criterios de cierre del plan [20].
- Consultar valores de tokens: sin plan Enterprise no se pueden leer por la API REST [21]. La
  alternativa es el servidor MCP oficial [22].
- Code Connect: queda para cuando exista código y el plan lo permita [23].

---

## Ajustes propuestos

1. Ciclo de vida propio para las decisiones: `propuesta`, `aceptada`, `rechazada`, `reemplazada`,
   con campo "reemplaza a", numeración y regla de no editar decisiones aceptadas.
2. Descripción de cada publicación de la librería en Figma con el número del pull request o issue.
3. Plantilla de componente con "cómo funciona" y "evidencia".
4. Decidir cómo se garantiza la aprobación de Beto mientras el repositorio esté en una cuenta
   gratuita.
5. Más adelante: exportar tokens en el formato del W3C cuando haya código.

## Fuentes

| # | Fuente | Tipo | Credibilidad |
|---|---|---|---|
| 1 | [AGENTS.md](https://agents.md/) | Sitio oficial del formato | Alta |
| 2 | [OpenAI: Agentic AI Foundation](https://openai.com/index/agentic-ai-foundation/) | Anuncio oficial | Alta |
| 3 | [Anthropic: How Claude remembers your project](https://code.claude.com/docs/en/memory) | Documentación oficial | Alta |
| 4 | [llms.txt](https://llmstxt.org/) | Propuesta abierta | Media |
| 5 | [Diátaxis](https://diataxis.fr/) y [Canonical: Diátaxis](https://canonical.com/blog/diataxis-a-new-foundation-for-canonical-documentation) | Marco de documentación | Media-alta |
| 6 | [Write the Docs: Docs as Code](https://writethedocs.org/guide/docs-as-code) | Comunidad de referencia | Media-alta |
| 7 | [GitHub Docs: plantilla de pull request](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository) | Documentación oficial | Alta |
| 8 | [GitHub Docs: plantillas de issue](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository) | Documentación oficial | Alta |
| 9 | [GitHub Docs: ramas protegidas](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) | Documentación oficial | Alta |
| 10 | [GitHub Docs: code owners](https://docs.github.com/en/enterprise-server@3.14/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) | Documentación oficial | Alta |
| 11 | [arc42: formato de Nygard](https://faq.arc42.org/questions/C-9-3/) | Referencia de arquitectura | Media-alta |
| 12 | [GOV.UK: ADR 0001](https://docs.publishing.service.gov.uk/repos/govuk-aws/architecture/decisions/0001-record-architecture-decisions.html) | Gobierno del Reino Unido | Alta |
| 13 | [AWS: proceso de ADR](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html) | Documentación oficial | Alta |
| 14 | [Microsoft: Architecture decision record](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record) | Documentación oficial | Alta |
| 15 | [Nielsen Norman Group: Design Systems 101](https://www.nngroup.com/articles/design-systems-101/) | Organismo de referencia en UX | Alta |
| 16 | [GOV.UK: plantilla de documentación de componente](https://docs.publishing.service.gov.uk/repos/govuk-design-guide/components/*component-documentation-template.html) | Gobierno del Reino Unido | Alta |
| 17 | [GOV.UK Design System: criterios de contribución](https://design-system.service.gov.uk/community/contribution-criteria) | Gobierno del Reino Unido | Alta |
| 18 | [W3C DTCG: primera versión estable](https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/) | Grupo comunitario del W3C | Alta |
| 19 | [W3C DTCG: Format Module 2025.10](https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/) | Especificación | Alta |
| 20 | [Figma: publicar una librería](https://help.figma.com/hc/en-us/articles/360025508373) | Documentación oficial | Alta |
| 21 | [Figma: endpoints de variables](https://developers.figma.com/docs/rest-api/variables-endpoints) | Documentación oficial | Alta |
| 22 | [Figma: guía del servidor MCP](https://github.com/figma/mcp-server-guide) | Repositorio oficial | Alta |
| 23 | [Figma: Code Connect](https://developers.figma.com/docs/code-connect) | Documentación oficial | Alta |
