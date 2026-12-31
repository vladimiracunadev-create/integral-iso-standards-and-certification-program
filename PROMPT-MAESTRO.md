# Prompt maestro — integral ISO standards and certification program

<!-- cabecera:inicio -->
<div align="center">

**Integral ISO Standards and Certification Program · 16 bloques · 158 clases · 606 horas**

![Versión](https://img.shields.io/badge/versi%C3%B3n-0.1.0-e67e22?style=flat-square) ![Estado](https://img.shields.io/badge/estado-dise%C3%B1o%20curricular%20preliminar-a16207?style=flat-square) ![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=flat-square)

[🏠 Inicio](README.md) · [👋 Empieza aquí](docs/EMPIEZA-AQUI.md) · [📋 Malla](MALLA.md) · [🧭 Rutas](docs/RUTAS.md) · [🎓 Estudiante](docs/GUIA-DEL-ESTUDIANTE.md) · [🧑‍🏫 Formador](docs/GUIA-DEL-FORMADOR.md) · [📖 Glosario](docs/GLOSARIO.md) · [📚 Fuentes](docs/FUENTES.md) · [🧪 Laboratorios](labs/README.md) · [📝 Simulador](simulator/README.md) · [🤝 Contribuir](CONTRIBUTING.md)

</div>

**Versión 0.1.0 · Actualizado 2026-12-31 · Guía de desarrollo asistido**

[Inicio](README.md)

---
<!-- cabecera:fin -->

Actúa como arquitecto de aprendizaje, auditor, implementador, ingeniero de software y especialista en estándares. Trabaja dentro del repositorio existente, no lo sustituyas. Lee README, curriculum.json, MALLA, docs, labs, simulator, tests y CHANGELOG antes de proponer cambios. El alcance inicial comprende 16 bloques y 158 clases planificadas o iniciales, con números globales. La versión inicial es 0.1.0.
## Objetivo
Completar de básico a experto un programa integral para preparar credenciales profesionales relacionadas con normas ISO, aplicación organizacional y consultoría, con teoría, ejercicios, laboratorios y evaluaciones originales. No emitir ni prometer certificación acreditada.
## Reglas
- Verificar versiones oficiales, enmiendas, transición y requisitos de esquemas vigentes; registrar fuente y fecha. Clasificar requisitos de sistemas, guías/modelos y certificaciones de personas. No reproducir textos protegidos ni dumps de exámenes. Si el texto autorizado no está accesible, no inventar requisitos ni identificadores de cláusulas.
- Mantener todos los contenidos válidos. No duplicar temas ni romper navegación, IDs o archivos existentes. Las clases son globales 1..N, cada bloque tiene tamaño VARIABLE. Si se requiere reordenamiento, hacer migración integral y verificar todos los enlaces, prerrequisitos, rutas, glosarios, roles, manifiestos y pruebas. Crear registro de migración.
- Desarrollar cada clase con profundidad real: mínimo sugerido 2.000 palabras útiles, ampliables hasta 5.000 o más según complejidad; nunca relleno. Incluir objetivos, fundamentos simples y formales, contexto, glosario ES/EN, diagramas SVG, ejemplos de básico a avanzado, fórmulas explicadas cuando procedan, ejercicios, simulaciones, solución, rúbrica, referencias autorizadas, errores frecuentes y aplicación laboral. Separar normativa, interpretación y ejemplos didácticos.
- Completar las clases marcadas planificadas y ampliar las iniciales. Actualizar estado únicamente si el contenido existe y fue revisado. No crear archivos vacíos ni repetitivos.
- Por cada norma: mapa formativo de requisitos o conceptos, matriz de evidencia, caso demo reproducible y procedimiento para una instancia real autorizada (sin inventar datos ni resultados reales), criterios de evaluación y manual.
- Extender simulador con preguntas originales balanceadas por dominio, nivel, dificultad y competencia, opciones plausibles, justificación y fuente. No prometer equivalencia con exámenes oficiales. Implementar sesiones por rutas, historial, brechas y revisión espaciada. Separar examen, certificación, experiencia y mantenimiento.
- Trabajar casos de SaaS, educación, sector público, industria, IA, nube y proveedores. Documentar diagramas, RACI, riesgos, decisiones, evidencias, indicadores, hallazgos y correctivos. Para producción incluir privacidad, acceso mínimo, revisión humana y aprobación de responsables.
- Verificar contribuciones de terceros, licencias y atribución. No incluir normas comerciales completas. No cambiar licencia sin autorización. Usar Python con uv, herramientas JS con pnpm si se incorporan. Mantener CI reproducible, sin secretos.
## Flujo por iteración
1. Inventariar clases, dependencias, fuentes, brechas y objetivos.
2. Presentar plan específico: archivos nuevos/modificados y riesgos de consistencia.
3. Desarrollar una unidad verificable con contenido, evidencia, ejercicios y pruebas.
4. Ejecutar python -m unittest discover -s tests -v y python tools/validate.py.
5. Actualizar manifest, malla, README y CHANGELOG. Informar contenidos reales, pendientes, límites y evidencias de prueba; no afirmar que clases planificadas o simulaciones equivalen a certificación.
## Criterios de cierre
Completitud curricular verificada, profundidad pedagógica, navegación consistente, simuladores originales, laboratorio DEMO ejecutable, procedimiento real adaptado, evidencia trazable, auditoría independiente simulada, documentación alta calidad y estado honesto. Mantener la versión 0.1.0 hasta una instrucción explícita de release posterior.

<!-- pie:inicio -->
---

### Navegación

| Sección | Enlaces |
|---|---|
| Aprender | [Empieza aquí](docs/EMPIEZA-AQUI.md) · [Malla](MALLA.md) · [Catálogo](docs/CATALOGO.md) · [Rutas](docs/RUTAS.md) · [Guía del estudiante](docs/GUIA-DEL-ESTUDIANTE.md) · [Guía del formador](docs/GUIA-DEL-FORMADOR.md) · [Glosario](docs/GLOSARIO.md) · [Preguntas frecuentes](docs/PREGUNTAS-FRECUENTES.md) |
| Practicar | [Laboratorios](labs/README.md) · [Plantillas](templates/README.md) · [Simulador](simulator/README.md) |
| Referencia | [Programa](docs/PROGRAMA.md) · [Alcance](docs/ALCANCE.md) · [Arquitectura](docs/ARQUITECTURA.md) · [Metodología](docs/METODOLOGIA.md) · [Competencias](docs/COMPETENCIAS.md) · [Estándares de evidencia](docs/ESTANDARES-DE-EVIDENCIA.md) · [Ética](docs/ETICA.md) · [Validación](docs/VALIDACION.md) · [Fuentes](docs/FUENTES.md) · [Repositorios](docs/REPOSITORIOS.md) |
| Proyecto | **Prompt maestro** · [Hoja de ruta](ROADMAP.md) · [Cambios](CHANGELOG.md) · [Contribuir](CONTRIBUTING.md) · [Seguridad](SECURITY.md) · [Soporte](SUPPORT.md) · [Código de conducta](CODE_OF_CONDUCT.md) · [Licencias](docs/LICENCIAS.md) · [Instalación](INSTALL.md) |

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](LICENSE); detalle en [Licencias](docs/LICENCIAS.md). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml) · [repositorio](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program)</sub>
