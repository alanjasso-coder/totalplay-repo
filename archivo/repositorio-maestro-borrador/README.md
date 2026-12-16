# Repositorio maestro del equipo de diseño

Fuente única de información del proyecto de rediseño de la app de Totalplay y de su design
system (DS). Sirve para dos cosas: que las personas del equipo consulten lo mismo, y que la IA
que usa cada integrante trabaje con información actual y no con copias propias.

**Estado:** estructura creada, sin contenido.
**Alojamiento:** GitHub, en una cuenta personal de forma temporal. Se transferirá a la cuenta que
indique el líder.

---

## Cómo se usa

1. Empieza por [`INDEX.md`](./INDEX.md): dice qué hay, qué pregunta responde cada archivo y quién
   lo mantiene.
2. Lee solo el archivo que necesitas. Cada archivo responde una pregunta y es corto.
3. Fíate del campo `estado` de cada archivo:
   - `vigente`: se puede usar.
   - `borrador`: puede cambiar. Úsalo diciendo que es borrador.
   - `obsoleto`: no lo uses para decidir nada.

## Cómo se hace un cambio

1. **Comunicar y registrar.** Quien encuentra algo abre un issue con la plantilla "Hallazgo",
   con evidencia y enlace a Figma.
2. **Proponer el ajuste.** El autor abre un pull request con el archivo `.md` del ajuste y la
   decisión propuesta, enlazando el issue.
3. **Revisar y aprobar.** La persona a cargo del DS revisa, define los criterios de aceptación y
   aprueba o pide cambios.
4. **Implementar y validar.** El ajuste se hace en Figma y se prueba en el flujo.
5. **Publicar y comunicar.** Se publica la librería, se registra en `cambios/` y se avisa al equipo.

Antes de trabajar, actualiza tu copia con un pull.

## Reglas de contenido

- Los valores de los tokens viven solo en Figma. Los archivos nombran el token, explican su uso
  y enlazan a Figma, pero no copian el valor.
- Los componentes y tokens se escriben con el mismo nombre que tienen en Figma.
- No entran PDFs, hojas de cálculo ni presentaciones completas. Entra un resumen con enlace al
  original.
- No entran datos personales de usuarios reales ni información que Totalplay no haya autorizado.
- Nunca claves, tokens de acceso ni contraseñas, ni de ejemplo.

## Carpetas

| Carpeta | Contenido |
|---|---|
| `contexto/` | Qué es el proyecto, el cambio de prioridad y el plan |
| `perfiles/` | Perfiles de usuario, accesos y cómo se pasa de uno a otro |
| `ds/` | Foundations, componentes, patrones y convenciones del design system |
| `flujos/` | Flujos y pantallas documentados |
| `decisiones/` | Registro de decisiones, una por archivo |
| `investigacion/` | Resúmenes de research y workshops |
| `cambios/` | Registro de qué cambió y cuándo |
| `_plantillas/` | Formatos para crear archivos nuevos |
| `.github/` | Plantillas de issue (hallazgos) y de pull request |

Los hallazgos no viven en archivos: están en los issues del repositorio.

## Asistentes de IA

Las instrucciones están en [`AGENTS.md`](./AGENTS.md). Si tu herramienta busca otro nombre de
archivo, apúntala a ese. `CLAUDE.md` ya lo hace.

## Pendiente de configurar en GitHub

- Repositorio privado y acceso para cada integrante.
- Responsable de aprobación obligatoria. Exigirla en un repositorio privado depende del plan de
  GitHub de la cuenta. Mientras no se pueda, la aprobación se respeta por acuerdo del equipo.
- Etiqueta `hallazgo` para los issues.
- Transferencia a la cuenta definitiva cuando el líder la indique.
