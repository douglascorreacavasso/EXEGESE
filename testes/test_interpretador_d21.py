"""Compatibilidade de contrato com catálogo Windows reduzido; não é ensaio nativo."""
import json,unittest
from pathlib import Path
from exegese.objective import preview_objective
from exegese.clarification import diagnose_objective
from exegese.core import interpret
class D21(unittest.TestCase):
    def setUp(self):
        self.m=json.loads((Path(__file__).resolve().parents[1]/"exemplos/mission.json").read_text())
        self.catalog={cap:{"version":"1.0.0","effect":"read_only"} for cap in (
            "files.sha256","files.stat","files.text_count","files.line_count","files.word_count","files.text_stats")}
        self.m["allowed_capabilities"]=["files.list",*self.catalog]
    def test_static_without_list_is_same_contract(self):
        self.m["criteria"]=[{"predicate_id":"files.sha256.verified","arguments":{"path":"a.txt"}},
                            {"predicate_id":"files.text_stats.at_least","arguments":{"path":"a.txt","min_lines":2,"min_words":2}}]
        self.assertTrue(diagnose_objective(self.m,executor_catalog=self.catalog)["ready"])
        cs=preview_objective(self.m,executor_catalog=self.catalog)
        self.assertEqual(cs,[interpret(self.m,"task-001","calcular sha256 de a.txt",executor_catalog=self.catalog),
                            interpret(self.m,"task-002","medir texto de a.txt",executor_catalog=self.catalog)])
    def test_catalog_excludes_list_even_if_mission_allows(self):
        self.assertFalse(diagnose_objective(self.m,executor_catalog=self.catalog)["ready"])
        with self.assertRaises(PermissionError):preview_objective(self.m,executor_catalog=self.catalog)
