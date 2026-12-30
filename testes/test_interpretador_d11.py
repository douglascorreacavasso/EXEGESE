"""Testes unitários de correlação com recibos construídos; não prova I/O."""
import copy,json,unittest
from pathlib import Path
from exegese.core import interpret
from exegese.protocolo import digest
from exegese.reference import resolve_reference
ROOT=Path(__file__).resolve().parents[1]
class D11(unittest.TestCase):
    def setUp(self):
        self.m=json.loads((ROOT/"exemplos/mission.json").read_text())
        self.c=interpret(self.m,"task-001","listar arquivos")
        self.e={"entries":["A.txt","Report-A.txt","report-b.txt","report-c.txt","report-é.txt"]}
        self.r=json.loads((ROOT/"exemplos/result.json").read_text())
        self.r.update({k:self.c[k] for k in ("scope","mission_id","command_id","task_id")})
        self.r.update(command_sha256=digest(self.c),status="succeeded",effect_status="verified",fixture=False,
                     result_summary="Double de teste, sem I/O")
        self.rehash()
    def rehash(self):
        h=digest(self.e);self.r["verification"]={"verifier":"files.list.receipt","status":"passed","evidence_sha256":h,
              "checks":[{"predicate_id":"files.list.receipt","passed":True,"evidence_ref":"sha256:"+h}]}
    def call(self,mode,value,**kw):
        return resolve_reference(self.m,self.c,self.r,self.e,{"mode":mode,"value":value},**kw)
    def test_unique_exact_casefold(self):
        r=self.call("exact","a.txt")
        self.assertEqual(r,{"status":"unique","candidates":["A.txt"],"evidence_sha256":digest(self.e)})
    def test_ambiguous_prefix_excludes_unsupported_names(self):
        r=self.call("prefix","report")
        self.assertEqual((r["status"],r["candidates"]),("ambiguous",["Report-A.txt","report-b.txt","report-c.txt"]))
    def test_missing_and_invalid_literal(self):
        self.assertEqual(self.call("exact","none.txt")["status"],"missing")
        for value in ["*","../x","x/y",""]:
            with self.assertRaises(ValueError):self.call("prefix",value)
    def test_tampered_evidence_refused(self):
        self.e["entries"].append("zzz.txt")
        with self.assertRaises(PermissionError):self.call("exact","zzz.txt")
    def test_wrong_scope_and_fixture_refusal(self):
        r=copy.deepcopy(self.r);self.r["scope"]["project_id"]="other"
        with self.assertRaises(PermissionError):self.call("exact","a.txt")
        self.r=r;self.r["fixture"]=True
        # Schema itself may reject invalid successful fixture.
        from jsonschema.exceptions import ValidationError
        with self.assertRaises((PermissionError,ValidationError)):self.call("exact","a.txt")
    def test_catalog_and_criterion_required(self):
        with self.assertRaises(PermissionError):self.call("exact","a.txt",executor_catalog={})
        self.m["criteria"][0]["arguments"]["min_count"]=10
        with self.assertRaises(ValueError):self.call("exact","a.txt")
