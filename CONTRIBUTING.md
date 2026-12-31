# Guía de contribución

<!-- cabecera:inicio -->
<div align="center">

**Integral ISO Standards and Certification Program · 16 bloques · 158 clases · 606 horas**

![Versión](https://img.shields.io/badge/versi%C3%B3n-0.1.0-e67e22?style=flat-square) ![Estado](https://img.shields.io/badge/estado-dise%C3%B1o%20curricular%20preliminar-a16207?style=flat-square) ![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=flat-square)

[🏠 Inicio](README.md) · [👋 Empieza aquí](docs/EMPIEZA-AQUI.md) · [📋 Malla](MALLA.md) · [🧭 Rutas](docs/RUTAS.md) · [🎓 Estudiante](docs/GUIA-DEL-ESTUDIANTE.md) · [🧑‍🏫 Formador](docs/GUIA-DEL-FORMADOR.md) · [📖 Glosario](docs/GLOSARIO.md) · [📚 Fuentes](docs/FUENTES.md) · [🧪 Laboratorios](labs/README.md) · [📝 Simulador](simulator/README.md)

</div>

**Versión 0.1.0 · Actualizado 2026-12-31 · Cómo contribuir**

[Inicio](README.md)

---
<!-- cabecera:fin -->

Gracias por querer mejorar este programa. Antes de proponer cambios lee [AGENTS.md](AGENTS.md), la [metodología](docs/METODOLOGIA.md), la [gobernanza curricular](docs/GOBERNANZA-CURRICULAR.md) y el [prompt maestro](PROMPT-MAESTRO.md). El programa conserva su numeración global (clases C0001–C0158), sus identificadores y sus enlaces; cualquier cambio estructural exige migración integral.

## Tipos de aporte

| Aporte | Cómo |
|---|---|
| Error en una clase, ruta o documento | Issue con la plantilla *Corrección* |
| Norma, edición o esquema desactualizado | Issue con la plantilla *Fuente desactualizada* (URL, emisor, fecha) |
| Propuesta curricular (clase, caso, pregunta) | Issue con la plantilla *Propuesta curricular* y justificación pedagógica |
| Ampliar una clase inicial | Pull request de **una clase o lote pequeño** siguiendo la metodología |
| Desarrollar una clase planificada | Pull request que cree el archivo y actualice `curriculum.json` y los derivados en la misma entrega |
| Preguntas del simulador | Originales, con respuesta, justificación y fuente; sin material de exámenes reales |
| Laboratorios y plantillas | Datos sintéticos; procedimiento real separado y con autorización |

## Reglas clave

1. **Identificadores estables.** No renumeres clases ni bloques sin una migración integral y un registro de IDs.
2. **Nada inventado.** Sin texto autorizado accesible, no inventes requisitos ni cláusulas; registra fuente y fecha de consulta.
3. **Sin material protegido.** No copies normas, tablas de controles propietarias ni preguntas reales de examen.
4. **Estado honesto.** Una clase solo pasa a `desarrollada-inicial` si su contenido existe y fue revisado; planificada no es desarrollada.
5. **Sin promesas de certificación.** Ni el programa ni una simulación certifican, acreditan o equivalen a experiencia profesional.
6. **Sin datos reales ni secretos** en laboratorios, plantillas, pruebas o ejemplos.
7. **Derivados.** No edites a mano `data/`, `viewer/catalog.js`, `docs/CATALOGO.md` ni `clases/Bxx/README.md`: regenéralos.
8. **Licencia y versión.** No cambies la licencia ni la versión 0.1.0 sin instrucción explícita del titular.

## Antes de abrir el pull request

```bash
python tools/refresh_indexes.py
python tools/layout.py
python tools/validate.py
python -m unittest discover -s tests -v
```

Todo debe terminar en verde. La [integración continua](.github/workflows/validate.yml) repite las comprobaciones, incluida la de que los derivados y las cabeceras estén al día.

## Flujo de trabajo

1. Crea una rama desde `main` con un cambio verificable y acotado.
2. Actualiza el [CHANGELOG](CHANGELOG.md) y, si cambia el alcance, el README y la [malla](MALLA.md).
3. Abre el pull request usando la plantilla; describe contenido real, pendientes y límites.

## Estilo

- Español claro y formal; definición sencilla y definición de trabajo para cada término.
- Separar exigencia normativa, recomendación, ejemplo interno e interpretación.
- Normas y esquemas con edición, emisor y fecha de consulta.

Al contribuir aceptas que tu aporte se publique bajo la licencia del repositorio ([MIT](LICENSE), ver [licencias](docs/LICENCIAS.md)) y te comprometes con el [código de conducta](CODE_OF_CONDUCT.md).

<!-- pie:inicio -->
---

### Navegación

| Sección | Enlaces |
|---|---|
| Aprender | [Empieza aquí](docs/EMPIEZA-AQUI.md) · [Malla](MALLA.md) · [Catálogo](docs/CATALOGO.md) · [Rutas](docs/RUTAS.md) · [Guía del estudiante](docs/GUIA-DEL-ESTUDIANTE.md) · [Guía del formador](docs/GUIA-DEL-FORMADOR.md) · [Glosario](docs/GLOSARIO.md) · [Preguntas frecuentes](docs/PREGUNTAS-FRECUENTES.md) |
| Practicar | [Laboratorios](labs/README.md) · [Plantillas](templates/README.md) · [Simulador](simulator/README.md) |
| Referencia | [Programa](docs/PROGRAMA.md) · [Alcance](docs/ALCANCE.md) · [Arquitectura](docs/ARQUITECTURA.md) · [Metodología](docs/METODOLOGIA.md) · [Competencias](docs/COMPETENCIAS.md) · [Estándares de evidencia](docs/ESTANDARES-DE-EVIDENCIA.md) · [Ética](docs/ETICA.md) · [Validación](docs/VALIDACION.md) · [Fuentes](docs/FUENTES.md) · [Repositorios](docs/REPOSITORIOS.md) |
| Proyecto | [Prompt maestro](PROMPT-MAESTRO.md) · [Hoja de ruta](ROADMAP.md) · [Cambios](CHANGELOG.md) · **Contribuir** · [Seguridad](SECURITY.md) · [Soporte](SUPPORT.md) · [Código de conducta](CODE_OF_CONDUCT.md) · [Licencias](docs/LICENCIAS.md) · [Instalación](INSTALL.md) |

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](LICENSE); detalle en [Licencias](docs/LICENCIAS.md). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml) · [repositorio](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program)</sub>
