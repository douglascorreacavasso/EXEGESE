import copy,json,unittest
from pathlib import Path
from exegese.core import interpret,ClarificationRequired
from exegese.dag import preview_dag
ROOT=Path(__file__).resolve().parents[1]
class D7(unittest.TestCase):
    def setUp(self):
        self.m=json.loads((ROOT/"exemplos/mission.json").read_text())
        self.m["allowed_capabilities"]=["files.list","files.word_count","files.line_count"]
        self.steps=[{"task_id":"task-001","instruction":"listar arquivos","depends_on":[]},
                    {"task_id":"task-002","instruction":"contar palavras de a.txt","depends_on":["task-001"]},
                    {"task_id":"task-003","instruction":"contar linhas de a.txt","depends_on":["task-001"]}]
    def test_word_grammar(self):
        c=interpret(self.m,"t","conte as palavras de a.txt")
        self.assertEqual((c["capability"],c["inputs"]),("files.word_count",{"path":"a.txt"}))
    def test_branching_dag(self):
        cs=preview_dag(self.m,self.steps)
        self.assertEqual([c["depends_on"] for c in cs],[[],["task-001"],["task-001"]])
    def test_cycle(self):
        self.steps[0]["depends_on"]=["task-003"]
        with self.assertRaises(ValueError):preview_dag(self.m,self.steps)
    def test_foreign_dependency_duplicate_id(self):
        for variant in ("foreign","duplicate"):
            s=copy.deepcopy(self.steps)
            if variant=="foreign":s[1]["depends_on"]=["unknown"]
            else:s[2]["task_id"]=s[1]["task_id"]
            with self.subTest(variant=variant),self.assertRaises(ValueError):preview_dag(self.m,s)
    def test_denied_or_ambiguous_atomic(self):
        for instruction,exc in [("calcular sha256 de a.txt",PermissionError),("improvise",ClarificationRequired)]:
            s=copy.deepcopy(self.steps);s[2]["instruction"]=instruction
            with self.subTest(instruction=instruction),self.assertRaises(exc):preview_dag(self.m,s)
    def test_budget_catalog(self):
        self.m["budget"]["max_tasks"]=2
        with self.assertRaises(ValueError):preview_dag(self.m,self.steps)
        self.m["budget"]["max_tasks"]=3
        with self.assertRaises(PermissionError):preview_dag(self.m,self.steps,executor_catalog={"files.list":{"version":"1.0.0","effect":"read_only"}})
