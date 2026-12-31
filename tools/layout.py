"""Cabecera y pie uniformes para todos los .md del programa.

Uso:  python tools/layout.py          aplica a todos los .md
      python tools/layout.py --check  falla si algún .md no está al día
Solo la biblioteca estándar. Es idempotente: reemplaza lo que ya existe entre
las marcas <!-- cabecera:inicio/fin --> y <!-- pie:inicio -->.
"""
from pathlib import Path
import os, re, sys

ROOT = Path(__file__).resolve().parents[1]
VERSION = "0.1.0"
FECHA = "2026-12-31"
SLUG = "integral-iso-standards-and-certification-program"
TITULO = "Integral ISO Standards and Certification Program"
RESUMEN = "16 bloques · 158 clases · 606 horas"
GH = f"https://github.com/vladimiracunadev-create/{SLUG}"

HEADER_NAV = [
    ("🏠 Inicio", "README.md"), ("👋 Empieza aquí", "docs/EMPIEZA-AQUI.md"),
    ("📋 Malla", "MALLA.md"), ("🧭 Rutas", "docs/RUTAS.md"),
    ("🎓 Estudiante", "docs/GUIA-DEL-ESTUDIANTE.md"), ("🧑‍🏫 Formador", "docs/GUIA-DEL-FORMADOR.md"),
    ("📖 Glosario", "docs/GLOSARIO.md"), ("📚 Fuentes", "docs/FUENTES.md"),
    ("🧪 Laboratorios", "labs/README.md"), ("📝 Simulador", "simulator/README.md"),
    ("🤝 Contribuir", "CONTRIBUTING.md"),
]

FOOTER_GROUPS = [
    ("Aprender", [("Empieza aquí", "docs/EMPIEZA-AQUI.md"), ("Malla", "MALLA.md"), ("Catálogo", "docs/CATALOGO.md"),
                  ("Rutas", "docs/RUTAS.md"), ("Guía del estudiante", "docs/GUIA-DEL-ESTUDIANTE.md"),
                  ("Guía del formador", "docs/GUIA-DEL-FORMADOR.md"), ("Glosario", "docs/GLOSARIO.md"),
                  ("Preguntas frecuentes", "docs/PREGUNTAS-FRECUENTES.md")]),
    ("Practicar", [("Laboratorios", "labs/README.md"), ("Plantillas", "templates/README.md"),
                   ("Simulador", "simulator/README.md")]),
    ("Referencia", [("Programa", "docs/PROGRAMA.md"), ("Alcance", "docs/ALCANCE.md"), ("Arquitectura", "docs/ARQUITECTURA.md"),
                    ("Metodología", "docs/METODOLOGIA.md"), ("Competencias", "docs/COMPETENCIAS.md"),
                    ("Estándares de evidencia", "docs/ESTANDARES-DE-EVIDENCIA.md"), ("Ética", "docs/ETICA.md"),
                    ("Validación", "docs/VALIDACION.md"), ("Fuentes", "docs/FUENTES.md"),
                    ("Repositorios", "docs/REPOSITORIOS.md")]),
    ("Proyecto", [("Prompt maestro", "PROMPT-MAESTRO.md"), ("Hoja de ruta", "ROADMAP.md"), ("Cambios", "CHANGELOG.md"),
                  ("Contribuir", "CONTRIBUTING.md"), ("Seguridad", "SECURITY.md"), ("Soporte", "SUPPORT.md"),
                  ("Código de conducta", "CODE_OF_CONDUCT.md"), ("Licencias", "docs/LICENCIAS.md"),
                  ("Instalación", "INSTALL.md")]),
]

AVISO = ("Material educativo original. No reproduce texto normativo ni preguntas reales de examen, "
         "no constituye certificación, auditoría ni asesoría legal, y no implica aval de ISO, del INN "
         "ni de ningún organismo de certificación o acreditación.")

# Estado por documento (texto de la línea de portada)
ESTADOS = {
    "README.md": "Índice general del programa", "MALLA.md": "16 bloques · 158 clases",
    "CHANGELOG.md": "Historial de versiones", "PROMPT-MAESTRO.md": "Guía de desarrollo asistido",
    "CONTRIBUTING.md": "Cómo contribuir", "AGENTS.md": "Reglas para agentes de desarrollo",
    "SECURITY.md": "Política de seguridad", "SUPPORT.md": "Canales de soporte",
    "CODE_OF_CONDUCT.md": "Código de conducta", "ROADMAP.md": "Hoja de ruta por fases",
    "INSTALL.md": "Instalación y uso", "TRADEMARKS.md": "Marcas y nombres",
    "THIRD_PARTY_NOTICES.md": "Avisos de terceros", "LICENSE-CONTENT.md": "Licencia del contenido",
    "LICENSING_AUDIT.md": "Auditoría de licencias", "DATA_LICENSES.md": "Licencias de datos",
    "docs/README.md": "Índice de documentación", "docs/CATALOGO.md": "Catálogo de las 158 clases",
    "docs/RUTAS.md": "Rutas educativas, no acreditaciones", "docs/METODOLOGIA.md": "Estándar pedagógico vigente",
    "docs/GLOSARIO.md": "Términos ES/EN", "docs/FUENTES.md": "Consulta de catálogo 2026-12-31",
    "docs/REPOSITORIOS.md": "Proyectos externos observados", "docs/EMPIEZA-AQUI.md": "Primera visita",
    "docs/ALCANCE.md": "Qué cubre y qué no", "docs/PROGRAMA.md": "Visión general del programa",
    "docs/ARQUITECTURA.md": "Cómo está organizado el repositorio", "docs/COMPETENCIAS.md": "Niveles y rúbrica",
    "docs/ESTANDARES-DE-EVIDENCIA.md": "Qué cuenta como evidencia", "docs/ETICA.md": "Compromisos éticos",
    "docs/VALIDACION.md": "Diseño de validación (no ejecutado)", "docs/GUIA-DEL-ESTUDIANTE.md": "Cómo estudiar",
    "docs/GUIA-DEL-FORMADOR.md": "Cómo acompañar", "docs/PREGUNTAS-FRECUENTES.md": "Preguntas frecuentes",
    "docs/GOBERNANZA-CURRICULAR.md": "Reglas de evolución del currículo", "docs/HOJA-DE-RUTA.md": "Etapas del programa",
    "docs/LICENCIAS.md": "Licencias y procedencia", "docs/INTEGRACION-ECOSISTEMA.md": "Relación con otros programas",
    "labs/README.md": "11 laboratorios DEMO", "templates/README.md": "6 plantillas CSV",
    "simulator/README.md": "48 preguntas originales", "viewer/README.md": "Visor local sin dependencias",
}


def rel(src: str, dst: str) -> str:
    base = str(Path(src).parent)
    return os.path.relpath(dst, base if base != "." else ".").replace("\\", "/")


def estado(src: str) -> str:
    if src in ESTADOS:
        return ESTADOS[src]
    m = re.match(r"clases/(B\d+)/C(\d{4})\.md$", src)
    if m:
        return f"Clase {m.group(2)} · bloque {m.group(1)} · lección inicial"
    m = re.match(r"clases/(B\d+)/README\.md$", src)
    if m:
        return f"Índice del bloque {m.group(1)}"
    if src.startswith("labs/cases/"):
        return "Caso DEMO con datos sintéticos"
    return "Documento del programa"


def trail(src: str):
    t = [("Inicio", "README.md")]
    if src.startswith("docs/") and src != "docs/README.md":
        t.append(("Documentación", "docs/README.md"))
    elif src.startswith("clases/B") and not src.endswith("README.md"):
        t += [("Malla", "MALLA.md"), ("Bloque " + src.split("/")[1], f"clases/{src.split('/')[1]}/README.md")]
    elif src.startswith("clases/"):
        t.append(("Malla", "MALLA.md"))
    elif src.startswith("labs/cases/"):
        t.append(("Laboratorios", "labs/README.md"))
    elif src not in ("README.md", "MALLA.md") and src.count("/") == 0:
        pass
    if src == "README.md":
        return []
    return t


def cabecera(src: str) -> str:
    nav = " · ".join(f"[{n}]({rel(src, d)})" for n, d in HEADER_NAV if d != src)
    migas = " › ".join(f"[{n}]({rel(src, d)})" for n, d in trail(src))
    out = ["<!-- cabecera:inicio -->", '<div align="center">', "",
           f"**{TITULO} · {RESUMEN}**", "",
           f"![Versión](https://img.shields.io/badge/versi%C3%B3n-{VERSION}-e67e22?style=flat-square) "
           f"![Estado](https://img.shields.io/badge/estado-dise%C3%B1o%20curricular%20preliminar-a16207?style=flat-square) "
           f"![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=flat-square)", "",
           nav, "", "</div>", "",
           f"**Versión {VERSION} · Actualizado {FECHA} · {estado(src)}**"]
    if migas:
        out += ["", migas]
    out += ["", "---", "<!-- cabecera:fin -->"]
    return "\n".join(out)


def pie(src: str) -> str:
    filas = []
    for grupo, items in FOOTER_GROUPS:
        enlaces = " · ".join(f"**{n}**" if d == src else f"[{n}]({rel(src, d)})" for n, d in items)
        filas.append(f"| {grupo} | {enlaces} |")
    tabla = "| Sección | Enlaces |\n|---|---|\n" + "\n".join(filas)
    return (
        "<!-- pie:inicio -->\n---\n\n"
        f"### Navegación\n\n{tabla}\n\n"
        f"### Aviso de alcance\n\n{AVISO}\n\n"
        "### Licencia\n\n"
        f"Código y materiales originales bajo [licencia MIT]({rel(src, 'LICENSE')}); detalle en [Licencias]({rel(src, 'docs/LICENCIAS.md')}). "
        "Las normas ISO, marcas y contenidos de terceros conservan sus derechos; se citan, no se copian.\n\n"
        f"<sub>`{SLUG}` · versión {VERSION} · actualizado {FECHA} · "
        f"[validación continua]({GH}/actions/workflows/validate.yml) · [repositorio]({GH})</sub>\n"
    )


def decorate(src: str, text: str) -> str:
    """Devuelve `text` con cabecera y pie vigentes. `src` es la ruta relativa al repo."""
    text = re.sub(r"<!-- (portada|cabecera:inicio) -->.*?<!-- (fin-portada|cabecera:fin) -->\n?", "", text, flags=re.S)
    for marca in ("<!-- pie:inicio -->", "<!-- pie -->"):
        i = text.find(marca)
        if i != -1:
            text = text[:i]
    text = text.rstrip("\n")
    lines = text.split("\n")
    assert lines[0].startswith("# "), f"{src}: debe empezar con un H1"
    cuerpo = "\n".join(lines[1:]).strip("\n")
    partes = [lines[0], ""]
    if src != "README.md":
        partes += [cabecera(src), ""]
    partes += [cuerpo, "", pie(src)]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(partes))


def md_files():
    for p in sorted(ROOT.rglob("*.md")):
        r = p.relative_to(ROOT)
        if r.parts[0] in {".git", ".venv", "node_modules"} or ".github" in r.parts[:1]:
            continue
        yield p


def main(check=False):
    cambiados = []
    for p in md_files():
        src = str(p.relative_to(ROOT))
        actual = p.read_text(encoding="utf-8")
        nuevo = decorate(src, actual)
        if nuevo != actual:
            cambiados.append(src)
            if not check:
                p.write_text(nuevo, encoding="utf-8")
    if check:
        if cambiados:
            print("Cabecera/pie desactualizados:", *cambiados, sep="\n  ")
            sys.exit(1)
        print("Cabecera y pie al día.")
    else:
        print(f"{len(cambiados)} archivos actualizados.")


if __name__ == "__main__":
    main("--check" in sys.argv)
