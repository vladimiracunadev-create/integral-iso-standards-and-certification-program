# Integral ISO Standards and Certification Program

<!-- portada -->
**Versión 0.1.0 · Actualizado 2026-12-31 · Índice general del programa**

---
<!-- fin-portada -->

[![Validación](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml/badge.svg)](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml)
![Versión](https://img.shields.io/badge/versi%C3%B3n-0.1.0-blue)
![Idioma](https://img.shields.io/badge/idioma-espa%C3%B1ol-informational)
![Python](https://img.shields.io/badge/python-3.10%2B-3776AB)
![Dependencias](https://img.shields.io/badge/dependencias-0-brightgreen)
![Licencia](https://img.shields.io/badge/licencia-MIT-green)

Programa de aprendizaje independiente, en español, para **interpretar, implementar, auditar y demostrar competencias** relacionadas con normas ISO, con énfasis en seguridad de la información, inteligencia artificial, arquitectura y servicios TI.

## Resumen en cifras

| Dimensión | Cifra | Estado |
|---|---:|---|
| Bloques temáticos | 16 | Tamaño variable (7 a 13 clases) |
| Clases previstas | 158 | Numeración global 0001–0158 |
| Clases iniciales desarrolladas | 16 | Una por bloque; son semillas, no cursos completos |
| Clases planificadas | 142 | Sin contenido hasta ser revisadas |
| Horas estimadas | 606 | Estimación de diseño, no horas acreditables |
| Laboratorios DEMO | 11 | Datos sintéticos, reproducibles |
| Preguntas originales | 48 | 3 por bloque, con explicación |
| Plantillas CSV | 6 | Para datos ficticios o instancias reales autorizadas |
| Dependencias externas | 0 | Python 3.10+ estándar |

> **Estado honesto:** no se ha ejecutado ninguna implementación real ni se ofrece certificación. Las simulaciones sirven para entrenar el razonamiento, no para acreditar experiencia.

## Normas y familias cubiertas

| Familia | Naturaleza | Bloques principales |
|---|---|---|
| ISO/IEC 27001 | Requisitos del SGSI | B04, B05 |
| ISO/IEC 27005 | Guía de riesgos de seguridad | B06 |
| ISO 31000 | Guía de gestión del riesgo | B03 |
| ISO/IEC 42001 | Requisitos del SGIA | B07, B08 |
| ISO/IEC 27701 | Privacidad (requisitos y orientación) | B09 |
| ISO/IEC 20000-1 | Requisitos de gestión de servicios TI | B10 |
| ISO 22301 | Requisitos de continuidad | B11 |
| ISO/IEC 38500 | Guía de gobierno de TI | B12 |
| ISO 9001 | Requisitos de gestión de calidad | B13 |
| ISO/IEC 25010 | Modelo de calidad de producto | B14 |
| ISO 19011 | Directrices de auditoría | B15 |
| Transversales | Evaluación de la conformidad, sistemas integrados | B01, B02, B16 |

No todas las normas permiten certificar sistemas ni todas ofrecen los mismos esquemas de personas. Ver [Rutas](docs/RUTAS.md).

## Comenzar

1. Clonar: `git clone https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program.git`
2. Leer la [Malla curricular](MALLA.md) y elegir una [ruta](docs/RUTAS.md).
3. Estudiar una [clase inicial](clases/B01/C0001.md) y practicar con un [laboratorio](labs/README.md).
4. Medir avance con el [simulador](simulator/README.md) y registrar evidencia con las [plantillas](templates/README.md).

## Uso

Python 3.10+ sin dependencias externas. Con uv: `uv run python tools/validate.py`. Alternativamente:

```bash
python tools/validate.py
python -m unittest discover -s tests -v
python tools/lab.py labs/cases/seguridad/demo.json
python simulator/quiz.py --blocks B04 B05 --count 6 --practice
```

Los resultados de una simulación no constituyen certificación ni evidencia de experiencia profesional real.

## Estructura del repositorio

| Ruta | Contenido |
|---|---|
| [`clases/`](MALLA.md) | Lecciones iniciales por bloque (`clases/B01/C0001.md` …) |
| [`docs/`](docs/README.md) | Rutas, metodología, glosario, fuentes y repositorios externos |
| [`labs/`](labs/README.md) | 11 casos DEMO con `demo.json` y diagrama SVG |
| [`templates/`](templates/README.md) | Plantillas CSV operativas |
| [`simulator/`](simulator/README.md) | Banco de preguntas y simulador CLI |
| `tools/` | `validate.py` (integridad) y `lab.py` (motor de laboratorios) |
| `tests/` | Pruebas automáticas |
| `curriculum.json` | Manifiesto de bloques, clases, prerrequisitos y estado |

## Navegación

| Documento | Para qué sirve |
|---|---|
| [Malla completa](MALLA.md) | Las 158 clases por bloque y su estado |
| [Rutas profesionales](docs/RUTAS.md) | Qué bloques estudiar según la credencial objetivo |
| [Metodología](docs/METODOLOGIA.md) | Estándar pedagógico de cada clase |
| [Glosario bilingüe](docs/GLOSARIO.md) | Términos ES/EN con explicación sencilla y formal |
| [Fuentes oficiales](docs/FUENTES.md) | Fichas de catálogo y vigilancia de vigencia |
| [Repositorios externos](docs/REPOSITORIOS.md) | Proyectos abiertos de GRC para practicar |
| [Laboratorios](labs/README.md) | Casos DEMO y procedimientos reales autorizados |
| [Plantillas operativas](templates/README.md) | CSV de riesgos, controles, evidencias y hallazgos |
| [Simulador](simulator/README.md) | Preguntas originales y sesiones por bloque |
| [Prompt maestro](PROMPT-MAESTRO.md) | Guía para ampliar el programa sin dañarlo |
| [Contribuir](CONTRIBUTING.md) | Reglas para aportar cambios |
| [Cambios](CHANGELOG.md) | Historial de versiones |

## Licencia y atribución

Código y materiales originales bajo licencia [MIT](LICENSE). Las normas ISO, marcas y contenido referenciado de terceros conservan sus derechos. No se distribuyen normas completas ni se atribuye aval a ISO ni a proveedores.

<!-- pie -->
---

### Navegación

**Inicio** · [Malla](MALLA.md) · [Rutas](docs/RUTAS.md) · [Metodología](docs/METODOLOGIA.md) · [Glosario](docs/GLOSARIO.md) · [Fuentes](docs/FUENTES.md) · [Repositorios](docs/REPOSITORIOS.md) · [Laboratorios](labs/README.md) · [Plantillas](templates/README.md) · [Simulador](simulator/README.md) · [Prompt maestro](PROMPT-MAESTRO.md) · [Cambios](CHANGELOG.md)

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](LICENSE). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml)</sub>
