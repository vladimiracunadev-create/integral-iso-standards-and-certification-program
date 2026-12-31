# Instrucciones para agentes de desarrollo

<!-- cabecera:inicio -->
<div align="center">

**Integral ISO Standards and Certification Program · 16 bloques · 158 clases · 606 horas**

![Versión](https://img.shields.io/badge/versi%C3%B3n-0.1.0-e67e22?style=flat-square) ![Estado](https://img.shields.io/badge/estado-dise%C3%B1o%20curricular%20preliminar-a16207?style=flat-square) ![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=flat-square)

[🏠 Inicio](README.md) · [👋 Empieza aquí](docs/EMPIEZA-AQUI.md) · [📋 Malla](MALLA.md) · [🧭 Rutas](docs/RUTAS.md) · [🎓 Estudiante](docs/GUIA-DEL-ESTUDIANTE.md) · [🧑‍🏫 Formador](docs/GUIA-DEL-FORMADOR.md) · [📖 Glosario](docs/GLOSARIO.md) · [📚 Fuentes](docs/FUENTES.md) · [🧪 Laboratorios](labs/README.md) · [📝 Simulador](simulator/README.md) · [🤝 Contribuir](CONTRIBUTING.md)

</div>

**Versión 0.1.0 · Actualizado 2026-12-31 · Reglas para agentes de desarrollo**

[Inicio](README.md)

---
<!-- cabecera:fin -->

## Lectura previa obligatoria

Lee, en este orden: [README](README.md), [PROMPT-MAESTRO](PROMPT-MAESTRO.md), [metodología](docs/METODOLOGIA.md), [gobernanza curricular](docs/GOBERNANZA-CURRICULAR.md), `curriculum.json`, [MALLA](MALLA.md), `docs/`, `labs/`, `simulator/`, `tests/` y [CHANGELOG](CHANGELOG.md). Inspecciona el estado real del repositorio antes de proponer cambios.

## Reglas que no se negocian

| Regla | Qué significa |
|---|---|
| Numeración global | Las clases son C0001…C0158 y los bloques tienen tamaño variable; no se renumera sin migración integral y registro de IDs |
| Estado honesto | Una clase pasa a `desarrollada-inicial` solo si su contenido existe y fue revisado; planificada no es desarrollada |
| Sin texto protegido | No copiar normas, tablas de controles propietarias ni preguntas de exámenes reales |
| Nada inventado | Si el texto autorizado no está accesible, no inventar requisitos ni identificadores de cláusulas |
| Sin promesas de certificación | No afirmar que el programa certifica, acredita ni equivale a un examen oficial |
| Datos sintéticos | Los laboratorios y plantillas usan datos ficticios; una instancia real exige autorización, privacidad y revisión humana |
| Licencia | No cambiar la licencia sin instrucción explícita del titular |
| Versión | Mantener 0.1.0 hasta una instrucción explícita de release |

## Flujo por lote

1. Inventario del estado real, brechas y objetivos.
2. Plan con archivos nuevos o modificados y riesgos de consistencia.
3. Una unidad verificable con contenido, evidencia, ejercicios y pruebas.
4. Regenerar derivados y validar:

```bash
python tools/refresh_indexes.py
python tools/layout.py
python tools/validate.py
python -m unittest discover -s tests -v
```

5. Actualizar manifiesto, malla, README y changelog; informar contenido real, pendientes, límites y evidencia de prueba.

## Archivos derivados

No editar a mano `data/`, `viewer/catalog.js`, `docs/CATALOGO.md` ni `clases/Bxx/README.md`: se regeneran con `tools/refresh_indexes.py`. La cabecera y el pie de cada `.md` los gestiona `tools/layout.py`.

Las normas de seguridad, privacidad, propiedad intelectual y evidencia prevalecen sobre las metas de cantidad.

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
