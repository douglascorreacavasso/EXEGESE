import copy
import json
from pathlib import Path
import tempfile
import unittest
from exegese.worker import handle
from exegese.wire import request, response, correlated, load, check
from exegese.protocolo import canonical

ROOT=Path(__file__).resolve().parents[1]
class D4(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup)
        self.m=json.loads((ROOT/"exemplos/mission.json").read_text())
        self.conf={"mission":self.m,"db":str(Path(t.name)/"x.db"),"catalog":{"files.list":{"version":"1.0.0","effect":"read_only"}}}
    def req(self,op="translate",args=None):
        return request(self.m,"exegese",op,{"task_id":"task-001","instruction":"listar arquivos","depends_on":[]} if args is None else args)
    def test_translate_structured(self):
        q=self.req();r=handle(q,self.conf)
        c=correlated(q,r)["command"]
        self.assertEqual(c["capability"],"files.list")
        self.assertEqual(c["scope"],self.m["scope"])
    def test_deny_wrong_mission(self):
        m=copy.deepcopy(self.m);m["scope"]["project_id"]="other"
        q=request(m,"exegese","catalog",{})
        with self.assertRaises(PermissionError):correlated(q,handle(q,self.conf))
    def test_deny_execute(self):
        q=self.req("execute",{})
        with self.assertRaises(PermissionError):correlated(q,handle(q,self.conf))
    def test_clarify(self):
        q=self.req(args={"task_id":"t","instruction":"isso","depends_on":[]})
        self.assertEqual(handle(q,self.conf)["status"],"clarify")
    def test_correlation(self):
        q=self.req();r=handle(q,self.conf);q2=self.req()
        with self.assertRaises(ValueError):correlated(q2,r)
    def test_wire_duplicate_keys(self):
        with self.assertRaises(ValueError):load(b'{"kind":"rpc.request","kind":"rpc.response"}')
    def test_manifest(self):
        import hashlib
        manifest=json.loads((ROOT/"contratos/MANIFEST-D4.json").read_text())
        for n,h in manifest["sha256"].items():
            self.assertEqual(hashlib.sha256((ROOT/"contratos"/n).read_bytes()).hexdigest(),h)

if __name__=="__main__":unittest.main(verbosity=2)
