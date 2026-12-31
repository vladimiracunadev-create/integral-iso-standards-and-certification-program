# Gobernanza curricular y evolución

<!-- cabecera:inicio -->
<div align="center">

**Integral ISO Standards and Certification Program · 16 bloques · 158 clases · 606 horas**

![Versión](https://img.shields.io/badge/versi%C3%B3n-0.1.0-e67e22?style=flat-square) ![Estado](https://img.shields.io/badge/estado-dise%C3%B1o%20curricular%20preliminar-a16207?style=flat-square) ![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=flat-square)

[🏠 Inicio](../README.md) · [👋 Empieza aquí](EMPIEZA-AQUI.md) · [📋 Malla](../MALLA.md) · [🧭 Rutas](RUTAS.md) · [🎓 Estudiante](GUIA-DEL-ESTUDIANTE.md) · [🧑‍🏫 Formador](GUIA-DEL-FORMADOR.md) · [📖 Glosario](GLOSARIO.md) · [📚 Fuentes](FUENTES.md) · [🧪 Laboratorios](../labs/README.md) · [📝 Simulador](../simulator/README.md) · [🤝 Contribuir](../CONTRIBUTING.md)

</div>

**Versión 0.1.0 · Actualizado 2026-12-31 · Reglas de evolución del currículo**

[Inicio](../README.md) › [Documentación](README.md)

---
<!-- cabecera:fin -->

## Fuente canónica y derivados

| Elemento | Archivo | Quién lo edita |
|---|---|---|
| Bloques, clases, prerrequisitos, estado | `curriculum.json` | Persona, de forma explícita |
| Rutas, glosario, fuentes | `docs/RUTAS.md`, `docs/GLOSARIO.md`, `docs/FUENTES.md` | Persona |
| Texto de cada clase | `clases/Bxx/Cnnnn.md` | Persona |
| Catálogo, CSV, datos del visor, índices de bloque | `data/`, `viewer/catalog.js`, `docs/CATALOGO.md`, `clases/Bxx/README.md` | **Generados** con `tools/refresh_indexes.py` |
| Cabecera y pie de cada `.md` | Marcas `cabecera` y `pie` | **Generados** con `tools/layout.py` |

## Reglas de numeración

- Las clases son **globales y consecutivas** (C0001…C0158). Cada bloque ocupa un rango contiguo y su tamaño es variable (7 a 13 clases), según la profundidad del tema.
- El identificador local `Bxx-Cyy` del catálogo es una vista derivada de la posición dentro del bloque; el identificador estable es el global.
- No crear huecos ni duplicar números. No reutilizar el ID de una clase retirada.

## Cambios estructurales

1. Añadir contenido en el bloque que le corresponde; no crear bloques por conveniencia técnica.
2. Si una incorporación o un movimiento obliga a reordenar, hacer una **migración integral**: actualizar malla, archivos, prerrequisitos, rutas, glosario, pruebas y enlaces.
3. Registrar una **tabla de migración** (ID anterior → ID nuevo, ruta anterior → ruta nueva, fecha, enlaces afectados, pruebas) en el changelog.
4. No cambiar automáticamente texto ya desarrollado para actualizar metadatos; preferir modificaciones puntuales y revisar las diferencias.

## Ciclo de cada lote

1. Inventario, análisis de brechas, plan y criterios de aceptación.
2. Desarrollo de una unidad verificable.
3. `python tools/refresh_indexes.py`, `python tools/layout.py`, `python tools/validate.py` y `python -m unittest discover -s tests -v`.
4. Actualizar changelog, estados, evidencias y métricas reales.

## Fuentes y vigencia

Las fuentes de [Fuentes](FUENTES.md) son puntos de partida. Antes de respaldar una afirmación o una auditoría real hay que obtener la edición y las enmiendas autorizadas, y registrar fecha de vigencia y trazabilidad en las referencias de cada clase.

<!-- pie:inicio -->
---

### Navegación

| Sección | Enlaces |
|---|---|
| Aprender | [Empieza aquí](EMPIEZA-AQUI.md) · [Malla](../MALLA.md) · [Catálogo](CATALOGO.md) · [Rutas](RUTAS.md) · [Guía del estudiante](GUIA-DEL-ESTUDIANTE.md) · [Guía del formador](GUIA-DEL-FORMADOR.md) · [Glosario](GLOSARIO.md) · [Preguntas frecuentes](PREGUNTAS-FRECUENTES.md) |
| Practicar | [Laboratorios](../labs/README.md) · [Plantillas](../templates/README.md) · [Simulador](../simulator/README.md) |
| Referencia | [Programa](PROGRAMA.md) · [Alcance](ALCANCE.md) · [Arquitectura](ARQUITECTURA.md) · [Metodología](METODOLOGIA.md) · [Competencias](COMPETENCIAS.md) · [Estándares de evidencia](ESTANDARES-DE-EVIDENCIA.md) · [Ética](ETICA.md) · [Validación](VALIDACION.md) · [Fuentes](FUENTES.md) · [Repositorios](REPOSITORIOS.md) |
| Proyecto | [Prompt maestro](../PROMPT-MAESTRO.md) · [Hoja de ruta](../ROADMAP.md) · [Cambios](../CHANGELOG.md) · [Contribuir](../CONTRIBUTING.md) · [Seguridad](../SECURITY.md) · [Soporte](../SUPPORT.md) · [Código de conducta](../CODE_OF_CONDUCT.md) · [Licencias](LICENCIAS.md) · [Instalación](../INSTALL.md) |

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](../LICENSE); detalle en [Licencias](LICENCIAS.md). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml) · [repositorio](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program)</sub>
