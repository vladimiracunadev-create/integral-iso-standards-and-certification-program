# Integral ISO Standards and Certification Program

**Versión 0.1.0 · Español · Programa de aprendizaje independiente.**
Aprende a interpretar, implementar, auditar y demostrar competencias relacionadas con normas ISO, con énfasis en seguridad, IA, arquitectura y servicios TI.

## Alcance y estado
- **16 bloques, 158 clases previstas, 16 clases iniciales desarrolladas y 142 planificadas.** Las lecciones iniciales son semillas para expansión, no cursos completos.
- 10 familias centrales: ISO/IEC 27001, 42001, 20000-1, 27005, 27701, 38500 y 25010; ISO 9001, 22301 y 31000. Auditoría transversal ISO 19011 y evaluación de la conformidad.
- 11 laboratorios DEMO reproducibles, procedimientos para entorno real autorizado y diagramas SVG. No se ha ejecutado una implementación real.
- 48 preguntas originales y simulador CLI, sin preguntas reales de certificación.
- Rutas desde fundamentos a implementación, auditoría y roles de riesgo/gobernanza. No afirmar que todas las normas permiten certificar sistemas ni que todas ofrecen los mismos esquemas de personas.

## Navegación
- [Malla completa](MALLA.md)
- [Rutas profesionales](docs/RUTAS.md)
- [Metodología](docs/METODOLOGIA.md)
- [Glosario bilingüe](docs/GLOSARIO.md)
- [Fuentes oficiales](docs/FUENTES.md)
- [Repositorios externos](docs/REPOSITORIOS.md)
- [Laboratorios](labs/README.md)
- [Plantillas operativas](templates/README.md)
- [Simulador](simulator/README.md)
- [Prompt maestro](PROMPT-MAESTRO.md)
- [Cambios](CHANGELOG.md)

## Uso
Python 3.10+ sin dependencias externas. Con uv: `uv run python tools/validate.py`. Alternativamente:
```bash
python tools/validate.py
python -m unittest discover -s tests -v
python tools/lab.py labs/cases/seguridad/demo.json
python simulator/quiz.py --blocks B04 B05 --count 6 --practice
```
Los resultados de una simulación no constituyen certificación ni evidencia de experiencia profesional real.

## Licencia y atribución
Código y materiales originales bajo licencia MIT. Las normas ISO, marcas y contenido referenciado de terceros conservan sus derechos. No se distribuyen normas completas ni se atribuye aval a ISO ni a proveedores.
