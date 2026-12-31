# Estándares de evidencia

<!-- cabecera:inicio -->
<div align="center">

**Integral ISO Standards and Certification Program · 16 bloques · 158 clases · 606 horas**

![Versión](https://img.shields.io/badge/versi%C3%B3n-0.1.0-e67e22?style=flat-square) ![Estado](https://img.shields.io/badge/estado-dise%C3%B1o%20curricular%20preliminar-a16207?style=flat-square) ![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=flat-square)

[🏠 Inicio](../README.md) · [👋 Empieza aquí](EMPIEZA-AQUI.md) · [📋 Malla](../MALLA.md) · [🧭 Rutas](RUTAS.md) · [🎓 Estudiante](GUIA-DEL-ESTUDIANTE.md) · [🧑‍🏫 Formador](GUIA-DEL-FORMADOR.md) · [📖 Glosario](GLOSARIO.md) · [📚 Fuentes](FUENTES.md) · [🧪 Laboratorios](../labs/README.md) · [📝 Simulador](../simulator/README.md) · [🤝 Contribuir](../CONTRIBUTING.md)

</div>

**Versión 0.1.0 · Actualizado 2026-12-31 · Qué cuenta como evidencia**

[Inicio](../README.md) › [Documentación](README.md)

---
<!-- cabecera:fin -->

Qué exige el programa antes de dar algo por sostenido, tanto en sus propios materiales como en los trabajos de quien estudia.

## La idea, desde cero

Compara dos frases:

> A. «El control de accesos funciona.»
> B. «De 12 cuentas privilegiadas del sistema ficticio AulaNube, 10 tienen revisión en los últimos 30 días; 2 no (EV-02 pendiente). Muestra: lista exportada el 2026-12-01.» (Datos ficticios.)

A suena más tranquilizadora y B vale más: dice qué se miró, cuánto, cuándo y qué falta. **Un estándar de evidencia es la disciplina de escribir B cuando lo que tienes es B.**

Toda afirmación debe poder contestar cuatro preguntas: ¿qué se afirma exactamente?, ¿cómo se sabe?, ¿dónde se puede mirar?, ¿qué la haría falsa?

## Cuatro estados de una afirmación

| Estado | Significa | Cómo se escribe | Qué la hace subir |
|---|---|---|---|
| Verificada | Alguien abrió la fuente o rehízo la comprobación y coincide | Afirmación + fuente + localizador + fecha | Ya está arriba; puede bajar si aparece un error |
| Atribuida | Una fuente identificable lo dice; no se cotejó el fondo | «Según…» | Cotejar con la edición autorizada |
| Hipotética | Conjetura, supuesto o dato de ejemplo | «Supongamos…», «datos ficticios» | Diseñar una prueba que pueda salir mal |
| Desconocida | No hay respaldo suficiente | Se dice que no se sabe | Buscar, o registrar que se buscó |

Una respuesta de una herramienta de IA entra, por defecto, como **desconocida**: la fluidez no informa sobre el respaldo.

## Jerarquía práctica de fuentes

1. Texto **autorizado** de la norma, en su edición y con enmiendas vigentes.
2. Manual o esquema **vigente del emisor** de una credencial o del organismo certificador.
3. Ficha pública del catálogo oficial (ISO, INN): sirve para edición y alcance, no para exigencias.
4. Publicaciones de organismos y literatura técnica con autoría y fecha.
5. Material de terceros (blogs, cursos, repositorios): orienta, no respalda.

## Qué se exige a una evidencia de laboratorio

| Campo | Por qué |
|---|---|
| `evidence_id` y `control_id` | Trazabilidad entre control y prueba |
| Fuente y fecha de recolección | Saber de dónde y cuándo viene |
| Responsable y revisor distinto | Independencia mínima |
| Hash SHA-256 | Integridad (cuando corresponda) |
| Restricción de acceso | Privacidad y acceso mínimo |
| Resultado y limitaciones | Un valor desconocido no es cero ni demuestra conformidad |

Ver [plantilla de registro de evidencias](../templates/registro-evidencias.csv).

## Cuánta evidencia es suficiente

Depende del riesgo y del criterio. Regla práctica del programa: la evidencia debe permitir que **otra persona reproduzca la revisión** y llegue a la misma conclusión, y debe declarar el límite de su muestra. Una cobertura del 50 % en un caso DEMO es un punto de partida didáctico, no un veredicto.

## Errores frecuentes

- Citar «por ISO» sin identificar quién emite qué.
- Confundir evidencia de existencia (hay una política) con evidencia de eficacia (se cumple y funciona).
- Dar por cumplido un control automáticamente porque existe un documento.
- Mezclar hechos, supuestos e interpretaciones en el mismo hallazgo.

## Lista de control

- [ ] ¿Cada afirmación tiene estado, fuente y fecha?
- [ ] ¿La evidencia permite reproducir la revisión?
- [ ] ¿Se declara el límite de la muestra?
- [ ] ¿El revisor es distinto de quien diseñó el control?
- [ ] ¿Se separan normativa, interpretación y ejemplo didáctico?

Ver [fuentes](FUENTES.md) y [ética](ETICA.md).

<!-- pie:inicio -->
---

### Navegación

| Sección | Enlaces |
|---|---|
| Aprender | [Empieza aquí](EMPIEZA-AQUI.md) · [Malla](../MALLA.md) · [Catálogo](CATALOGO.md) · [Rutas](RUTAS.md) · [Guía del estudiante](GUIA-DEL-ESTUDIANTE.md) · [Guía del formador](GUIA-DEL-FORMADOR.md) · [Glosario](GLOSARIO.md) · [Preguntas frecuentes](PREGUNTAS-FRECUENTES.md) |
| Practicar | [Laboratorios](../labs/README.md) · [Plantillas](../templates/README.md) · [Simulador](../simulator/README.md) |
| Referencia | [Programa](PROGRAMA.md) · [Alcance](ALCANCE.md) · [Arquitectura](ARQUITECTURA.md) · [Metodología](METODOLOGIA.md) · [Competencias](COMPETENCIAS.md) · **Estándares de evidencia** · [Ética](ETICA.md) · [Validación](VALIDACION.md) · [Fuentes](FUENTES.md) · [Repositorios](REPOSITORIOS.md) |
| Proyecto | [Prompt maestro](../PROMPT-MAESTRO.md) · [Hoja de ruta](../ROADMAP.md) · [Cambios](../CHANGELOG.md) · [Contribuir](../CONTRIBUTING.md) · [Seguridad](../SECURITY.md) · [Soporte](../SUPPORT.md) · [Código de conducta](../CODE_OF_CONDUCT.md) · [Licencias](LICENCIAS.md) · [Instalación](../INSTALL.md) |

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](../LICENSE); detalle en [Licencias](LICENCIAS.md). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml) · [repositorio](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program)</sub>
