"""Simulador formativo de preguntas originales; no representa examen oficial."""
from pathlib import Path
import argparse, random, json
BANK=Path(__file__).with_name("questions.json")
def load():return json.loads(BANK.read_text(encoding="utf-8"))
def session(bank,blocks=None,count=10,seed=None):
    rng=random.Random(seed)
    pool=[q for q in bank if not blocks or q["block"] in blocks]
    if not pool: raise ValueError("No hay preguntas en los bloques seleccionados")
    if count<=0: raise ValueError("Cantidad debe ser positiva")
    picked=rng.sample(pool,min(len(pool),count))
    result=[]
    for q in picked:
        order=list(range(len(q["options"])));rng.shuffle(order)
        result.append({**q,"options":[q["options"][i] for i in order],"answer":order.index(q["answer"])})
    return result
def main():
    p=argparse.ArgumentParser();p.add_argument("--blocks",nargs="+");p.add_argument("--count",type=int,default=10);p.add_argument("--seed",type=int);p.add_argument("--practice",action="store_true");p.add_argument("--out",type=Path)
    a=p.parse_args(); qs=session(load(),a.blocks,a.count,a.seed); scored=[]
    for n,q in enumerate(qs,1):
        print(f"\n{n}. {q['question']}")
        for i,opt in enumerate(q["options"],1):print(f"  {i}) {opt}")
        while True:
            try:
                x=int(input("Respuesta: "))-1
            except ValueError:continue
            if 0<=x<len(q["options"]):break
        ok=x==q["answer"];scored.append({"id":q["id"],"block":q["block"],"correct":ok,"answer":q["options"][q["answer"]],"explanation":q["explanation"]})
        if a.practice:print(("Correcto. " if ok else "Incorrecto. ")+q["explanation"])
    by={}
    for r in scored:
        d=by.setdefault(r["block"],[0,0]);d[0]+=int(r["correct"]);d[1]+=1
    total=sum(r["correct"] for r in scored)
    result={"scope":"simulador educativo no oficial","correct":total,"total":len(scored),"pct":round(total/len(scored)*100,1),"by_block":by,"review":scored}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if a.out:a.out.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
if __name__=="__main__":main()
