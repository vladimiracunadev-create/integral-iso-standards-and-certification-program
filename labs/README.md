# Laboratorios

<!-- portada -->
**Versión 0.1.0 · Actualizado 2026-12-31 · 11 laboratorios DEMO**

[Inicio](../README.md)

---
<!-- fin-portada -->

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

<!-- pie -->
---

### Navegación

[Inicio](../README.md) · [Malla](../MALLA.md) · [Rutas](../docs/RUTAS.md) · [Metodología](../docs/METODOLOGIA.md) · [Glosario](../docs/GLOSARIO.md) · [Fuentes](../docs/FUENTES.md) · [Repositorios](../docs/REPOSITORIOS.md) · **Laboratorios** · [Plantillas](../templates/README.md) · [Simulador](../simulator/README.md) · [Prompt maestro](../PROMPT-MAESTRO.md) · [Cambios](../CHANGELOG.md)

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](../LICENSE). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml)</sub>
