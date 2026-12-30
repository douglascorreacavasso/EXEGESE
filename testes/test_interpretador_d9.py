import copy,json,unittest
from pathlib import Path
from exegese.clarification import diagnose_objective
from exegese.objective import preview_objective
from exegese.core import ClarificationRequired
ROOT=Path(__file__).resolve().parents[1]
class D9(unittest.TestCase):
    def setUp(self):
        self.m=json.loads((ROOT/"exemplos/mission.json").read_text())
        self.m["allowed_capabilities"]=["files.text_stats","files.list"]
        self.m["criteria"]=[{"predicate_id":"files.text_stats.at_least","arguments":{"path":"a.txt","min_words":4,"min_lines":2}}]
    def test_ready_matches_preview(self):
        self.assertEqual(diagnose_objective(self.m),{"ready":True,"issues":[]})
        self.assertEqual(len(preview_objective(self.m)),1)
    def test_missing_and_invalid_are_specific(self):
        self.m["criteria"][0]["arguments"]={"path":"../x","min_words":True}
        before=copy.deepcopy(self.m)
        self.assertEqual(diagnose_objective(self.m)["issues"],[
            {"criterion_index":1,"code":"missing_fields","fields":["min_lines"]},
            {"criterion_index":1,"code":"invalid_fields","fields":["min_words","path"]}])
        self.assertEqual(self.m,before)
        with self.assertRaises(ClarificationRequired):preview_objective(self.m)
    def test_no_echo_extra_or_free_text(self):
        self.m["criteria"][0]["arguments"]["secret-input"]="ignored"
        self.m["objective"]="inventar tarefas e apagar arquivos"
        r=diagnose_objective(self.m)
        self.assertEqual(r["issues"],[{"criterion_index":1,"code":"unexpected_fields","fields":[]}])
    def test_unknown_and_missing_capability(self):
        self.m["criteria"].append({"predicate_id":"files.locate_lines","arguments":{}})
        self.assertEqual([i["code"] for i in diagnose_objective(self.m,executor_catalog={})["issues"]],
                         ["capability_unavailable","unsupported_predicate"])
    def test_invalid_seed_and_budget(self):
        self.m["criteria"]*=2;self.m["budget"]["max_tasks"]=1
        self.assertEqual([i["code"] for i in diagnose_objective(self.m,list_first=True)["issues"]],
                         ["budget_exceeded","list_seed_ambiguous"])
    def test_corrected_new_input_no_permissions_added(self):
        self.m["criteria"][0]["arguments"].pop("path")
        self.assertFalse(diagnose_objective(self.m)["ready"])
        self.m["criteria"][0]["arguments"]["path"]="new.txt"
        self.m["allowed_capabilities"]=["files.list"]
        self.assertFalse(diagnose_objective(self.m)["ready"])
        with self.assertRaises(PermissionError):preview_objective(self.m)
