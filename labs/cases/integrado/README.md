# Mar de Datos: empresa SaaS ficticia — ISO 9001 / 27001 / 42001

<!-- portada -->
**Versión 0.1.0 · Actualizado 2026-12-31 · Caso DEMO con datos sintéticos**

[Inicio](../../../README.md) › [Laboratorios](../../README.md)

---
<!-- fin-portada -->

## Objetivo y contexto
Integrar controles sin perder criterios por norma. La organización y la evidencia del DEMO son ficticias. Los criterios son internos de entrenamiento y no reproducciones de cláusulas oficiales. El objetivo es aprender trazabilidad y revisión, no certificar.

## DEMO reproducible
1. Examina demo.json: riesgo R-01, controles CTL-01/02 y cadena de evidencia.
2. Ejecuta desde raíz: `python tools/lab.py labs/cases/integrado/demo.json --out /tmp/integrado-report.json`.
3. Revisa el resultado: un control con evidencia simulada verificada y uno sin ella; cobertura inicial 50 %. Riesgo inherente 20/25, residual estimado 8/25 (escalas ordinales, no probabilidad).
4. Simula la acción: Rastrear acceso, pruebas de calidad y aprobación IA. Prepara el artefacto matriz-integrada, incorpora criterio, fecha, fuente, dueño y revisión.
5. Completa EV-02 únicamente tras revisión, mantén un historial y repite el reporte; compara cobertura y brechas. No modificar riesgo residual sin justificación.
6. Presenta hallazgo sobre la evidencia faltante, con criterio interno, hechos, límite de muestra, acción y verificación de cierre.

## Instancia real (procedimiento, no ejecutada)
- Conseguir autorización formal, edición oficial, alcance, fuentes de datos y permisos mínimos.
- Adaptar criterio: Matriz control–evidencia–criterio revisada. Confirmar contra norma o política aplicable. Asignar dueño responsable y autoridad de aceptación.
- Extraer evidencia real de fuentes autorizadas, preservar integridad y minimizar datos personales; guardar referencias y hashes cuando corresponda en repositorio privado.
- Revisar eficacia mediante prueba, entrevista u observación; documentar limitaciones y discrepancias; no dar por cumplido un control automáticamente.
- Acordar tratamiento, responsable, fecha y aceptación de riesgo; auditor independiente revisa trazabilidad y resultados.
- Generar reporte reproducible para revisión humana. No es certificado, dictamen legal ni conclusión de auditoría formal.

## Esquema
[Diagrama SVG](flujo.svg). Objetivo → riesgos → controles → evidencias → revisión → mejora.
## Entregables
Matriz de riesgos, ficha de controles, registro de evidencia, hallazgo, informe y plan correctivo. Evaluación: trazabilidad 30 %, criterio 25 %, evidencia 25 %, acción verificable 20 %.

<!-- pie -->
---

### Navegación

[Inicio](../../../README.md) · [Malla](../../../MALLA.md) · [Rutas](../../../docs/RUTAS.md) · [Metodología](../../../docs/METODOLOGIA.md) · [Glosario](../../../docs/GLOSARIO.md) · [Fuentes](../../../docs/FUENTES.md) · [Repositorios](../../../docs/REPOSITORIOS.md) · [Laboratorios](../../README.md) · [Plantillas](../../../templates/README.md) · [Simulador](../../../simulator/README.md) · [Prompt maestro](../../../PROMPT-MAESTRO.md) · [Cambios](../../../CHANGELOG.md)

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](../../../LICENSE). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml)</sub>
