# Plantillas operativas

<!-- portada -->
**Versión 0.1.0 · Actualizado 2026-12-31 · 6 plantillas CSV**

[Inicio](../README.md)

---
<!-- fin-portada -->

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

<!-- pie -->
---

### Navegación

[Inicio](../README.md) · [Malla](../MALLA.md) · [Rutas](../docs/RUTAS.md) · [Metodología](../docs/METODOLOGIA.md) · [Glosario](../docs/GLOSARIO.md) · [Fuentes](../docs/FUENTES.md) · [Repositorios](../docs/REPOSITORIOS.md) · [Laboratorios](../labs/README.md) · **Plantillas** · [Simulador](../simulator/README.md) · [Prompt maestro](../PROMPT-MAESTRO.md) · [Cambios](../CHANGELOG.md)

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](../LICENSE). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml)</sub>
