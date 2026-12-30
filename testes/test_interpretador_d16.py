"""D16: diagnosticar metas incompatíveis sem reescrever critérios."""
import copy,json,unittest
from pathlib import Path
from exegese.objective import preview_objective
from exegese.clarification import diagnose_objective
from exegese.core import ClarificationRequired

class D16(unittest.TestCase):
    def setUp(self):
        self.m=json.loads((Path(__file__).resolve().parents[1]/"exemplos/mission.json").read_text())
        self.m["allowed_capabilities"]=["files.stat","files.text_count","files.sha256"]
        self.m["criteria"]=[{"predicate_id":"files.stat.size_is","arguments":{"path":"a.txt","bytes":3}},
                           {"predicate_id":"files.stat.size_at_most","arguments":{"path":"a.txt","max_bytes":2}}]

    def test_conflict_diagnosed_not_compiled(self):
        old=copy.deepcopy(self.m);d=diagnose_objective(self.m)
        self.assertFalse(d["ready"])
        self.assertIn("contradictory_criteria",[i["code"] for i in d["issues"]])
        with self.assertRaises(ClarificationRequired):preview_objective(self.m)
        self.assertEqual(self.m,old)

    def test_minimum_bytes_unicode_conflict(self):
        self.m["criteria"][1]={"predicate_id":"files.text_count.at_least","arguments":{"path":"a.txt","needle":"é","min_count":2}}
        self.assertFalse(diagnose_objective(self.m)["ready"])
        with self.assertRaises(ClarificationRequired):preview_objective(self.m)

    def test_different_paths_are_independent(self):
        self.m["criteria"][1]["arguments"]["path"]="b.txt"
        self.assertTrue(diagnose_objective(self.m)["ready"])
        self.assertEqual([c["task_id"] for c in preview_objective(self.m)],["task-001","task-002"])
