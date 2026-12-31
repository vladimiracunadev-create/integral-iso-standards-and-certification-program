"""Regenera los índices derivados a partir de curriculum.json y docs/.

Fuente canónica: curriculum.json (bloques y clases), docs/RUTAS.md (rutas),
docs/GLOSARIO.md (glosario) y docs/FUENTES.md (fuentes).
Genera: data/catalog.json, data/catalog.csv, data/glossary.csv, viewer/catalog.js,
docs/CATALOGO.md y clases/Bxx/README.md. Nunca modifica el texto de una clase.

  python tools/refresh_indexes.py          escribe los derivados
  python tools/refresh_indexes.py --check  falla si algún derivado está desactualizado
"""
from pathlib import Path
import csv, io, json, re, sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import layout  # noqa: E402

ROOT = layout.ROOT


def table_rows(md_path):
    rows = []
    for line in (ROOT / md_path).read_text(encoding="utf-8").splitlines():
        if line.startswith("|") and not re.match(r"^\|[\s:|-]+\|$", line):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            rows.append(cells)
    return rows[1:]  # sin encabezado


def expand_blocks(text, valid):
    ids = []
    for a, b in re.findall(r"B(\d{2})(?:\s*[–-]\s*B(\d{2}))?", text):
        lo, hi = int(a), int(b or a)
        ids += [f"B{n:02d}" for n in range(lo, hi + 1) if f"B{n:02d}" in valid]
    return ids


def build_data():
    blocks = json.loads((ROOT / "curriculum.json").read_text(encoding="utf-8"))
    valid = {b["id"] for b in blocks}
    lessons_flat = [l for b in blocks for l in b["lessons"]]
    out_blocks = []
    for b in blocks:
        ls = []
        for i, l in enumerate(b["lessons"]):
            n = l["number"]
            ls.append({
                "id": l["id"], "number": n, "local_id": f"{b['id']}-C{i + 1:02d}", "title": l["title"],
                "status": l["status"], "path": l["file"], "hours": l["hours"], "level": l["level"],
                "prerequisites": l["prerequisites"],
                "previous": f"C{n - 1:04d}" if n > 1 else None,
                "next": f"C{n + 1:04d}" if n < len(lessons_flat) else None,
            })
        out_blocks.append({
            "id": b["id"], "title": b["title"], "standard": b["standard"], "first": b["first"], "last": b["last"],
            "hours": sum(x["hours"] for x in b["lessons"]), "lessons": ls,
        })
    roles = []
    for cells in table_rows("docs/RUTAS.md"):
        if len(cells) == 4 and re.search(r"B\d\d", cells[2]):
            roles.append({"name": cells[0], "nature": cells[1], "blocks_text": cells[2], "goal": cells[3],
                          "block_ids": expand_blocks(cells[2], valid)})
    glossary = [{"term": c[0], "simple": c[1], "formal": c[2]} for c in table_rows("docs/GLOSARIO.md") if len(c) == 3]
    sources = [{"name": c[0], "url": c[1], "scope": c[2]} for c in table_rows("docs/FUENTES.md")
               if len(c) == 3 and c[1].startswith("http")]
    developed = sum(1 for l in lessons_flat if l["status"] == "desarrollada-inicial")
    return {
        "schema_version": "1.0", "version": layout.VERSION, "status": "preliminary",
        "title": layout.TITULO, "slug": layout.SLUG,
        "scope": "Normas ISO, esquemas de certificación de personas y evaluación de la conformidad: interpretar, implementar, auditar y demostrar competencias.",
        "boundary": "Programa educativo independiente: no certifica ni acredita, y no reproduce normas ni exámenes reales.",
        "totals": {"blocks": len(blocks), "lessons": len(lessons_flat), "developed": developed,
                   "planned": len(lessons_flat) - developed, "hours": sum(l["hours"] for l in lessons_flat)},
        "blocks": out_blocks, "roles": roles, "glossary": glossary, "sources": sources,
    }


def csv_text(fields, rows):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=fields, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return "\ufeff" + buf.getvalue()


def catalogo_md(data):
    t = data["totals"]
    out = ["# Catálogo curricular", "",
           f"{t['blocks']} bloques, {t['lessons']} clases ({t['developed']} iniciales desarrolladas, {t['planned']} planificadas), "
           f"{t['hours']} horas estimadas. Numeración global y consecutiva; cada bloque tiene tamaño variable. "
           "Este archivo se genera con `python tools/refresh_indexes.py`; no editar a mano.", ""]
    for b in data["blocks"]:
        out += [f"## [{b['id']} · {b['title']}](../clases/{b['id']}/README.md) ({len(b['lessons'])} clases · {b['hours']} h)", "",
                f"Referencia: {b['standard']} · clases {b['first']:04d}–{b['last']:04d}", "",
                "| Clase | Título | Nivel | Horas | Estado |", "|---|---|---|---:|---|"]
        for l in b["lessons"]:
            titulo = f"[{l['title']}](../{l['path']})" if l["path"] else l["title"]
            out.append(f"| {l['id']} | {titulo} | {l['level']} | {l['hours']} | {l['status']} |")
        out.append("")
    return "\n".join(out)


def bloque_md(data, b, i):
    blocks = data["blocks"]
    prev_b = f"[← {blocks[i - 1]['id']}](../{blocks[i - 1]['id']}/README.md)" if i > 0 else None
    next_b = f"[{blocks[i + 1]['id']} →](../{blocks[i + 1]['id']}/README.md)" if i < len(blocks) - 1 else None
    nav = " · ".join(x for x in [prev_b, "[Catálogo](../../docs/CATALOGO.md)", next_b] if x)
    dev = sum(1 for l in b["lessons"] if l["status"] == "desarrollada-inicial")
    out = [f"# {b['id']} · {b['title']}", "", nav, "",
           f"**Referencia:** {b['standard']} · **Clases:** {len(b['lessons'])} ({b['first']:04d}–{b['last']:04d}) · "
           f"**Horas estimadas:** {b['hours']} · **Desarrolladas:** {dev} · **Planificadas:** {len(b['lessons']) - dev}", "",
           "## Clases", "",
           "| Clase | Título | Nivel | Horas | Prerrequisitos | Estado |", "|---|---|---|---:|---|---|"]
    for l in b["lessons"]:
        titulo = f"[{l['title']}]({l['path'].split('/')[-1]})" if l["path"] else l["title"]
        pre = ", ".join(l["prerequisites"]) or "—"
        out.append(f"| {l['id']} | {titulo} | {l['level']} | {l['hours']} | {pre} | {l['status']} |")
    out += ["", "Las clases planificadas no tienen archivo: se crean solo cuando su contenido existe y fue revisado. "
            "Ver [gobernanza curricular](../../docs/GOBERNANZA-CURRICULAR.md)."]
    return "\n".join(out)


def outputs():
    data = build_data()
    res = {}
    j = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    res["data/catalog.json"] = j
    fields = ["id", "local_id", "block_id", "number", "title", "level", "hours", "status", "path", "previous", "next"]
    rows = [{**{k: l.get(k) for k in fields if k != "block_id"}, "block_id": b["id"]}
            for b in data["blocks"] for l in b["lessons"]]
    res["data/catalog.csv"] = csv_text(fields, rows)
    res["data/glossary.csv"] = csv_text(["term", "simple", "formal"], data["glossary"])
    res["viewer/catalog.js"] = "window.CURRICULUM = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n"
    res["docs/CATALOGO.md"] = layout.decorate("docs/CATALOGO.md", catalogo_md(data))
    for i, b in enumerate(data["blocks"]):
        p = f"clases/{b['id']}/README.md"
        res[p] = layout.decorate(p, bloque_md(data, b, i))
    return res


def main(check=False):
    stale = []
    for rel, content in outputs().items():
        p = ROOT / rel
        if not p.exists() or p.read_text(encoding="utf-8") != content:
            stale.append(rel)
            if not check:
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(content, encoding="utf-8", newline="")
    if check:
        if stale:
            print("Índices derivados desactualizados (ejecuta tools/refresh_indexes.py):", *stale, sep="\n  ")
            sys.exit(1)
        print("Índices derivados al día.")
    else:
        print(f"Índices derivados actualizados ({len(stale)} archivos cambiados). No se modificó ninguna clase.")


if __name__ == "__main__":
    main("--check" in sys.argv)
