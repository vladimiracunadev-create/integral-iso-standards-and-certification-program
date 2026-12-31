# Arquitectura del repositorio

<!-- cabecera:inicio -->
<div align="center">

**Integral ISO Standards and Certification Program · 16 bloques · 158 clases · 606 horas**

![Versión](https://img.shields.io/badge/versi%C3%B3n-0.1.0-e67e22?style=flat-square) ![Estado](https://img.shields.io/badge/estado-dise%C3%B1o%20curricular%20preliminar-a16207?style=flat-square) ![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=flat-square)

[🏠 Inicio](../README.md) · [👋 Empieza aquí](EMPIEZA-AQUI.md) · [📋 Malla](../MALLA.md) · [🧭 Rutas](RUTAS.md) · [🎓 Estudiante](GUIA-DEL-ESTUDIANTE.md) · [🧑‍🏫 Formador](GUIA-DEL-FORMADOR.md) · [📖 Glosario](GLOSARIO.md) · [📚 Fuentes](FUENTES.md) · [🧪 Laboratorios](../labs/README.md) · [📝 Simulador](../simulator/README.md) · [🤝 Contribuir](../CONTRIBUTING.md)

</div>

**Versión 0.1.0 · Actualizado 2026-12-31 · Cómo está organizado el repositorio**

[Inicio](../README.md) › [Documentación](README.md)

---
<!-- cabecera:fin -->

> [!NOTE]
> Este documento es **técnico**: explica cómo están organizados los archivos, para quien quiera mantener o adaptar el repositorio. Si vienes a estudiar, empieza por la [guía del estudiante](GUIA-DEL-ESTUDIANTE.md).

## La idea en un minuto

El repositorio es, ante todo, **material de estudio en Markdown**. Se puede cursar entero leyendo archivos en GitHub. El código es pequeño y hace solo lo que conviene que haga una máquina: validar consistencia, ejecutar los laboratorios DEMO, tomar un simulador y regenerar índices. No hay dependencias externas ni servicios en línea.

```text
curriculum.json ─┬─> tools/refresh_indexes.py ─┬─> data/catalog.json · catalog.csv · glossary.csv
docs/RUTAS.md  ──┤                             ├─> viewer/catalog.js  (visor sin servidor)
docs/GLOSARIO.md ┤                             ├─> docs/CATALOGO.md
docs/FUENTES.md ─┘                             └─> clases/Bxx/README.md
todo .md ─────────> tools/layout.py ───────────> cabecera y pie uniformes
todo lo anterior ─> tools/validate.py + tests ─> CI (GitHub Actions)
```

## Mapa del repositorio

| Ruta | Rol | Se edita a mano |
|---|---|:-:|
| `curriculum.json` | Manifiesto canónico de bloques y clases | Sí |
| `clases/Bxx/Cnnnn.md` | Clases desarrolladas | Sí |
| `clases/Bxx/README.md` | Índice de bloque | No (generado) |
| `docs/` | Documentación; `CATALOGO.md` es generado | Sí, salvo `CATALOGO.md` |
| `labs/cases/*/` | `README.md`, `demo.json`, `flujo.svg` por caso | Sí |
| `templates/` | Plantillas CSV | Sí |
| `simulator/` | `quiz.py` y `questions.json` | Sí |
| `data/`, `viewer/catalog.js` | Índices derivados | No (generados) |
| `viewer/` | Visor local (`index.html`, `app.js`, `style.css`) | Sí, salvo `catalog.js` |
| `tools/` | `validate.py`, `lab.py`, `refresh_indexes.py`, `layout.py` | Sí |
| `tests/` | Pruebas con `unittest` | Sí |
| `.github/` | Flujos de CI, plantillas de issues y de PR | Sí |

## Contratos que no se rompen

1. **Numeración global y consecutiva**: C0001…C0158, sin huecos ni duplicados.
2. Una clase `desarrollada-inicial` tiene archivo que empieza con `# Clase NNNN`; una `planificada` no tiene archivo.
3. Todo prerrequisito apunta a una clase anterior existente.
4. Todo enlace relativo en un `.md` apunta a un archivo existente.
5. Los índices derivados y las cabeceras/pies están al día respecto de sus fuentes.
6. Cada pregunta del simulador pertenece a un bloque existente y su respuesta es una de sus opciones.

## Qué hace cada comando

| Comando | Qué hace |
|---|---|
| `python tools/validate.py` | Comprueba los contratos anteriores |
| `python -m unittest discover -s tests -v` | Ejecuta las pruebas (currículo, casos DEMO, simulador) |
| `python tools/lab.py <demo.json>` | Calcula cobertura de evidencia y puntajes ordinales didácticos |
| `python simulator/quiz.py …` | Sesión de preguntas con informe por bloque |
| `python tools/refresh_indexes.py` | Regenera los índices derivados; `--check` solo comprueba |
| `python tools/layout.py` | Aplica cabecera y pie; `--check` solo comprueba |

## Seguridad y privacidad por diseño

Las herramientas no abren conexiones, no leen variables de entorno sensibles y no escriben fuera de las rutas indicadas. El visor no carga recursos externos. La CI no usa secretos. Ver [SECURITY.md](../SECURITY.md).

<!-- pie:inicio -->
---

### Navegación

| Sección | Enlaces |
|---|---|
| Aprender | [Empieza aquí](EMPIEZA-AQUI.md) · [Malla](../MALLA.md) · [Catálogo](CATALOGO.md) · [Rutas](RUTAS.md) · [Guía del estudiante](GUIA-DEL-ESTUDIANTE.md) · [Guía del formador](GUIA-DEL-FORMADOR.md) · [Glosario](GLOSARIO.md) · [Preguntas frecuentes](PREGUNTAS-FRECUENTES.md) |
| Practicar | [Laboratorios](../labs/README.md) · [Plantillas](../templates/README.md) · [Simulador](../simulator/README.md) |
| Referencia | [Programa](PROGRAMA.md) · [Alcance](ALCANCE.md) · **Arquitectura** · [Metodología](METODOLOGIA.md) · [Competencias](COMPETENCIAS.md) · [Estándares de evidencia](ESTANDARES-DE-EVIDENCIA.md) · [Ética](ETICA.md) · [Validación](VALIDACION.md) · [Fuentes](FUENTES.md) · [Repositorios](REPOSITORIOS.md) |
| Proyecto | [Prompt maestro](../PROMPT-MAESTRO.md) · [Hoja de ruta](../ROADMAP.md) · [Cambios](../CHANGELOG.md) · [Contribuir](../CONTRIBUTING.md) · [Seguridad](../SECURITY.md) · [Soporte](../SUPPORT.md) · [Código de conducta](../CODE_OF_CONDUCT.md) · [Licencias](LICENCIAS.md) · [Instalación](../INSTALL.md) |

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](../LICENSE); detalle en [Licencias](LICENCIAS.md). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml) · [repositorio](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program)</sub>
