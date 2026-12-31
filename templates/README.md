# Plantillas operativas

<!-- cabecera:inicio -->
<div align="center">

**Integral ISO Standards and Certification Program · 16 bloques · 158 clases · 606 horas**

![Versión](https://img.shields.io/badge/versi%C3%B3n-0.1.0-e67e22?style=flat-square) ![Estado](https://img.shields.io/badge/estado-dise%C3%B1o%20curricular%20preliminar-a16207?style=flat-square) ![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=flat-square)

[🏠 Inicio](../README.md) · [👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) · [📋 Malla](../MALLA.md) · [🧭 Rutas](../docs/RUTAS.md) · [🎓 Estudiante](../docs/GUIA-DEL-ESTUDIANTE.md) · [🧑‍🏫 Formador](../docs/GUIA-DEL-FORMADOR.md) · [📖 Glosario](../docs/GLOSARIO.md) · [📚 Fuentes](../docs/FUENTES.md) · [🧪 Laboratorios](../labs/README.md) · [📝 Simulador](../simulator/README.md) · [🤝 Contribuir](../CONTRIBUTING.md)

</div>

**Versión 0.1.0 · Actualizado 2026-12-31 · 6 plantillas CSV**

[Inicio](../README.md)

---
<!-- cabecera:fin -->

## Propósito

CSV originales de trabajo. Completar con **datos ficticios** para DEMO; en un proyecto real, usar un repositorio protegido y no incluir información personal innecesaria.

## Catálogo

| Plantilla | Para qué sirve | Campos clave |
|---|---|---|
| [registro-riesgos.csv](registro-riesgos.csv) | Registrar escenarios de riesgo y su tratamiento | `risk_id`, `escenario`, `probabilidad`, `impacto`, `residual`, `aceptado_por` |
| [matriz-controles.csv](matriz-controles.csv) | Relacionar criterios, controles y pruebas | `control_id`, `aplicabilidad`, `justificacion`, `evidencia_id`, `estado` |
| [registro-evidencias.csv](registro-evidencias.csv) | Mantener la cadena de evidencia | `evidence_id`, `fuente`, `hash_sha256`, `restriccion_acceso`, `revisor` |
| [hallazgos.csv](hallazgos.csv) | Documentar hallazgos y su cierre | `finding_id`, `criterio`, `hecho`, `clasificacion`, `verificacion_cierre` |
| [plan-certificacion.csv](plan-certificacion.csv) | Planificar credenciales personales | `norma`, `edicion`, `proveedor`, `requisitos_experiencia`, `fecha_verificacion` |
| [experiencia-profesional.csv](experiencia-profesional.csv) | Registrar experiencia real verificable | `actividad_id`, `horas_reales`, `supervisor`, `autorizacion`, `validacion_emisor` |

## Reglas de uso

1. Los criterios de norma deben consultarse en su texto autorizado; no se transcriben aquí.
2. Las horas de estudio o simulación **no** equivalen a experiencia certificable: usar `experiencia-profesional.csv` solo para actividad real, autorizada y validable.
3. Cada evidencia lleva responsable, fecha, restricción de acceso y revisor distinto de quien la produjo.
4. Un valor desconocido no es cero ni demuestra conformidad.

<!-- pie:inicio -->
---

### Navegación

| Sección | Enlaces |
|---|---|
| Aprender | [Empieza aquí](../docs/EMPIEZA-AQUI.md) · [Malla](../MALLA.md) · [Catálogo](../docs/CATALOGO.md) · [Rutas](../docs/RUTAS.md) · [Guía del estudiante](../docs/GUIA-DEL-ESTUDIANTE.md) · [Guía del formador](../docs/GUIA-DEL-FORMADOR.md) · [Glosario](../docs/GLOSARIO.md) · [Preguntas frecuentes](../docs/PREGUNTAS-FRECUENTES.md) |
| Practicar | [Laboratorios](../labs/README.md) · **Plantillas** · [Simulador](../simulator/README.md) |
| Referencia | [Programa](../docs/PROGRAMA.md) · [Alcance](../docs/ALCANCE.md) · [Arquitectura](../docs/ARQUITECTURA.md) · [Metodología](../docs/METODOLOGIA.md) · [Competencias](../docs/COMPETENCIAS.md) · [Estándares de evidencia](../docs/ESTANDARES-DE-EVIDENCIA.md) · [Ética](../docs/ETICA.md) · [Validación](../docs/VALIDACION.md) · [Fuentes](../docs/FUENTES.md) · [Repositorios](../docs/REPOSITORIOS.md) |
| Proyecto | [Prompt maestro](../PROMPT-MAESTRO.md) · [Hoja de ruta](../ROADMAP.md) · [Cambios](../CHANGELOG.md) · [Contribuir](../CONTRIBUTING.md) · [Seguridad](../SECURITY.md) · [Soporte](../SUPPORT.md) · [Código de conducta](../CODE_OF_CONDUCT.md) · [Licencias](../docs/LICENCIAS.md) · [Instalación](../INSTALL.md) |

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](../LICENSE); detalle en [Licencias](../docs/LICENCIAS.md). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml) · [repositorio](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program)</sub>
