# Guía de contribución

<!-- portada -->
**Versión 0.1.0 · Actualizado 2026-12-31 · Reglas de contribución**

[Inicio](README.md)

---
<!-- fin-portada -->

## Antes de empezar

Lee el [README](README.md), la [metodología](docs/METODOLOGIA.md) y el [prompt maestro](PROMPT-MAESTRO.md). El programa conserva su numeración global (clases 0001–0158), sus identificadores y sus enlaces; cualquier cambio estructural exige migración integral.

## Qué se acepta

| Tipo de aporte | Condición |
|---|---|
| Ampliar una clase inicial | Seguir el estándar pedagógico; contenido original y revisado |
| Desarrollar una clase planificada | Crear el archivo, actualizar `curriculum.json` y [MALLA.md](MALLA.md) en la misma entrega |
| Preguntas del simulador | Originales, con respuesta, justificación y fuente; sin material de exámenes reales |
| Laboratorios y plantillas | Datos sintéticos; procedimiento real separado y con autorización |
| Fuentes | Enlace oficial, fecha de consulta y alcance |

## Qué no se acepta

- Normas ISO completas, tablas de controles propietarias o dumps de examen.
- Datos reales, personales o secretos en laboratorios, plantillas o pruebas.
- Afirmaciones de certificación, acreditación o aval de ISO u organismos.
- Cambios de licencia sin autorización explícita.

## Flujo de trabajo

1. Crear una rama a partir de `main`.
2. Realizar un cambio verificable y acotado.
3. Ejecutar las comprobaciones locales:

```bash
python tools/validate.py
python -m unittest discover -s tests -v
```

4. Actualizar [CHANGELOG.md](CHANGELOG.md) y, si cambia el alcance, el README y la malla.
5. Abrir un pull request describiendo contenido real, pendientes y límites.

## Estado honesto

Una clase solo pasa a `desarrollada-inicial` si su contenido existe y fue revisado. Las clases planificadas no se presentan como contenido desarrollado.

<!-- pie -->
---

### Navegación

[Inicio](README.md) · [Malla](MALLA.md) · [Rutas](docs/RUTAS.md) · [Metodología](docs/METODOLOGIA.md) · [Glosario](docs/GLOSARIO.md) · [Fuentes](docs/FUENTES.md) · [Repositorios](docs/REPOSITORIOS.md) · [Laboratorios](labs/README.md) · [Plantillas](templates/README.md) · [Simulador](simulator/README.md) · [Prompt maestro](PROMPT-MAESTRO.md) · [Cambios](CHANGELOG.md)

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](LICENSE). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml)</sub>
