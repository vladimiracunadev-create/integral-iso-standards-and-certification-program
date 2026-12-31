import unittest, json
from pathlib import Path
from tools.validate import validate
from tools.lab import evaluate
from simulator.quiz import load,session
R=Path(__file__).resolve().parents[1]
class TestProgram(unittest.TestCase):
    def test_curriculum(self):validate()
    def test_demo_cases(self):
        cases=list((R/"labs/cases").glob("*/demo.json"))
        self.assertEqual(len(cases),11)
        for case in cases:
            report=evaluate(json.loads(case.read_text(encoding="utf-8")))
            self.assertEqual(report["evidence_coverage_pct"],50)
            self.assertTrue(report["risks"][0]["requires_human_review"])
    def test_quiz_filter_and_shuffle(self):
        bank=load();s=session(bank,["B04","B15"],6,42)
        self.assertEqual(len(s),6)
        for q in s:
            orig=next(x for x in bank if x["id"]==q["id"])
            self.assertEqual(q["options"][q["answer"]],orig["options"][orig["answer"]])
    def test_quiz_invalid(self):
        with self.assertRaises(ValueError):session(load(),["B99"])
    def test_missing_evidence(self):
        case=json.loads((R/"labs/cases/seguridad/demo.json").read_text())
        case["evidence"]=[]
        self.assertEqual(evaluate(case)["evidence_coverage_pct"],0)
if __name__=="__main__":unittest.main()
