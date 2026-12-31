# Política de seguridad

<!-- cabecera:inicio -->
<div align="center">

**Integral ISO Standards and Certification Program · 16 bloques · 158 clases · 606 horas**

![Versión](https://img.shields.io/badge/versi%C3%B3n-0.1.0-e67e22?style=flat-square) ![Estado](https://img.shields.io/badge/estado-dise%C3%B1o%20curricular%20preliminar-a16207?style=flat-square) ![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=flat-square)

[🏠 Inicio](README.md) · [👋 Empieza aquí](docs/EMPIEZA-AQUI.md) · [📋 Malla](MALLA.md) · [🧭 Rutas](docs/RUTAS.md) · [🎓 Estudiante](docs/GUIA-DEL-ESTUDIANTE.md) · [🧑‍🏫 Formador](docs/GUIA-DEL-FORMADOR.md) · [📖 Glosario](docs/GLOSARIO.md) · [📚 Fuentes](docs/FUENTES.md) · [🧪 Laboratorios](labs/README.md) · [📝 Simulador](simulator/README.md) · [🤝 Contribuir](CONTRIBUTING.md)

</div>

**Versión 0.1.0 · Actualizado 2026-12-31 · Política de seguridad**

[Inicio](README.md)

---
<!-- cabecera:fin -->

## Alcance

Este repositorio contiene currículo en Markdown/JSON/CSV, herramientas en Python estándar (`tools/`, `simulator/`) y un visor HTML sin dependencias externas. No procesa datos personales ni credenciales, no abre conexiones de red y no ejecuta código de terceros.

## Reportar una vulnerabilidad

Usa **[Report a vulnerability](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/security/advisories/new)** (aviso privado de seguridad de GitHub). No abras un issue público para fallas de seguridad. Indica archivo, versión o commit, pasos para reproducir e impacto.

## Seguridad del contenido

Un error de contenido que pueda inducir a una decisión dañina se trata con la misma prioridad que una vulnerabilidad. Ejemplos:

- Una instrucción de laboratorio que lleve a **subir datos reales, personales o secretos** a un servicio externo.
- Un procedimiento que sugiera **acceder a sistemas reales sin autorización**.
- Una afirmación que presente el programa, una simulación o un puntaje como **certificación, acreditación o experiencia profesional** acreditable.
- Un texto que **reproduzca material protegido** (normas completas, dumps de examen).

Repórtalo de forma privada por el mismo canal o con la plantilla *Corrección* marcando «riesgo de seguridad».

## Datos en laboratorios y plantillas

Los casos DEMO usan datos **sintéticos**. En una instancia real: autorización formal, acceso mínimo, repositorio privado, minimización de datos personales, revisión humana y aprobación de los responsables. No incluyas secretos en `demo.json`, CSV ni pruebas; el flujo de CI no usa secretos.

## Versiones soportadas

| Versión | Soporte |
|---|---|
| 0.1.x | ✅ |

<!-- pie:inicio -->
---

### Navegación

| Sección | Enlaces |
|---|---|
| Aprender | [Empieza aquí](docs/EMPIEZA-AQUI.md) · [Malla](MALLA.md) · [Catálogo](docs/CATALOGO.md) · [Rutas](docs/RUTAS.md) · [Guía del estudiante](docs/GUIA-DEL-ESTUDIANTE.md) · [Guía del formador](docs/GUIA-DEL-FORMADOR.md) · [Glosario](docs/GLOSARIO.md) · [Preguntas frecuentes](docs/PREGUNTAS-FRECUENTES.md) |
| Practicar | [Laboratorios](labs/README.md) · [Plantillas](templates/README.md) · [Simulador](simulator/README.md) |
| Referencia | [Programa](docs/PROGRAMA.md) · [Alcance](docs/ALCANCE.md) · [Arquitectura](docs/ARQUITECTURA.md) · [Metodología](docs/METODOLOGIA.md) · [Competencias](docs/COMPETENCIAS.md) · [Estándares de evidencia](docs/ESTANDARES-DE-EVIDENCIA.md) · [Ética](docs/ETICA.md) · [Validación](docs/VALIDACION.md) · [Fuentes](docs/FUENTES.md) · [Repositorios](docs/REPOSITORIOS.md) |
| Proyecto | [Prompt maestro](PROMPT-MAESTRO.md) · [Hoja de ruta](ROADMAP.md) · [Cambios](CHANGELOG.md) · [Contribuir](CONTRIBUTING.md) · **Seguridad** · [Soporte](SUPPORT.md) · [Código de conducta](CODE_OF_CONDUCT.md) · [Licencias](docs/LICENCIAS.md) · [Instalación](INSTALL.md) |

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](LICENSE); detalle en [Licencias](docs/LICENCIAS.md). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml) · [repositorio](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program)</sub>
