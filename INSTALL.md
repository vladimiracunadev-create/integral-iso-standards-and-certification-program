# Instalación y uso

<!-- cabecera:inicio -->
<div align="center">

**Integral ISO Standards and Certification Program · 16 bloques · 158 clases · 606 horas**

![Versión](https://img.shields.io/badge/versi%C3%B3n-0.1.0-e67e22?style=flat-square) ![Estado](https://img.shields.io/badge/estado-dise%C3%B1o%20curricular%20preliminar-a16207?style=flat-square) ![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=flat-square)

[🏠 Inicio](README.md) · [👋 Empieza aquí](docs/EMPIEZA-AQUI.md) · [📋 Malla](MALLA.md) · [🧭 Rutas](docs/RUTAS.md) · [🎓 Estudiante](docs/GUIA-DEL-ESTUDIANTE.md) · [🧑‍🏫 Formador](docs/GUIA-DEL-FORMADOR.md) · [📖 Glosario](docs/GLOSARIO.md) · [📚 Fuentes](docs/FUENTES.md) · [🧪 Laboratorios](labs/README.md) · [📝 Simulador](simulator/README.md) · [🤝 Contribuir](CONTRIBUTING.md)

</div>

**Versión 0.1.0 · Actualizado 2026-12-31 · Instalación y uso**

[Inicio](README.md)

---
<!-- cabecera:fin -->

## Para estudiar no necesitas instalar nada

Lee el programa directamente en GitHub: empieza en [Empieza aquí](docs/EMPIEZA-AQUI.md) o en la [malla](MALLA.md). Las herramientas son opcionales y sirven para validar el repositorio, ejecutar los laboratorios DEMO y practicar con el simulador.

## Requisitos

| Componente | Versión | Nota |
|---|---|---|
| Python | 3.10 o superior | Solo biblioteca estándar; **cero dependencias externas** |
| Git | Cualquiera reciente | Para clonar y contribuir |
| uv | Opcional | `uv run python tools/validate.py` |
| Navegador | Cualquiera moderno | Para el [visor local](viewer/README.md); funciona sin servidor ni Internet |

## Obtener el repositorio

```bash
git clone https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program.git
```

```bash
cd integral-iso-standards-and-certification-program
```

## Comprobar que funciona

```bash
python tools/validate.py
```

```bash
python -m unittest discover -s tests -v
```

Resultado esperado: `Validado: 16 bloques, 158 clases, 16 iniciales, 48 preguntas` y las pruebas en `OK`.

## Usar las herramientas

| Quiero… | Comando |
|---|---|
| Ejecutar un laboratorio DEMO | `python tools/lab.py labs/cases/seguridad/demo.json` |
| Guardar el reporte del laboratorio | `python tools/lab.py labs/cases/seguridad/demo.json --out /tmp/reporte.json` |
| Practicar con el simulador | `python simulator/quiz.py --blocks B04 B05 --count 6 --practice` |
| Regenerar índices derivados | `python tools/refresh_indexes.py` |
| Aplicar cabecera y pie a los `.md` | `python tools/layout.py` |
| Abrir el visor | Abrir `viewer/index.html` en el navegador |

## Problemas frecuentes

| Síntoma | Causa probable | Solución |
|---|---|---|
| `python: command not found` | En Linux/macOS el intérprete se llama `python3` | Usar `python3` en los comandos |
| `ModuleNotFoundError: tools` | Se ejecutó desde otra carpeta | Ejecutar siempre desde la raíz del repositorio |
| El visor aparece vacío | No se cargó `viewer/catalog.js` | Regenerar con `python tools/refresh_indexes.py` |

Más ayuda en [Soporte](SUPPORT.md).

<!-- pie:inicio -->
---

### Navegación

| Sección | Enlaces |
|---|---|
| Aprender | [Empieza aquí](docs/EMPIEZA-AQUI.md) · [Malla](MALLA.md) · [Catálogo](docs/CATALOGO.md) · [Rutas](docs/RUTAS.md) · [Guía del estudiante](docs/GUIA-DEL-ESTUDIANTE.md) · [Guía del formador](docs/GUIA-DEL-FORMADOR.md) · [Glosario](docs/GLOSARIO.md) · [Preguntas frecuentes](docs/PREGUNTAS-FRECUENTES.md) |
| Practicar | [Laboratorios](labs/README.md) · [Plantillas](templates/README.md) · [Simulador](simulator/README.md) |
| Referencia | [Programa](docs/PROGRAMA.md) · [Alcance](docs/ALCANCE.md) · [Arquitectura](docs/ARQUITECTURA.md) · [Metodología](docs/METODOLOGIA.md) · [Competencias](docs/COMPETENCIAS.md) · [Estándares de evidencia](docs/ESTANDARES-DE-EVIDENCIA.md) · [Ética](docs/ETICA.md) · [Validación](docs/VALIDACION.md) · [Fuentes](docs/FUENTES.md) · [Repositorios](docs/REPOSITORIOS.md) |
| Proyecto | [Prompt maestro](PROMPT-MAESTRO.md) · [Hoja de ruta](ROADMAP.md) · [Cambios](CHANGELOG.md) · [Contribuir](CONTRIBUTING.md) · [Seguridad](SECURITY.md) · [Soporte](SUPPORT.md) · [Código de conducta](CODE_OF_CONDUCT.md) · [Licencias](docs/LICENCIAS.md) · **Instalación** |

### Aviso de alcance

Material educativo original. No reproduce texto normativo ni preguntas reales de examen, no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN ni de ningún organismo de certificación o acreditación.

### Licencia

Código y materiales originales bajo [licencia MIT](LICENSE); detalle en [Licencias](docs/LICENCIAS.md). Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.

<sub>`integral-iso-standards-and-certification-program` · versión 0.1.0 · actualizado 2026-12-31 · [validación continua](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program/actions/workflows/validate.yml) · [repositorio](https://github.com/vladimiracunadev-create/integral-iso-standards-and-certification-program)</sub>
