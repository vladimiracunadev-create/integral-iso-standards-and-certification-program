# Licencias de datos

<!-- cabecera:inicio -->
<div align="center">

**Integral ISO Standards and Certification Program · 16 bloques · 158 clases · 606 horas**

![Versión](https://img.shields.io/badge/versi%C3%B3n-0.1.0-e67e22?style=flat-square) ![Estado](https://img.shields.io/badge/estado-dise%C3%B1o%20curricular%20preliminar-a16207?style=flat-square) ![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=flat-square)

[🏠 Inicio](README.md) · [👋 Empieza aquí](docs/EMPIEZA-AQUI.md) · [📋 Malla](MALLA.md) · [🧭 Rutas](docs/RUTAS.md) · [🎓 Estudiante](docs/GUIA-DEL-ESTUDIANTE.md) · [🧑‍🏫 Formador](docs/GUIA-DEL-FORMADOR.md) · [📖 Glosario](docs/GLOSARIO.md) · [📚 Fuentes](docs/FUENTES.md) · [🧪 Laboratorios](labs/README.md) · [📝 Simulador](simulator/README.md) · [🤝 Contribuir](CONTRIBUTING.md)

</div>

**Versión 0.1.0 · Actualizado 2026-12-31 · Licencias de datos**

[Inicio](README.md)

---
<!-- cabecera:fin -->

Inventario a **31 de diciembre de 2026**. Todos los datos del repositorio son **sintéticos u originales**; ninguno describe a una persona ni a una organización real.

## Datos incluidos

| Archivo | Origen | Contenido | Tratamiento |
|---|---|---|---|
| `curriculum.json` | Escrito para el programa | Bloques, clases, prerrequisitos y estado | Original, MIT |
| `data/catalog.json`, `data/catalog.csv`, `data/glossary.csv` | Derivado con `tools/refresh_indexes.py` | Catálogo y glosario | Derivado, MIT |
| `labs/cases/*/demo.json` | Escrito para el programa | 11 casos con organizaciones, riesgos, controles y evidencia ficticios | Original, MIT |
| `simulator/questions.json` | Escrito para el programa | 48 preguntas con explicación | Original, MIT |
| `templates/*.csv` | Escrito para el programa | Solo encabezados | Original, MIT |

No se versiona ningún dataset de terceros.

## Regla para incorporar datos

1. Indicar origen, licencia y fecha de consulta antes de incluirlos.
2. Preferir datos sintéticos rotulados como tales.
3. No incorporar datos personales, secretos ni evidencia de una organización real.
4. Si un dato real es imprescindible, mantenerlo fuera del repositorio público y documentar el procedimiento autorizado.
5. Registrar el cambio en la [auditoría de licencias](LICENSING_AUDIT.md).

Ver [avisos de terceros](THIRD_PARTY_NOTICES.md).

<!-- pie:inicio -->
---

### Navegación

| Sección | Enlaces |
|---|---|
| Aprender | [Empieza aquí](docs/EMPIEZA-AQUI.md) · [Malla](MALLA.md) · [Catálogo](docs/CATALOGO.md) · [Rutas](docs/RUTAS.md) · [Guía del estudiante](docs/GUIA-DEL-ESTUDIANTE.md) · [Guía del formador](docs/GUIA-DEL-FORMADOR.md) · [Glosario](docs/GLOSARIO.md) · [Preguntas frecuentes](docs/PREGUNTAS-FRECUENTES.md) |
| Practicar | [Laboratorios](labs/README.md) · [Plantillas](templates/README.md) · [Simulador](simulator/README.md) |
| Referencia | [Programa](docs/PROGRAMA.md) · [Alcance](docs/ALCANCE.md) · [Arquitectura](docs/ARQUITECTURA.md) · [Metodología](docs/METODOLOGIA.md) · [Competencias](docs/COMPETENCIAS.md) · [Estándares de evidencia](docs/ESTANDARES-DE-EVIDENCIA.md) · [Ética](docs/ETICA.md) · [Validación](docs/VALIDACION.md) · [Fuentes](docs/FUENTES.md) · [Repositorios](docs/REPOSITORIOS.md) |
| Proyecto | [Prompt maestro](PROMPT-MAESTRO.md) · [Hoja de ruta](ROADMAP.md) · [Cambios](CHANGELOG.md) · [Contribuir](CONTRIBUTING.md) · [Seguridad](SECURITY.md) · [Soporte](SUPPORT.md) · [Código de conducta](CODE_OF_CONDUCT.md) · [Licencias](docs/LICENCIAS.md) · [Instalación](INSTALL.md) |

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](LICENSE); detalle en [Licencias](docs/LICENCIAS.md). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml) · [repositorio](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program)</sub>
