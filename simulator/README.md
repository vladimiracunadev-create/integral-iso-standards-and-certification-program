# Simulador

<!-- portada -->
**Versión 0.1.0 · Actualizado 2026-12-31 · 48 preguntas originales**

[Inicio](../README.md)

---
<!-- fin-portada -->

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

<!-- pie -->
---

### Navegación

[Inicio](../README.md) · [Malla](../MALLA.md) · [Rutas](../docs/RUTAS.md) · [Metodología](../docs/METODOLOGIA.md) · [Glosario](../docs/GLOSARIO.md) · [Fuentes](../docs/FUENTES.md) · [Repositorios](../docs/REPOSITORIOS.md) · [Laboratorios](../labs/README.md) · [Plantillas](../templates/README.md) · **Simulador** · [Prompt maestro](../PROMPT-MAESTRO.md) · [Cambios](../CHANGELOG.md)

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](../LICENSE). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml)</sub>
