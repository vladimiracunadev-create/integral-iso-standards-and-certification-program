# Simulador

<!-- cabecera:inicio -->
<div align="center">

**Integral ISO Standards and Certification Program · 16 bloques · 158 clases · 606 horas**

![Versión](https://img.shields.io/badge/versi%C3%B3n-0.1.0-e67e22?style=flat-square) ![Estado](https://img.shields.io/badge/estado-dise%C3%B1o%20curricular%20preliminar-a16207?style=flat-square) ![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=flat-square)

[🏠 Inicio](../README.md) · [👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) · [📋 Malla](../MALLA.md) · [🧭 Rutas](../docs/RUTAS.md) · [🎓 Estudiante](../docs/GUIA-DEL-ESTUDIANTE.md) · [🧑‍🏫 Formador](../docs/GUIA-DEL-FORMADOR.md) · [📖 Glosario](../docs/GLOSARIO.md) · [📚 Fuentes](../docs/FUENTES.md) · [🧪 Laboratorios](../labs/README.md) · [🤝 Contribuir](../CONTRIBUTING.md)

</div>

**Versión 0.1.0 · Actualizado 2026-12-31 · 48 preguntas originales**

[Inicio](../README.md)

---
<!-- cabecera:fin -->

## Qué es

Simulador de línea de comandos con **48 preguntas originales**, con respuesta y explicación, **3 por bloque**. No son preguntas reales ni equivalentes a un examen oficial.

## Uso

```bash
python simulator/quiz.py --count 12 --practice
python simulator/quiz.py --blocks B04 B05 B15 --count 9 --seed 7 --out resultado.json
```

## Opciones

| Opción | Efecto |
|---|---|
| `--blocks B04 B05` | Limita la sesión a esos bloques |
| `--count N` | Número de preguntas de la sesión |
| `--seed N` | Fija la aleatoriedad para repetir una sesión |
| `--practice` | Modo práctica con retroalimentación inmediata |
| `--out archivo.json` | Guarda el informe de la sesión |

## Qué esperar

- El orden de preguntas y de opciones se aleatoriza; la respuesta correcta se conserva.
- El informe muestra resultados por bloque y respuestas razonadas.
- Un bloque inexistente produce un error explícito.

## Límites

El banco inicial es pequeño y no predice la aprobación de exámenes externos. Ampliar antes de usarlo en preparación intensiva. Separar siempre examen, certificación, experiencia y mantenimiento.

<!-- pie:inicio -->
---

### Navegación

| Sección | Enlaces |
|---|---|
| Aprender | [Empieza aquí](../docs/EMPIEZA-AQUI.md) · [Malla](../MALLA.md) · [Catálogo](../docs/CATALOGO.md) · [Rutas](../docs/RUTAS.md) · [Guía del estudiante](../docs/GUIA-DEL-ESTUDIANTE.md) · [Guía del formador](../docs/GUIA-DEL-FORMADOR.md) · [Glosario](../docs/GLOSARIO.md) · [Preguntas frecuentes](../docs/PREGUNTAS-FRECUENTES.md) |
| Practicar | [Laboratorios](../labs/README.md) · [Plantillas](../templates/README.md) · **Simulador** |
| Referencia | [Programa](../docs/PROGRAMA.md) · [Alcance](../docs/ALCANCE.md) · [Arquitectura](../docs/ARQUITECTURA.md) · [Metodología](../docs/METODOLOGIA.md) · [Competencias](../docs/COMPETENCIAS.md) · [Estándares de evidencia](../docs/ESTANDARES-DE-EVIDENCIA.md) · [Ética](../docs/ETICA.md) · [Validación](../docs/VALIDACION.md) · [Fuentes](../docs/FUENTES.md) · [Repositorios](../docs/REPOSITORIOS.md) |
| Proyecto | [Prompt maestro](../PROMPT-MAESTRO.md) · [Hoja de ruta](../ROADMAP.md) · [Cambios](../CHANGELOG.md) · [Contribuir](../CONTRIBUTING.md) · [Seguridad](../SECURITY.md) · [Soporte](../SUPPORT.md) · [Código de conducta](../CODE_OF_CONDUCT.md) · [Licencias](../docs/LICENCIAS.md) · [Instalación](../INSTALL.md) |

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](../LICENSE); detalle en [Licencias](../docs/LICENCIAS.md). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml) · [repositorio](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program)</sub>
