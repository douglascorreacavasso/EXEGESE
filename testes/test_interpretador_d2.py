import copy
import json
from pathlib import Path
import unittest
from exegese.core import available, interpret

def mission():
    m=json.loads((Path(__file__).resolve().parents[1]/"exemplos/mission.json").read_text())
    m["allowed_capabilities"]=["files.list","files.sha256","files.stat"]
    return m

class CatalogTests(unittest.TestCase):
    def test_stat_command(self):
        c=interpret(mission(),"t","verificar tamanho de a.txt",["prior"])
        self.assertEqual(c["capability"],"files.stat")
        self.assertEqual(c["depends_on"],["prior"])
        self.assertEqual(c["inputs"],{"path":"a.txt"})
    def test_list_limit(self):
        self.assertEqual(interpret(mission(),"t","listar até 12 arquivos")["inputs"]["max_entries"],12)
        for text in ("listar até 0 arquivos","listar até 51 arquivos","listar até todos arquivos"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                interpret(mission(),"t",text)
    def test_catalog_intersection(self):
        m=mission(); c={"files.list":{"version":"1.0.0","effect":"read_only"},
                        "files.stat":{"version":"2.0.0","effect":"read_only"},
                        "shell.run":{"version":"1.0.0","effect":"read_only"}}
        self.assertEqual(set(available(m,c)),{"files.list"})
        with self.assertRaises(PermissionError):
            interpret(m,"t","verificar tamanho de a.txt",executor_catalog=c)
    def test_stat_never_escalates(self):
        m=mission(); m["allowed_capabilities"]=["files.list"]
        with self.assertRaises(PermissionError): interpret(m,"t","verificar tamanho de a.txt")
    def test_dependencies_reject_self_duplicate(self):
        for deps in (["t"],["z","z"]):
            with self.subTest(deps=deps),self.assertRaises(ValueError):
                interpret(mission(),"t","listar arquivos",deps)
    def test_reject_ambiguous_and_path(self):
        for text in ("verificar tamanho de ../secreto", "verificar tamanho de a.txt e b.txt","verificar tamanho de a.txt; ls"):
            with self.subTest(text=text), self.assertRaises(ValueError): interpret(mission(),"t",text)

if __name__=="__main__": unittest.main(verbosity=2)
