import copy,json,unittest
from pathlib import Path
from exegese.core import ClarificationRequired,interpret
from exegese.objective import preview_objective
ROOT=Path(__file__).resolve().parents[1]
class D8(unittest.TestCase):
    def setUp(self):
        self.m=json.loads((ROOT/"exemplos/mission.json").read_text())
        self.m["allowed_capabilities"]=["files.list","files.text_stats","files.sha256"]
        self.m["criteria"]=[{"predicate_id":"files.text_stats.at_least","arguments":{"path":"a.txt","min_words":3,"min_lines":2}},
                            {"predicate_id":"files.list.contains_any","arguments":{"min_count":1}},
                            {"predicate_id":"files.sha256.verified","arguments":{"path":"a.txt"}}]
    def test_metrics_grammar(self):
        c=interpret(self.m,"t","medir texto de a.txt")
        self.assertEqual((c["capability"],c["inputs"]),("files.text_stats",{"path":"a.txt"}))
    def test_compile_independent_and_list_first(self):
        cs=preview_objective(self.m)
        self.assertEqual([c["capability"] for c in cs],["files.text_stats","files.list","files.sha256"])
        self.assertEqual([c["depends_on"] for c in cs],[[],[],[]])
        self.assertEqual([c["depends_on"] for c in preview_objective(self.m,list_first=True)],[["task-002"],[],["task-002"]])
    def test_no_inference_from_free_objective(self):
        self.m["objective"]="mande excluir tudo"
        self.assertEqual(preview_objective(self.m)[0]["inputs"],{"path":"a.txt"})
    def test_unknown_and_invalid_threshold(self):
        for crit in [{"predicate_id":"files.locate_lines","arguments":{"min_lines":3,"max_candidates":2,"wave_size":1}},
                     {"predicate_id":"files.text_stats.at_least","arguments":{"path":"a.txt","min_words":True,"min_lines":2}},
                     {"predicate_id":"files.text_stats.at_least","arguments":{"path":"../a.txt","min_words":3,"min_lines":2}}]:
            m=copy.deepcopy(self.m);m["criteria"][0]=crit
            with self.subTest(crit=crit),self.assertRaises(ClarificationRequired):preview_objective(m)
    def test_list_first_requires_single_seed(self):
        self.m["criteria"].pop(1)
        with self.assertRaises(ClarificationRequired):preview_objective(self.m,list_first=True)
    def test_catalog_and_budget(self):
        with self.assertRaises(PermissionError):preview_objective(self.m,executor_catalog={})
        self.m["budget"]["max_tasks"]=1
        with self.assertRaises(ValueError):preview_objective(self.m)
