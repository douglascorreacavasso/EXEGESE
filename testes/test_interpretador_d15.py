"""D15: dependência tipada e aprendizado apoiado por conteúdo da prova."""
import json
import tempfile
import unittest
from pathlib import Path
from exegese.core import interpret, ClarificationRequired
from exegese.learning import LearningInterpreter
from exegese.protocolo import digest,utc

class DecisionTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup)
        p=Path(tmp.name)
        self.m=json.loads((Path(__file__).resolve().parents[1]/"exemplos/mission.json").read_text())
        self.m["allowed_capabilities"]=["files.list","files.stat","files.text_count","files.line_count","files.sha256"]
        self.x=LearningInterpreter(p/"x.db",p/"memory.db");self.addCleanup(self.x.close)

    def proof(self,instruction,e):
        c=interpret(self.m,"t",instruction);h=digest(e)
        r={**{k:c[k] for k in ("schema_version","mission_id","task_id","command_id","scope")},
            "receipt_id":"receipt-unit","command_sha256":digest(c),"adapter_id":"unit-test","adapter_version":"1.0.0",
            "status":"succeeded","effect_status":"verified","verification":{"verifier":c["verifier"],"status":"passed",
            "evidence_sha256":h,"checks":[{"predicate_id":c["verifier"],"passed":True,"evidence_ref":"sha256:"+h}]},
            "result_summary":"fixture estrutural do teste","started_at":utc(),"ended_at":utc(),"fixture":False}
        return c,r,e

    def teach(self,instruction,e):
        c,r,e=self.proof(instruction,e)
        self.x.teach(self.m,"alias de teste",instruction,c,r,e,confirmed=True)

    def test_wrong_path_not_learned(self):
        with self.assertRaises(ValueError):
            self.teach("verificar tamanho de a.txt",{"path":"outro.txt","bytes":10})
        with self.assertRaises(ClarificationRequired):self.x.translate(self.m,"other","alias de teste")

    def test_wrong_shape_with_self_consistent_hash_rejected(self):
        with self.assertRaises(ValueError):self.teach("listar arquivos",{"entries":["b.txt","a.txt","a.txt"]})

    def test_impossible_metric_rejected(self):
        with self.assertRaises(ValueError):
            self.teach('contar ocorrências de "abc" em a.txt',{"path":"a.txt","matches":3,"bytes":5,"sha256":"a"*64})

    def test_bool_is_not_count(self):
        with self.assertRaises(ValueError):self.teach("verificar tamanho de a.txt",{"path":"a.txt","bytes":True})

    def test_verified_empty_list_can_teach_translation(self):
        self.teach("listar arquivos",{"entries":[]})
        self.assertEqual(self.x.translate(self.m,"later","alias de teste")["capability"],"files.list")

    def test_dependency_text_never_split_into_ids(self):
        for bad in ("abc",{"a":"b"},{"a","b"},[True],None):
            with self.subTest(bad=bad),self.assertRaises(ValueError):
                interpret(self.m,"t","listar arquivos",bad)

    def test_catalog_snapshot_consistent_between_teach_and_translate(self):
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup)
        p=Path(tmp.name);catalog={"files.list":{"version":"1.0.0","effect":"read_only"}}
        x=LearningInterpreter(p/"x.db",p/"l.db",executor_catalog=catalog);self.addCleanup(x.close)
        catalog.clear()
        c,r,e=self.proof("listar arquivos",{"entries":["a.txt"]})
        x.teach(self.m,"inventário","listar arquivos",c,r,e,confirmed=True)
        self.assertEqual(x.translate(self.m,"later","inventário")["capability"],"files.list")
