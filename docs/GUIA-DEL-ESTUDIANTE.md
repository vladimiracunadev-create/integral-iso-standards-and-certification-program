# Guía del estudiante

<!-- cabecera:inicio -->
<div align="center">

**Integral ISO Standards and Certification Program · 16 bloques · 158 clases · 606 horas**

![Versión](https://img.shields.io/badge/versi%C3%B3n-0.1.0-e67e22?style=flat-square) ![Estado](https://img.shields.io/badge/estado-dise%C3%B1o%20curricular%20preliminar-a16207?style=flat-square) ![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=flat-square)

[🏠 Inicio](../README.md) · [👋 Empieza aquí](EMPIEZA-AQUI.md) · [📋 Malla](../MALLA.md) · [🧭 Rutas](RUTAS.md) · [🧑‍🏫 Formador](GUIA-DEL-FORMADOR.md) · [📖 Glosario](GLOSARIO.md) · [📚 Fuentes](FUENTES.md) · [🧪 Laboratorios](../labs/README.md) · [📝 Simulador](../simulator/README.md) · [🤝 Contribuir](../CONTRIBUTING.md)

</div>

**Versión 0.1.0 · Actualizado 2026-12-31 · Cómo estudiar**

[Inicio](../README.md) › [Documentación](README.md)

---
<!-- cabecera:fin -->

## Si nunca has estudiado así

Esta guía te pide algo que al principio se siente lento: intentar antes de leer, registrar evidencia y dudar de tus propias conclusiones. Es normal. Si solo vas a recordar tres reglas:

1. **Escribe tu intento** antes de mirar la solución.
2. **Pide evidencia**, no frases: quién emite qué, con qué alcance y con qué fuente.
3. **Registra** lo que haces; una competencia que no deja rastro no se puede revisar.

## Antes de empezar

No se supone formación previa en normas ISO. Ten a mano:

1. **Un contexto propio o ficticio**: una organización (real, con permiso, o inventada) sobre la que razonar.
2. **Las plantillas** de [templates](../templates/README.md) para registrar riesgos, controles, evidencias y hallazgos.
3. **Una persona que lea tu trabajo** al menos una vez por bloque. La independencia se practica con otra persona, no contigo.

## Cómo estudiar una clase

| Paso | Qué haces | Qué queda escrito |
|---:|---|---|
| 1 | Lee los objetivos y el caso guiado; detente | Tu respuesta inicial en tres líneas |
| 2 | Lee el concepto formal y la explicación sencilla | Una definición propia por concepto |
| 3 | Rehaz el ejemplo resuelto antes de leer el razonamiento | Tu versión del entregable |
| 4 | Haz el desarrollo paso a paso con datos ficticios | Entregable con identificador, autor, versión y fecha |
| 5 | Registra dos alternativas rechazadas y un caso límite | Decisiones y por qué |
| 6 | Responde la autoevaluación sin ayuda | Respuestas fechadas |
| 7 | Evalúa tu producto con la rúbrica de 10 puntos | Puntaje por criterio y un paso de mejora |
| 8 | Mira la fuente oficial citada en [fuentes](FUENTES.md) | Qué confirmó o matizó |

Divide cada clase de 3 a 4 horas en sesiones de 45 a 90 minutos.

## Practicar con laboratorios

1. Elige el caso de tu norma en [laboratorios](../labs/README.md).
2. Ejecuta el DEMO y lee el reporte: cobertura de evidencia y puntajes ordinales.
3. Simula la acción correctiva, completa la evidencia **solo tras revisión** y repite el reporte.
4. Redacta el hallazgo con criterio interno, hechos, límite de muestra, acción y verificación de cierre.

Un puntaje del laboratorio es didáctico: **no determina conformidad ISO**.

## Medirte con el simulador

```bash
python simulator/quiz.py --blocks B04 B05 --count 6 --practice
```

Con `--practice` ves la explicación tras cada respuesta. Revisa por bloque dónde fallas y vuelve a la clase. El banco es pequeño (48 preguntas): úsalo para detectar brechas, no para predecir un examen.

## Cómo saber que avanzas

- Puedes explicar la diferencia entre **requisito, guía y modelo**.
- Puedes decir quién emite una credencial y qué evalúa.
- Tu evidencia permite que otra persona **reproduzca** tu revisión.
- Tu plan de certificación ([plantilla](../templates/plan-certificacion.csv)) tiene edición, proveedor, requisitos y **fecha de verificación**.

## Lo que este programa no hace por ti

No te certifica, no te da experiencia profesional acreditable y no reemplaza el curso ni el examen de un esquema. Antes de pagar una credencial, verifica el emisor en [rutas](RUTAS.md#elegibilidad-externa) y su manual vigente.

Si te trabas, mira las [preguntas frecuentes](PREGUNTAS-FRECUENTES.md) o el [soporte](../SUPPORT.md).

<!-- pie:inicio -->
---

### Navegación

| Sección | Enlaces |
|---|---|
| Aprender | [Empieza aquí](EMPIEZA-AQUI.md) · [Malla](../MALLA.md) · [Catálogo](CATALOGO.md) · [Rutas](RUTAS.md) · **Guía del estudiante** · [Guía del formador](GUIA-DEL-FORMADOR.md) · [Glosario](GLOSARIO.md) · [Preguntas frecuentes](PREGUNTAS-FRECUENTES.md) |
| Practicar | [Laboratorios](../labs/README.md) · [Plantillas](../templates/README.md) · [Simulador](../simulator/README.md) |
| Referencia | [Programa](PROGRAMA.md) · [Alcance](ALCANCE.md) · [Arquitectura](ARQUITECTURA.md) · [Metodología](METODOLOGIA.md) · [Competencias](COMPETENCIAS.md) · [Estándares de evidencia](ESTANDARES-DE-EVIDENCIA.md) · [Ética](ETICA.md) · [Validación](VALIDACION.md) · [Fuentes](FUENTES.md) · [Repositorios](REPOSITORIOS.md) |
| Proyecto | [Prompt maestro](../PROMPT-MAESTRO.md) · [Hoja de ruta](../ROADMAP.md) · [Cambios](../CHANGELOG.md) · [Contribuir](../CONTRIBUTING.md) · [Seguridad](../SECURITY.md) · [Soporte](../SUPPORT.md) · [Código de conducta](../CODE_OF_CONDUCT.md) · [Licencias](LICENCIAS.md) · [Instalación](../INSTALL.md) |

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](../LICENSE); detalle en [Licencias](LICENCIAS.md). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml) · [repositorio](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program)</sub>
