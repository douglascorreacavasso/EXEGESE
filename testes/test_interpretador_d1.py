import copy
import json
from pathlib import Path
import tempfile
import unittest
from exegese.core import Interpreter, interpret
from exegese.protocolo import validate

class InterpreterTests(unittest.TestCase):
    def setUp(self):
        self.m = json.loads((Path(__file__).resolve().parents[1]/"exemplos/mission.json").read_text())
    def test_deterministic_and_schema(self):
        a = interpret(self.m,"t","listar arquivos")
        self.assertEqual(a,interpret(self.m,"t","listar arquivos"))
        validate("command",a)
    def test_reject_ambiguous(self):
        with self.assertRaises(ValueError): interpret(self.m,"t","arrume tudo")
    def test_effect_allowlist(self):
        self.m["allowed_effects"]=["sandbox_write"]
        with self.assertRaises(PermissionError): interpret(self.m,"t","listar arquivos")
    def test_separate_scopes_and_persistence(self):
        with tempfile.TemporaryDirectory() as p:
            db=Path(p)/"exegese.db"
            x=Interpreter(db)
            a=x.translate(self.m,"t","listar arquivos")
            m2=copy.deepcopy(self.m); m2["scope"]["project_id"]="outro"
            b=x.translate(m2,"t","listar arquivos")
            self.assertNotEqual(a["command_id"],b["command_id"])
            x.close()
            x=Interpreter(db)
            try: self.assertEqual(a,x.translate(self.m,"t","listar arquivos"))
            finally: x.close()

if __name__=="__main__": unittest.main(verbosity=2)
