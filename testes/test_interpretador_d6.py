import copy,json,unittest
from pathlib import Path
from exegese.core import interpret,ClarificationRequired
from exegese.sequence import preview,split_sequence
ROOT=Path(__file__).resolve().parents[1]

class D6(unittest.TestCase):
    def setUp(self):
        self.m=json.loads((ROOT/"exemplos/mission.json").read_text())
        self.m["allowed_capabilities"]=["files.list","files.line_count","files.text_count"]
    def test_line_command(self):
        c=interpret(self.m,"a","contar linhas de a.txt")
        self.assertEqual((c["capability"],c["inputs"]),("files.line_count",{"path":"a.txt"}))
    def test_sequence_chain_and_quote(self):
        cs=preview(self.m,["a","b","c"],'listar arquivos; contar ocorrências de "a;b" em a.txt; contar linhas de a.txt')
        self.assertEqual([c["depends_on"] for c in cs],[[],["a"],["b"]])
        self.assertEqual(cs[1]["inputs"]["needle"],"a;b")
    def test_no_partial_on_ambiguity(self):
        with self.assertRaises(ClarificationRequired):preview(self.m,["a","b"],"listar arquivos; faça qualquer coisa")
    def test_catalog_and_authorization(self):
        with self.assertRaises(PermissionError):preview(self.m,["a","b"],"listar arquivos; contar linhas de a.txt",executor_catalog={"files.list":{"version":"1.0.0","effect":"read_only"}})
        with self.assertRaises(PermissionError):preview(self.m,["a","b"],"listar arquivos; calcular sha256 de a.txt")
    def test_bad_sequence(self):
        for s in ['listar arquivos;', 'listar arquivos; ; contar linhas de a.txt','listar arquivos; contar ocorrências de "a em a.txt']:
            with self.subTest(s=s),self.assertRaises(ClarificationRequired):split_sequence(s)
    def test_budget_and_ids(self):
        for ids in (["a","a"],["a"]):
            with self.assertRaises(ValueError):preview(self.m,ids,"listar arquivos; contar linhas de a.txt")
        self.m["budget"]["max_tasks"]=1
        with self.assertRaises(ValueError):preview(self.m,["a","b"],"listar arquivos; contar linhas de a.txt")
