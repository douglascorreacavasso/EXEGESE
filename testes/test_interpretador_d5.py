import copy,json,tempfile,unittest
from pathlib import Path
from exegese.learning import LearningInterpreter
from exegese.core import ClarificationRequired
from exegese.protocolo import digest,utc

ROOT=Path(__file__).resolve().parents[1]
class D5(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup);p=Path(t.name)
        self.p=p;self.m=json.loads((ROOT/"exemplos/mission.json").read_text())
        self.x=LearningInterpreter(p/"x.db",p/"l.db");self.addCleanup(lambda:self.x.close())
        self.c=self.x.translate(self.m,"t","listar arquivos")
        # Fixture de recibo estrutural (somente teste unitário; integração D5 usa recibo real).
        self.e={"entries":["a.txt"]};h=digest(self.e)
        self.r={**{k:self.c[k] for k in ("schema_version","mission_id","task_id","command_id","scope")},
            "receipt_id":"receipt-example","command_sha256":digest(self.c),"adapter_id":"fixture-test","adapter_version":"1.0.0",
            "status":"succeeded","effect_status":"verified","verification":{"verifier":self.c["verifier"],"status":"passed",
            "evidence_sha256":h,"checks":[{"predicate_id":self.c["verifier"],"passed":True,"evidence_ref":"sha256:"+h}]},
            "result_summary":"teste unitário sintético","started_at":utc(),"ended_at":utc(),"fixture":False}
    def teach(self,**kw):self.x.teach(self.m,"faça inventário","listar arquivos",self.c,self.r,self.e,**kw)
    def test_requires_confirmation(self):
        with self.assertRaises(PermissionError):self.teach()
    def test_persistent_alias(self):
        self.teach(confirmed=True);self.x.close()
        self.x=LearningInterpreter(self.p/"x.db",self.p/"l.db")
        self.assertEqual(self.x.translate(self.m,"t2","faça inventário")["capability"],"files.list")
    def test_partition(self):
        self.teach(confirmed=True);m=copy.deepcopy(self.m);m["scope"]["receptor_id"]="other"
        with self.assertRaises(ClarificationRequired):self.x.translate(m,"t2","faça inventário")
    def test_catalog_revalidation(self):
        self.teach(confirmed=True);self.x.close()
        self.x=LearningInterpreter(self.p/"x.db",self.p/"l.db",executor_catalog={})
        with self.assertRaises(PermissionError):self.x.translate(self.m,"t2","faça inventário")
    def test_bad_evidence(self):
        self.e["entries"]=[]
        with self.assertRaises(ValueError):self.teach(confirmed=True)
    def test_no_override(self):
        with self.assertRaises(ValueError):self.x.teach(self.m,"listar arquivos","listar arquivos",self.c,self.r,self.e,confirmed=True)

if __name__=="__main__":unittest.main(verbosity=2)
