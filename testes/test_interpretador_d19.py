"""D19: nenhum aprendizado ou referência com prova cronologicamente contraditória."""
import json,tempfile,unittest
from pathlib import Path
from exegese.learning import LearningInterpreter
from exegese.reference import resolve_reference
from exegese.content_reference import fingerprint
from exegese.core import interpret
from exegese.protocolo import digest

class D19(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup);p=Path(t.name)
        self.m=json.loads((Path(__file__).resolve().parents[1]/"exemplos/mission.json").read_text())
        self.x=LearningInterpreter(p/"x.db",p/"l.db");self.addCleanup(self.x.close)
        self.c=self.x.translate(self.m,"task-001","listar arquivos")
        self.e={"entries":["a.txt"]};h=digest(self.e)
        self.r={**{k:self.c[k] for k in ("schema_version","mission_id","task_id","command_id","scope")},
            "receipt_id":"receipt-test","command_sha256":digest(self.c),"adapter_id":"unit-test","adapter_version":"1.0.0",
            "status":"succeeded","effect_status":"verified","verification":{"verifier":self.c["verifier"],"status":"passed","evidence_sha256":h,
            "checks":[{"predicate_id":self.c["verifier"],"passed":True,"evidence_ref":"sha256:"+h}]},
            "result_summary":"fixture sintética","started_at":"2026-12-29T11:00:01Z","ended_at":"2026-12-29T11:00:00Z","fixture":False}
    def teach(self):self.x.teach(self.m,"inventariar","listar arquivos",self.c,self.r,self.e,confirmed=True)
    def test_reversed_receipt_not_learned(self):
        with self.assertRaises(ValueError):self.teach()
        self.assertEqual(self.x.db.execute("SELECT count(*) FROM aliases").fetchone()[0],0)
    def test_reversed_receipt_not_reference(self):
        with self.assertRaises((ValueError,PermissionError)):
            resolve_reference(self.m,self.c,self.r,self.e,{"mode":"exact","value":"a.txt"})
    def test_reversed_fingerprint_not_reused(self):
        self.m["allowed_capabilities"]=["files.sha256"]
        self.m["criteria"]=[{"predicate_id":"files.sha256.verified","arguments":{"path":"a.txt"}}]
        c=interpret(self.m,"task-001","calcular sha256 de a.txt")
        e={"path":"a.txt","bytes":5,"sha256":"a"*64};h=digest(e)
        self.r.update(command_id=c["command_id"],command_sha256=digest(c),verification={"verifier":c["verifier"],"status":"passed","evidence_sha256":h,"checks":[{"predicate_id":c["verifier"],"passed":True,"evidence_ref":"sha256:"+h}]})
        with self.assertRaises(PermissionError):fingerprint(self.m,{"command":c,"receipt":self.r,"evidence":e})
    def test_same_instant_different_offset_accepted(self):
        self.r.update(started_at="2026-12-29T12:00:00+01:00",ended_at="2026-12-29T11:00:00Z")
        self.teach();self.assertEqual(self.x.translate(self.m,"other","inventariar")["capability"],"files.list")
        self.assertEqual(resolve_reference(self.m,self.c,self.r,self.e,{"mode":"exact","value":"a.txt"})["status"],"unique")
