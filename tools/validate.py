from pathlib import Path
import json, re
R=Path(__file__).resolve().parents[1]
def validate():
    blocks=json.loads((R/"curriculum.json").read_text(encoding="utf-8"))
    questions=json.loads((R/"simulator/questions.json").read_text(encoding="utf-8"))
    nums=[];ids=set();paths=set()
    for b in blocks:
        lessons=b["lessons"]
        assert lessons[0]["number"]==b["first"] and lessons[-1]["number"]==b["last"]
        for l in lessons:
            n=l["number"];nums.append(n)
            assert l["id"]==f"C{n:04d}" and l["id"] not in ids
            assert all(p in ids for p in l["prerequisites"])
            ids.add(l["id"])
            if l["status"]=="desarrollada-inicial":
                p=R/l["file"];assert p.is_file() and p not in paths
                assert p.read_text(encoding="utf-8").startswith(f"# Clase {n:04d}")
                paths.add(p)
            else:assert l["status"]=="planificada" and l["file"] is None
    assert nums==list(range(1,len(nums)+1))
    assert len({q["id"] for q in questions})==len(questions)
    for q in questions:
        assert q["block"] in {b["id"] for b in blocks}
        assert len(set(q["options"]))==len(q["options"]) and 0<=q["answer"]<len(q["options"])
    for f in R.rglob("*.md"):
        for link in re.findall(r"\[[^\]]*\]\(([^)]+)\)",f.read_text(encoding="utf-8")):
            if "://" not in link and not link.startswith("#"):
                assert (f.parent/link.split("#")[0]).exists(),(f,link)
    required=["README.md","AGENTS.md","SECURITY.md","SUPPORT.md","CODE_OF_CONDUCT.md","CONTRIBUTING.md","ROADMAP.md","INSTALL.md","CITATION.cff","TRADEMARKS.md","THIRD_PARTY_NOTICES.md","LICENSE-CONTENT.md","LICENSING_AUDIT.md","DATA_LICENSES.md","CHANGELOG.md","LICENSE","MALLA.md","PROMPT-MAESTRO.md",
      "docs/EMPIEZA-AQUI.md","docs/ALCANCE.md","docs/PROGRAMA.md","docs/ARQUITECTURA.md","docs/COMPETENCIAS.md","docs/ESTANDARES-DE-EVIDENCIA.md","docs/ETICA.md","docs/VALIDACION.md","docs/GUIA-DEL-ESTUDIANTE.md","docs/GUIA-DEL-FORMADOR.md","docs/PREGUNTAS-FRECUENTES.md","docs/METODOLOGIA.md","docs/GLOSARIO.md","docs/RUTAS.md","docs/FUENTES.md","docs/REPOSITORIOS.md","docs/CATALOGO.md","docs/GOBERNANZA-CURRICULAR.md","docs/HOJA-DE-RUTA.md","docs/LICENCIAS.md","docs/INTEGRACION-ECOSISTEMA.md",
      "viewer/index.html","viewer/app.js","viewer/style.css","viewer/catalog.js","data/catalog.json","data/catalog.csv","data/glossary.csv",".github/workflows/validate.yml",".github/workflows/pages.yml",".github/pull_request_template.md"]
    for r in required: assert (R/r).is_file(),("falta",r)
    for b in blocks: assert (R/f"clases/{b['id']}/README.md").is_file(),("falta índice",b["id"])
    print(f"Validado: {len(blocks)} bloques, {len(nums)} clases, {len(paths)} iniciales, {len(questions)} preguntas")
if __name__=="__main__":validate()
