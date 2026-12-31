# PortalPersonas ficticio — ISO/IEC 27701
## Objetivo y contexto
Limitar tratamiento de datos al propósito acordado. La organización y la evidencia del DEMO son ficticias. Los criterios son internos de entrenamiento y no reproducciones de cláusulas oficiales. El objetivo es aprender trazabilidad y revisión, no certificar.

## DEMO reproducible
1. Examina demo.json: riesgo R-01, controles CTL-01/02 y cadena de evidencia.
2. Ejecuta desde raíz: `python tools/lab.py labs/cases/privacidad/demo.json --out /tmp/privacidad-report.json`.
3. Revisa el resultado: un control con evidencia simulada verificada y uno sin ella; cobertura inicial 50 %. Riesgo inherente 16/25, residual estimado 6/25 (escalas ordinales, no probabilidad).
4. Simula la acción: Revisar retención y eliminación programada. Prepara el artefacto registro-tratamientos, incorpora criterio, fecha, fuente, dueño y revisión.
5. Completa EV-02 únicamente tras revisión, mantén un historial y repite el reporte; compara cobertura y brechas. No modificar riesgo residual sin justificación.
6. Presenta hallazgo sobre la evidencia faltante, con criterio interno, hechos, límite de muestra, acción y verificación de cierre.

## Instancia real (procedimiento, no ejecutada)
- Conseguir autorización formal, edición oficial, alcance, fuentes de datos y permisos mínimos.
- Adaptar criterio: Registro de tratamientos validado por responsables. Confirmar contra norma o política aplicable. Asignar dueño responsable y autoridad de aceptación.
- Extraer evidencia real de fuentes autorizadas, preservar integridad y minimizar datos personales; guardar referencias y hashes cuando corresponda en repositorio privado.
- Revisar eficacia mediante prueba, entrevista u observación; documentar limitaciones y discrepancias; no dar por cumplido un control automáticamente.
- Acordar tratamiento, responsable, fecha y aceptación de riesgo; auditor independiente revisa trazabilidad y resultados.
- Generar reporte reproducible para revisión humana. No es certificado, dictamen legal ni conclusión de auditoría formal.

## Esquema
[Diagrama SVG](flujo.svg). Objetivo → riesgos → controles → evidencias → revisión → mejora.
## Entregables
Matriz de riesgos, ficha de controles, registro de evidencia, hallazgo, informe y plan correctivo. Evaluación: trazabilidad 30 %, criterio 25 %, evidencia 25 %, acción verificable 20 %.
