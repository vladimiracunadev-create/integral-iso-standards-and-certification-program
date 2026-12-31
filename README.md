# Integral ISO Standards and Certification Program

<div align="center">

## **16 bloques · 158 clases previstas · 11 laboratorios DEMO · 48 preguntas originales**

**De entender qué es una certificación a implementar, auditar y demostrar competencias en normas ISO: un programa de aprendizaje independiente, en español.**
Seguridad de la información, IA, privacidad, servicios TI, continuidad, gobierno, calidad, auditoría y sistemas integrados.

[![Validación](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml/badge.svg)](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml)

[![Versión](https://img.shields.io/badge/versi%C3%B3n-0.1.0-e67e22?style=for-the-badge)](CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-158%20%C2%B7%2016%20bloques-15803d?style=for-the-badge)](docs/CATALOGO.md)
[![Estado](https://img.shields.io/badge/estado-dise%C3%B1o%20curricular%20preliminar-a16207?style=for-the-badge)](#-estado-honesto)
[![Idioma](https://img.shields.io/badge/idioma-espa%C3%B1ol-7c3aed?style=for-the-badge)](docs/RUTAS.md)
[![Python](https://img.shields.io/badge/python-3.10%2B%20sin%20dependencias-3776ab?style=for-the-badge)](INSTALL.md)
[![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=for-the-badge)](LICENSE)

[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[📋 Malla](MALLA.md) ·
[🗺️ Catálogo](docs/CATALOGO.md) ·
[🧭 Rutas](docs/RUTAS.md) ·
[🎓 Guía del estudiante](docs/GUIA-DEL-ESTUDIANTE.md) ·
[🧑‍🏫 Guía del formador](docs/GUIA-DEL-FORMADOR.md) ·
[📖 Glosario](docs/GLOSARIO.md) ·
[📚 Fuentes](docs/FUENTES.md) ·
[🧪 Laboratorios](labs/README.md) ·
[📝 Simulador](simulator/README.md) ·
[🖥️ Visor](https://vladimiracunadev-create.github.io/integral-iso-standards-and-certification-program/) ·
[❓ Preguntas frecuentes](docs/PREGUNTAS-FRECUENTES.md) ·
[🛣️ Roadmap](ROADMAP.md) ·
[🤝 Contribuir](CONTRIBUTING.md)

</div>

---

> [!IMPORTANT]
> Es un programa de **aprendizaje y autoestudio**. **No certifica, no acredita y no equivale a un examen oficial.** ISO no emite certificados. Las horas de estudio o simulación no son experiencia profesional acreditable. Ver [alcance](docs/ALCANCE.md) y [ética](docs/ETICA.md).

> [!NOTE]
> <a id="-estado-honesto"></a>**Estado honesto (2026-12-31):** la malla está diseñada —16 bloques y 158 clases con identificadores globales estables y prerrequisitos— dentro de la versión **0.1.0 preliminar**. Hay **16 clases iniciales desarrolladas** (una por bloque, son semillas, no cursos completos) y **142 planificadas**. No se ha ejecutado ninguna implementación real. Ver [hoja de ruta](ROADMAP.md).

## 🎯 Qué es

Un programa para **personas que necesitan entender, implementar o auditar normas ISO** —y distinguir con claridad qué certifica un organismo, qué acredita otro y qué credencial personal existe—, con teoría, ejercicios, laboratorios y evaluaciones **originales**.

| Rasgo | Cómo se aplica |
|---|---|
| 🧭 **Selectivo** | 11 rutas por norma: nadie necesita las 158 clases |
| 🔎 **Verificable** | Fuentes oficiales con fecha de consulta; nada se afirma sin evidencia |
| 🧪 **Práctico** | 11 laboratorios DEMO con datos sintéticos y procedimiento real autorizado, no ejecutado |
| ⚖️ **Honesto** | Separa requisito, guía, ejemplo e interpretación; planificada no es desarrollada |
| 🔌 **Sin dependencias** | Python 3.10+ estándar; visor local sin servidor ni Internet |
| 🇨🇱 **Situado** | Contexto chileno (INN, NCh) con referencias internacionales |

## 📜 Reglas que no se negocian

| Regla | Qué significa |
|---|---|
| 🔢 Numeración global | C0001…C0158; bloques de tamaño variable; sin renumerar sin migración |
| 🚫 Nada inventado | Sin texto autorizado accesible, no se inventan requisitos ni cláusulas |
| 📕 Sin texto protegido | No se copian normas ni preguntas reales de examen |
| ✅ Esquema ≠ desarrollo | Una ficha o semilla no es una clase concluida |
| 🔒 Datos sintéticos | Una instancia real exige autorización, privacidad y revisión humana |

Las reglas completas están en [AGENTS.md](AGENTS.md), la [metodología](docs/METODOLOGIA.md) y la [gobernanza curricular](docs/GOBERNANZA-CURRICULAR.md).

## 🗺️ Cómo se organiza

```mermaid
flowchart LR
    A["Fundamentos<br/>B01–B03"] --> B["Seguridad y riesgo<br/>B04–B06"]
    A --> C["IA y privacidad<br/>B07–B09"]
    A --> D["Servicios, continuidad y gobierno<br/>B10–B12"]
    A --> E["Calidad<br/>B13–B14"]
    B --> F["Auditoría e integración<br/>B15–B16"]
    C --> F
    D --> F
    E --> F
```

### 📘 Los 16 bloques

Cada enlace abre el índice del bloque con sus clases.

| Bloque | Tema | Referencia | Clases | Horas |
|---|---|---|---:|---:|
| B01 | [Fundamentos de normalización y certificación](clases/B01/README.md) | ISO / evaluación de la conformidad | 7 | 21 |
| B02 | [Sistemas de gestión e implementación](clases/B02/README.md) | Estructura armonizada / PDCA | 10 | 30 |
| B03 | [Gestión de riesgos](clases/B03/README.md) | ISO 31000:2018 | 9 | 27 |
| B04 | [Seguridad de la información: fundamentos](clases/B04/README.md) | ISO/IEC 27001:2022 / 27002 | 10 | 40 |
| B05 | [Seguridad de la información: implementación y liderazgo](clases/B05/README.md) | ISO/IEC 27001:2022 | 12 | 48 |
| B06 | [Riesgo de seguridad avanzado](clases/B06/README.md) | ISO/IEC 27005:2022 | 8 | 32 |
| B07 | [Gobernanza de IA: fundamentos](clases/B07/README.md) | ISO/IEC 42001:2023 | 9 | 36 |
| B08 | [Gobernanza de IA: implementación y auditoría](clases/B08/README.md) | ISO/IEC 42001:2023 | 12 | 48 |
| B09 | [Privacidad](clases/B09/README.md) | ISO/IEC 27701:2025 | 9 | 36 |
| B10 | [Gestión de servicios TI](clases/B10/README.md) | ISO/IEC 20000-1:2018 | 10 | 40 |
| B11 | [Continuidad y resiliencia](clases/B11/README.md) | ISO 22301:2019 | 9 | 36 |
| B12 | [Gobierno de TI](clases/B12/README.md) | ISO/IEC 38500:2024 | 8 | 32 |
| B13 | [Gestión de calidad](clases/B13/README.md) | ISO 9001:2026 | 11 | 44 |
| B14 | [Calidad de software y arquitectura](clases/B14/README.md) | ISO/IEC 25010:2023 / SQuaRE | 9 | 36 |
| B15 | [Auditoría de sistemas de gestión](clases/B15/README.md) | ISO 19011:2026 / ISO/IEC 17021-1:2015 | 13 | 52 |
| B16 | [Sistemas integrados, automatización y certificación](clases/B16/README.md) | GRC / ISO / esquemas de personas | 12 | 48 |
| | **Total** | | **158** | **606** |

El listado completo está en el [catálogo](docs/CATALOGO.md) y los datos estructurados en [catalog.json](data/catalog.json) · [catalog.csv](data/catalog.csv).

## 🧭 Rutas por norma

Orientaciones educativas, no acreditaciones. Detalle y bloques por ruta en [RUTAS.md](docs/RUTAS.md).

| Norma o familia | Naturaleza | Bloques |
|---|---|:-:|
| ISO/IEC 27001 | Requisitos del SGSI | 8 |
| ISO/IEC 42001 | Requisitos del SGIA | 7 |
| ISO 9001 | Requisitos SGC | 6 |
| ISO/IEC 20000-1 | Requisitos SGSTI | 6 |
| ISO 22301 | Requisitos continuidad | 6 |
| ISO/IEC 27701 | Requisitos y orientación SG privacidad | 9 |
| ISO 31000 | Guía | 4 |
| ISO/IEC 27005 | Guía | 4 |
| ISO/IEC 38500 | Guía | 5 |
| ISO/IEC 25010 | Modelo de calidad | 3 |
| ISO 19011 | Directrices de auditoría | 1 |

## 🚀 Comenzar

1. **[Empieza aquí](docs/EMPIEZA-AQUI.md)**: elige tu perfil y tu primera clase.
2. Estudia la clase inicial y practica con un [laboratorio](labs/README.md).
3. Registra evidencia con las [plantillas](templates/README.md) y mídete con el [simulador](simulator/README.md).

```bash
git clone https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program.git
cd integral-iso-standards-and-certification-program
python tools/validate.py
```

Más detalle en [INSTALL.md](INSTALL.md). Para leer no necesitas instalar nada.

## 🧪 Verificación

```bash
python tools/validate.py                 # integridad: clases, enlaces, preguntas, derivados
python -m unittest discover -s tests -v  # pruebas
python tools/refresh_indexes.py          # regenera solo índices derivados
python tools/layout.py                   # cabecera y pie de los .md
python tools/lab.py labs/cases/seguridad/demo.json
python simulator/quiz.py --blocks B04 B05 --count 6 --practice
```

La [integración continua](.github/workflows/validate.yml) repite la validación en cada cambio. Los resultados de una simulación no constituyen certificación ni experiencia profesional real.

## 📂 Estructura

```text
clases/B01…B16/   clases desarrolladas e índice de cada bloque
docs/             guías, metodología, competencias, evidencia, ética, fuentes, licencias
labs/             11 casos DEMO (README, demo.json, flujo.svg)
templates/        6 plantillas CSV
simulator/        banco de 48 preguntas y simulador CLI
data/             catálogo JSON/CSV y glosario (generados)
viewer/           visor local sin dependencias
tools/            validate · lab · refresh_indexes · layout
tests/            pruebas con unittest
curriculum.json   manifiesto canónico de bloques y clases
```

## 🔗 Programas relacionados

Este programa es autónomo y se conecta de forma conceptual con otros programas del mismo autor (aprendizaje e investigación con IA, estudios jurídicos, datos). Ver [integración del ecosistema](docs/INTEGRACION-ECOSISTEMA.md).

## 🤝 Contribuir, soporte y licencias

- [Cómo contribuir](CONTRIBUTING.md) · [Código de conducta](CODE_OF_CONDUCT.md) · [Soporte](SUPPORT.md) · [Seguridad](SECURITY.md)
- [Citar este programa](CITATION.cff) · [Avisos de terceros](THIRD_PARTY_NOTICES.md) · [Marcas](TRADEMARKS.md)
- [Auditoría de licencias](LICENSING_AUDIT.md) · [Licencias de datos](DATA_LICENSES.md) · [Licencia del contenido](LICENSE-CONTENT.md)
- **Código y materiales originales:** [MIT](LICENSE). Las normas ISO, marcas y contenido de terceros conservan sus derechos; no se distribuyen normas completas ni se atribuye aval a ISO ni a proveedores.

© 2026 Vladimir Acuña.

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
