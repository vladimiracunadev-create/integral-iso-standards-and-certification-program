"""Genera un reporte formativo de riesgos y evidencia. No realiza auditorías ISO."""
from pathlib import Path
import argparse, json
def evaluate(case):
    ev={x["id"]:x for x in case["evidence"]}
    controls={x["id"]:x for x in case["controls"]}
    if len(ev)!=len(case["evidence"]) or len(controls)!=len(case["controls"]):
        raise ValueError("Identificadores duplicados")
    results=[]
    for c in controls.values():
        e=ev.get(c["evidence_id"])
        verified=bool(e and e.get("status")=="verified" and e.get("reviewer","").strip())
        results.append({"control":c["id"],"criterion":c["criterion"],"evidence":c["evidence_id"],"status":"evidencia revisada (simulada)" if verified else "brecha de evidencia","verified":verified})
    risks=[]
    for r in case["risks"]:
        vals=[r[k] for k in ("likelihood","impact","residual_likelihood","residual_impact")]
        if any(type(v)!=int or not 1<=v<=5 for v in vals) or r["control_id"] not in controls:
            raise ValueError("Escala o referencia inválida")
        a,b,c,d=vals
        risks.append({"risk":r["id"],"inherent":a*b,"residual_estimated":c*d,"method":"producto ordinal 1–25, no probabilidad ni pérdida monetaria", "requires_human_review":True})
    total=len(results); verified=sum(x["verified"] for x in results)
    return {"case":case["id"],"disclaimer":"DEMO educativo. Cobertura de evidencia no equivale a conformidad ISO.", "evidence_coverage_pct":round(100*verified/total,2) if total else None,"controls":results,"risks":risks}
def main():
    p=argparse.ArgumentParser();p.add_argument("case",type=Path);p.add_argument("--out",type=Path)
    args=p.parse_args();result=json.dumps(evaluate(json.loads(args.case.read_text(encoding="utf-8"))),ensure_ascii=False,indent=2)
    if args.out: args.out.write_text(result+"\n",encoding="utf-8")
    print(result)
if __name__=="__main__":main()
