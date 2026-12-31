# Laboratorios

<!-- cabecera:inicio -->
<div align="center">

**Integral ISO Standards and Certification Program · 16 bloques · 158 clases · 606 horas**

![Versión](https://img.shields.io/badge/versi%C3%B3n-0.1.0-e67e22?style=flat-square) ![Estado](https://img.shields.io/badge/estado-dise%C3%B1o%20curricular%20preliminar-a16207?style=flat-square) ![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=flat-square)

[🏠 Inicio](../README.md) · [👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) · [📋 Malla](../MALLA.md) · [🧭 Rutas](../docs/RUTAS.md) · [🎓 Estudiante](../docs/GUIA-DEL-ESTUDIANTE.md) · [🧑‍🏫 Formador](../docs/GUIA-DEL-FORMADOR.md) · [📖 Glosario](../docs/GLOSARIO.md) · [📚 Fuentes](../docs/FUENTES.md) · [📝 Simulador](../simulator/README.md) · [🤝 Contribuir](../CONTRIBUTING.md)

</div>

**Versión 0.1.0 · Actualizado 2026-12-31 · 11 laboratorios DEMO**

[Inicio](../README.md)

---
<!-- cabecera:fin -->

## Qué contienen

11 DEMO reproducibles con datos sintéticos y procedimientos separados para uso real autorizado. El motor calcula trazabilidad y puntuaciones didácticas; no determina conformidad ISO. Cada caso contiene diagrama SVG original y entregables.

## Casos

- [AulaNube: plataforma educativa ficticia — ISO/IEC 27001](cases/seguridad/README.md)
- [DatosSur: operador de datos ficticio — ISO 31000 / ISO/IEC 27005](cases/riesgos/README.md)
- [AsistenteCiudadano ficticio — ISO/IEC 42001](cases/ia/README.md)
- [PortalPersonas ficticio — ISO/IEC 27701](cases/privacidad/README.md)
- [MesaTI ficticia — ISO/IEC 20000-1](cases/servicios/README.md)
- [PagoSur ficticio — ISO 22301](cases/continuidad/README.md)
- [DirectorioTech ficticio — ISO/IEC 38500](cases/gobierno/README.md)
- [ReportesSur ficticio — ISO 9001](cases/calidad/README.md)
- [PortalEscolar ficticio — ISO/IEC 25010](cases/software/README.md)
- [Auditoría interna ficticia de SaaS — ISO 19011](cases/auditoria/README.md)
- [Mar de Datos: empresa SaaS ficticia — ISO 9001 / 27001 / 42001](cases/integrado/README.md)

## Cómo ejecutar un caso

```bash
python tools/lab.py labs/cases/seguridad/demo.json --out /tmp/seguridad-report.json
```

Cada caso incluye `README.md` (contexto, DEMO reproducible, procedimiento real no ejecutado, entregables y evaluación), `demo.json` (datos sintéticos) y `flujo.svg` (diagrama original).

<!-- pie:inicio -->
---

### Navegación

| Sección | Enlaces |
|---|---|
| Aprender | [Empieza aquí](../docs/EMPIEZA-AQUI.md) · [Malla](../MALLA.md) · [Catálogo](../docs/CATALOGO.md) · [Rutas](../docs/RUTAS.md) · [Guía del estudiante](../docs/GUIA-DEL-ESTUDIANTE.md) · [Guía del formador](../docs/GUIA-DEL-FORMADOR.md) · [Glosario](../docs/GLOSARIO.md) · [Preguntas frecuentes](../docs/PREGUNTAS-FRECUENTES.md) |
| Practicar | **Laboratorios** · [Plantillas](../templates/README.md) · [Simulador](../simulator/README.md) |
| Referencia | [Programa](../docs/PROGRAMA.md) · [Alcance](../docs/ALCANCE.md) · [Arquitectura](../docs/ARQUITECTURA.md) · [Metodología](../docs/METODOLOGIA.md) · [Competencias](../docs/COMPETENCIAS.md) · [Estándares de evidencia](../docs/ESTANDARES-DE-EVIDENCIA.md) · [Ética](../docs/ETICA.md) · [Validación](../docs/VALIDACION.md) · [Fuentes](../docs/FUENTES.md) · [Repositorios](../docs/REPOSITORIOS.md) |
| Proyecto | [Prompt maestro](../PROMPT-MAESTRO.md) · [Hoja de ruta](../ROADMAP.md) · [Cambios](../CHANGELOG.md) · [Contribuir](../CONTRIBUTING.md) · [Seguridad](../SECURITY.md) · [Soporte](../SUPPORT.md) · [Código de conducta](../CODE_OF_CONDUCT.md) · [Licencias](../docs/LICENCIAS.md) · [Instalación](../INSTALL.md) |

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](../LICENSE); detalle en [Licencias](../docs/LICENCIAS.md). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml) · [repositorio](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program)</sub>
