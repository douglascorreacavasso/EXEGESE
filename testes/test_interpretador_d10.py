import copy, hashlib, json, unittest
from pathlib import Path
from exegese.objective import preview_objective,seed_choices
from exegese.clarification import diagnose_objective
from exegese.core import ClarificationRequired
ROOT=Path(__file__).resolve().parents[1]
class D10(unittest.TestCase):
    def setUp(self):
        self.m=json.loads((ROOT/"exemplos/mission.json").read_text())
        self.m["allowed_capabilities"]=["files.sha256","files.stat","files.list"]
        self.m["criteria"]=[{"predicate_id":"files.sha256.equals","arguments":{"path":"a.txt","sha256":hashlib.sha256(b"a").hexdigest()}},
                            {"predicate_id":"files.stat.size_at_most","arguments":{"path":"a.txt","max_bytes":1}}]
    def test_new_families(self):
        cs=preview_objective(self.m)
        self.assertEqual([c["capability"] for c in cs],["files.sha256","files.stat"])
        self.assertEqual([c["inputs"] for c in cs],[{"path":"a.txt"},{"path":"a.txt"}])
        self.assertTrue(diagnose_objective(self.m)["ready"])
    def test_digest_malformed(self):
        self.m["criteria"][0]["arguments"]["sha256"]="short"
        self.assertEqual(diagnose_objective(self.m)["issues"][0]["fields"],["sha256"])
        with self.assertRaises(ClarificationRequired):preview_objective(self.m)
    def test_size_threshold_boolean_negative(self):
        for val in [True,-1,1048577]:
            self.m["criteria"][1]["arguments"]["max_bytes"]=val
            self.assertFalse(diagnose_objective(self.m)["ready"])
            with self.assertRaises(ClarificationRequired):preview_objective(self.m)
    def test_seed_choices_explicit(self):
        seed={"predicate_id":"files.list.contains_any","arguments":{"min_count":1}}
        self.m["criteria"]=[seed,self.m["criteria"][0],copy.deepcopy(seed)]
        self.assertEqual(seed_choices(self.m),[1,3])
        with self.assertRaises(ClarificationRequired):preview_objective(self.m,list_first=True)
        self.assertEqual([c["depends_on"] for c in preview_objective(self.m,list_first=True,seed_index=3)],[["task-003"],["task-003"],[]])
        self.assertTrue(diagnose_objective(self.m,list_first=True,seed_index=3)["ready"])
    def test_seed_no_inference(self):
        self.m["criteria"].append({"predicate_id":"files.list.contains_any","arguments":{"min_count":1}})
        for args in [dict(list_first=True,seed_index=1),dict(list_first=True,seed_index=True),dict(list_first=False,seed_index=3)]:
            with self.assertRaises(ValueError):preview_objective(self.m,**args)
    def test_catalog_still_required(self):
        self.assertFalse(diagnose_objective(self.m,executor_catalog={})["ready"])
        with self.assertRaises(PermissionError):preview_objective(self.m,executor_catalog={})
