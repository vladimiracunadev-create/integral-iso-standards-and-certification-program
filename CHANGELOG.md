# Changelog

<!-- cabecera:inicio -->
<div align="center">

**Integral ISO Standards and Certification Program · 16 bloques · 158 clases · 606 horas**

![Versión](https://img.shields.io/badge/versi%C3%B3n-0.1.0-e67e22?style=flat-square) ![Estado](https://img.shields.io/badge/estado-dise%C3%B1o%20curricular%20preliminar-a16207?style=flat-square) ![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=flat-square)

[🏠 Inicio](README.md) · [👋 Empieza aquí](docs/EMPIEZA-AQUI.md) · [📋 Malla](MALLA.md) · [🧭 Rutas](docs/RUTAS.md) · [🎓 Estudiante](docs/GUIA-DEL-ESTUDIANTE.md) · [🧑‍🏫 Formador](docs/GUIA-DEL-FORMADOR.md) · [📖 Glosario](docs/GLOSARIO.md) · [📚 Fuentes](docs/FUENTES.md) · [🧪 Laboratorios](labs/README.md) · [📝 Simulador](simulator/README.md) · [🤝 Contribuir](CONTRIBUTING.md)

</div>

**Versión 0.1.0 · Actualizado 2026-12-31 · Historial de versiones**

[Inicio](README.md)

---
<!-- cabecera:fin -->

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/). El proyecto mantiene la versión 0.1.0 hasta una instrucción explícita de release.

## [0.1.0] — 2026-12-31

### Añadido
- **Malla global** de 158 clases en 16 bloques de tamaño variable, con numeración 0001–0158 y 606 horas estimadas.
- **16 clases iniciales** desarrolladas (una por bloque) y 142 clases planificadas.
- **11 laboratorios DEMO** sintéticos, con diagrama SVG y procedimiento real autorizado no ejecutado.
- **Simulador CLI** con 48 preguntas originales, explicadas y balanceadas (3 por bloque).
- **6 plantillas CSV**: riesgos, controles, evidencias, hallazgos, plan de certificación y experiencia.
- **Herramientas**: `tools/validate.py`, `tools/lab.py` y pruebas con `unittest`.
- **CI** en GitHub Actions que valida el manifiesto, los enlaces y las pruebas.
- **Documentación**: rutas, metodología, glosario bilingüe, fuentes, repositorios externos y prompt maestro.

### Documentación
- Portada y pie de página uniformes en todos los `.md`: versión, fecha, migas de pan, navegación global, aviso de alcance y licencia.
- Índice de documentación ([docs/README.md](docs/README.md)) y guía de [contribución](CONTRIBUTING.md).
- README con cifras verificadas, insignias, tabla de normas y estructura del repositorio.

### Paridad con el resto de programas de aprendizaje
- **Gobernanza del repositorio:** `AGENTS.md`, `SECURITY.md`, `SUPPORT.md`, `CODE_OF_CONDUCT.md`, `ROADMAP.md`, `INSTALL.md`, `CITATION.cff`, `TRADEMARKS.md`, `THIRD_PARTY_NOTICES.md`, `LICENSE-CONTENT.md`, `LICENSING_AUDIT.md` y `DATA_LICENSES.md`.
- **Documentación para estudiar y acompañar:** `EMPIEZA-AQUI`, `GUIA-DEL-ESTUDIANTE`, `GUIA-DEL-FORMADOR`, `PREGUNTAS-FRECUENTES`, `PROGRAMA`, `ALCANCE`, `ARQUITECTURA`, `COMPETENCIAS`, `ESTANDARES-DE-EVIDENCIA`, `ETICA` y `VALIDACION`; metodología ampliada.
- **Gobierno curricular:** `GOBERNANZA-CURRICULAR`, `HOJA-DE-RUTA`, `LICENCIAS`, `INTEGRACION-ECOSISTEMA` y `CATALOGO` generado.
- **Datos e índices derivados:** `data/catalog.json`, `data/catalog.csv`, `data/glossary.csv` y un índice por bloque (`clases/Bxx/README.md`), generados por `tools/refresh_indexes.py`.
- **Visor local** sin dependencias (`viewer/`) y publicación en GitHub Pages.
- **Cabecera y pie** de cada `.md` gestionados por `tools/layout.py`; README centrado con insignias, navegación y diagrama.
- **GitHub:** plantillas de issues (corrección, fuente, propuesta curricular) y de pull request, `CODEOWNERS`, Dependabot y flujos de validación (Python 3.10 y 3.12) y Pages.
- **Validación ampliada:** presencia de los documentos requeridos, índices por bloque, derivados y cabeceras al día; 7 pruebas.

### Decisión pendiente
- La licencia del contenido sigue siendo MIT. Otros programas del titular usan CC BY-NC-SA 4.0 para el contenido; cambiarla requiere instrucción explícita ([detalle](docs/LICENCIAS.md)).

### Límites conocidos
- No se ha ejecutado ninguna implementación real.
- Las clases iniciales son semillas, no cursos completos.
- El banco de preguntas es pequeño y no predice resultados de exámenes externos.

<!-- pie:inicio -->
---

### Navegación

| Sección | Enlaces |
|---|---|
| Aprender | [Empieza aquí](docs/EMPIEZA-AQUI.md) · [Malla](MALLA.md) · [Catálogo](docs/CATALOGO.md) · [Rutas](docs/RUTAS.md) · [Guía del estudiante](docs/GUIA-DEL-ESTUDIANTE.md) · [Guía del formador](docs/GUIA-DEL-FORMADOR.md) · [Glosario](docs/GLOSARIO.md) · [Preguntas frecuentes](docs/PREGUNTAS-FRECUENTES.md) |
| Practicar | [Laboratorios](labs/README.md) · [Plantillas](templates/README.md) · [Simulador](simulator/README.md) |
| Referencia | [Programa](docs/PROGRAMA.md) · [Alcance](docs/ALCANCE.md) · [Arquitectura](docs/ARQUITECTURA.md) · [Metodología](docs/METODOLOGIA.md) · [Competencias](docs/COMPETENCIAS.md) · [Estándares de evidencia](docs/ESTANDARES-DE-EVIDENCIA.md) · [Ética](docs/ETICA.md) · [Validación](docs/VALIDACION.md) · [Fuentes](docs/FUENTES.md) · [Repositorios](docs/REPOSITORIOS.md) |
| Proyecto | [Prompt maestro](PROMPT-MAESTRO.md) · [Hoja de ruta](ROADMAP.md) · **Cambios** · [Contribuir](CONTRIBUTING.md) · [Seguridad](SECURITY.md) · [Soporte](SUPPORT.md) · [Código de conducta](CODE_OF_CONDUCT.md) · [Licencias](docs/LICENCIAS.md) · [Instalación](INSTALL.md) |

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](LICENSE); detalle en [Licencias](docs/LICENCIAS.md). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml) · [repositorio](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program)</sub>
