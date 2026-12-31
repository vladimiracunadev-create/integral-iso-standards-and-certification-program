# Validación del programa

<!-- cabecera:inicio -->
<div align="center">

**Integral ISO Standards and Certification Program · 16 bloques · 158 clases · 606 horas**

![Versión](https://img.shields.io/badge/versi%C3%B3n-0.1.0-e67e22?style=flat-square) ![Estado](https://img.shields.io/badge/estado-dise%C3%B1o%20curricular%20preliminar-a16207?style=flat-square) ![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=flat-square)

[🏠 Inicio](../README.md) · [👋 Empieza aquí](EMPIEZA-AQUI.md) · [📋 Malla](../MALLA.md) · [🧭 Rutas](RUTAS.md) · [🎓 Estudiante](GUIA-DEL-ESTUDIANTE.md) · [🧑‍🏫 Formador](GUIA-DEL-FORMADOR.md) · [📖 Glosario](GLOSARIO.md) · [📚 Fuentes](FUENTES.md) · [🧪 Laboratorios](../labs/README.md) · [📝 Simulador](../simulator/README.md) · [🤝 Contribuir](../CONTRIBUTING.md)

</div>

**Versión 0.1.0 · Actualizado 2026-12-31 · Diseño de validación (no ejecutado)**

[Inicio](../README.md) › [Documentación](README.md)

---
<!-- cabecera:fin -->

> [!IMPORTANT]
> Este documento describe **cómo se validará** el programa. **Todavía no se ha ejecutado** con participantes ni con revisores externos. No hay resultados de aprendizaje que informar.

## Dos tipos de validación

| Tipo | Qué comprueba | Estado |
|---|---|---|
| **Técnica** (automática) | Consistencia del currículo, enlaces, derivados, casos DEMO y simulador | ✅ Se ejecuta en cada cambio |
| **Pedagógica y disciplinar** (humana) | Si las clases enseñan lo que dicen y si lo normativo es correcto | ⏳ No ejecutada |

## Validación técnica

| Comprobación | Herramienta |
|---|---|
| Numeración global consecutiva, IDs únicos, prerrequisitos válidos, estados coherentes | `tools/validate.py` |
| Cada clase desarrollada tiene archivo y empieza con `# Clase NNNN` | `tools/validate.py` |
| Todo enlace relativo en `.md` existe | `tools/validate.py` |
| Preguntas con opciones únicas y respuesta válida | `tools/validate.py` |
| Índices derivados y cabeceras/pies al día | `tools/refresh_indexes.py --check`, `tools/layout.py --check` |
| Los 11 casos DEMO calculan cobertura 50 % y exigen revisión humana | `tests/test_program.py` |
| Simulador conserva la respuesta correcta tras barajar | `tests/test_program.py` |

```bash
python tools/validate.py
python -m unittest discover -s tests -v
```

## Diseño de la validación humana

### Preguntas

1. ¿Una persona sin conocimiento previo logra el objetivo de una clase inicial en el tiempo estimado?
2. ¿Las distinciones clave (requisito vs guía, sistema vs persona, acreditación vs certificación) se entienden sin error?
3. ¿El contenido normativo coincide con la edición vigente, según un revisor con acceso al texto autorizado?
4. ¿Los casos DEMO son reproducibles por una persona distinta de quien los escribió?

### Procedimiento propuesto

- **Revisión disciplinar** por persona con experiencia verificable en cada norma, con acceso al texto autorizado; registrar nombre y fecha solo con su consentimiento. No se inventan revisores.
- **Prueba de uso** con un grupo pequeño: pretest sin ayuda, estudio de una clase y un laboratorio, postest sin ayuda y retención posterior. Informar tamaño, método e incertidumbre.
- **Revisión de accesibilidad**: lectura con lector de pantalla, contraste y texto alternativo de los SVG.
- **Revisión de fuentes**: comprobar ediciones, enmiendas y manuales de esquemas, con fecha.

### Criterios de aceptación

| Criterio | Umbral |
|---|---|
| Discrepancias normativas críticas abiertas | 0 |
| Enlaces rotos | 0 |
| Clases marcadas como desarrolladas sin revisión | 0 |
| Afirmaciones de certificación o equivalencia | 0 |

## Amenazas que el protocolo debe tratar

- **Sesgo de confirmación** del autor al revisar su propio trabajo: la revisión debe ser independiente.
- **Obsolescencia**: las normas se enmiendan y cambian de edición; repetir la verificación de [fuentes](FUENTES.md).
- **Muestra pequeña**: no inferir eficacia general de un piloto.
- **Efecto del simulador**: un puntaje alto en 48 preguntas no demuestra dominio ni predice un examen oficial.

Hasta que se ejecute, el estado del programa es el declarado en [alcance](ALCANCE.md): **diseño curricular preliminar**.

<!-- pie:inicio -->
---

### Navegación

| Sección | Enlaces |
|---|---|
| Aprender | [Empieza aquí](EMPIEZA-AQUI.md) · [Malla](../MALLA.md) · [Catálogo](CATALOGO.md) · [Rutas](RUTAS.md) · [Guía del estudiante](GUIA-DEL-ESTUDIANTE.md) · [Guía del formador](GUIA-DEL-FORMADOR.md) · [Glosario](GLOSARIO.md) · [Preguntas frecuentes](PREGUNTAS-FRECUENTES.md) |
| Practicar | [Laboratorios](../labs/README.md) · [Plantillas](../templates/README.md) · [Simulador](../simulator/README.md) |
| Referencia | [Programa](PROGRAMA.md) · [Alcance](ALCANCE.md) · [Arquitectura](ARQUITECTURA.md) · [Metodología](METODOLOGIA.md) · [Competencias](COMPETENCIAS.md) · [Estándares de evidencia](ESTANDARES-DE-EVIDENCIA.md) · [Ética](ETICA.md) · **Validación** · [Fuentes](FUENTES.md) · [Repositorios](REPOSITORIOS.md) |
| Proyecto | [Prompt maestro](../PROMPT-MAESTRO.md) · [Hoja de ruta](../ROADMAP.md) · [Cambios](../CHANGELOG.md) · [Contribuir](../CONTRIBUTING.md) · [Seguridad](../SECURITY.md) · [Soporte](../SUPPORT.md) · [Código de conducta](../CODE_OF_CONDUCT.md) · [Licencias](LICENCIAS.md) · [Instalación](../INSTALL.md) |

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](../LICENSE); detalle en [Licencias](LICENCIAS.md). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml) · [repositorio](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program)</sub>
