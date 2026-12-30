"""D20: erro definitivo do argumento não é indisponibilidade do transporte."""
import json,sqlite3,tempfile,unittest
from pathlib import Path
from exegese.worker import handle
from exegese.wire import request,correlated

class D20(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup)
        self.m=json.loads((Path(__file__).resolve().parents[1]/"exemplos/mission.json").read_text())
        self.cfg={"mission":self.m,"db":str(Path(t.name)/"x.db"),"catalog":{"files.list":{"version":"1.0.0","effect":"read_only"}}}
    def translate(self,task_id="task-001",deps=()):
        req=request(self.m,"exegese","translate",{"task_id":task_id,"instruction":"listar arquivos","depends_on":list(deps)})
        res=handle(req,self.cfg)
        return req,res
    def count(self):
        with sqlite3.connect(self.cfg["db"]) as db:return db.execute("SELECT count(*) FROM interpretations").fetchone()[0]
    def assert_invalid(self,tid,deps):
        req,res=self.translate(tid,deps)
        self.assertEqual((res["status"],res["data"]),("invalid",{}))
        with self.assertRaises(ValueError):correlated(req,res)
        self.assertEqual(self.count(),0)
    def test_invalid_task_id(self):self.assert_invalid("bad id",[])
    def test_invalid_predecessor_id(self):self.assert_invalid("task-001",["bad id"])
    def test_valid_translation_persisted_once(self):
        req,res=self.translate();c=correlated(req,res)["command"]
        self.assertEqual(c["capability"],"files.list")
        req,res=self.translate();self.assertEqual(c,correlated(req,res)["command"])
        self.assertEqual(self.count(),1)
