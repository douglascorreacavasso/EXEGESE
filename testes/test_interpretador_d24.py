import copy
import json
import tempfile
import unittest
from pathlib import Path
from exegese.desktop import InterpretationDesktop
from exegese.core import Interpreter,ClarificationRequired,available

class D24(unittest.TestCase):
    def setUp(self):
        self.m=json.loads((Path(__file__).resolve().parents[1]/"exemplos/mission.json").read_text())
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup);self.p=Path(t.name)
        self.db=self.p/"x.db";self.cfg=self.p/"x.json"
        self.cfg.write_text(json.dumps({"mission":self.m,"db":str(self.db),"catalog":available(self.m)}))
        self.model=InterpretationDesktop(self.cfg)
    def test_preview_objective_no_persistence(self):
        cmd=self.model.preview("task-001","listar arquivos")
        self.assertEqual(cmd["capability"],"files.list")
        self.assertTrue(self.model.objective()["diagnosis"]["ready"])
        self.assertEqual(self.model.history(),{"available":False,"commands":[]})
        self.assertFalse(self.db.exists())
    def test_invalid_and_forbidden_not_persisted(self):
        with self.assertRaises(ClarificationRequired):self.model.preview("t","faça tudo")
        with self.assertRaises(PermissionError):self.model.preview("t","contar linhas de a.txt")
        self.assertFalse(self.db.exists())
    def test_filtered_history_and_unchanged_bytes(self):
        x=Interpreter(self.db)
        try:
            c=x.translate(self.m,"task-001","listar arquivos")
            other=copy.deepcopy(self.m);other["scope"]["project_id"]="other"
            x.translate(other,"task-001","listar arquivos")
        finally:x.close()
        before=self.db.read_bytes()
        self.assertEqual(self.model.history(),{"available":True,"commands":[c]})
        self.assertEqual(before,self.db.read_bytes())
    def test_corrupt_history_refused(self):
        x=Interpreter(self.db)
        try:
            c=x.translate(self.m,"task-001","listar arquivos");c["scope"]["project_id"]="other"
            with x.db:x.db.execute("UPDATE interpretations SET command=?",(json.dumps(c),))
        finally:x.close()
        with self.assertRaises(PermissionError):self.model.history()
