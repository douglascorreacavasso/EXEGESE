import copy,unittest
import test_interpretador_d11 as prior
from exegese.core import interpret
from exegese.protocolo import digest
from exegese.reference import revalidate_reference

class D12(unittest.TestCase):
    setUp=prior.D11.setUp
    rehash=prior.D11.rehash
    def snapshots(self,entries):
        old={"command":self.c,"receipt":self.r,"evidence":self.e}
        m=copy.deepcopy(self.m);m["mission_id"]="fresh"
        c=interpret(m,"task-001","listar arquivos")
        r=copy.deepcopy(self.r);r.update({k:c[k] for k in ("scope","mission_id","command_id","task_id")})
        e={"entries":sorted(entries)};h=digest(e)
        r["command_sha256"]=digest(c);r["verification"]["evidence_sha256"]=h
        r["verification"]["checks"][0]["evidence_ref"]="sha256:"+h
        return old,m,{"command":c,"receipt":r,"evidence":e}
    def run_compare(self,entries,query,**kwargs):
        old,m,new=self.snapshots(entries)
        return revalidate_reference(self.m,old,m,new,query,**kwargs)
    def test_unique_confirmed(self):
        r=self.run_compare(["A.txt","other.txt"],{"mode":"exact","value":"a.txt"})
        self.assertEqual((r["status"],r["selected"],r["authority"]),("confirmed","A.txt",False))
    def test_ambiguity_requires_choice(self):
        r=self.run_compare(["Report-A.txt","report-b.txt"],{"mode":"prefix","value":"report"})
        self.assertEqual((r["status"],r["selected"]),("clarification_required",None))
        r=self.run_compare(["Report-A.txt","report-b.txt"],{"mode":"prefix","value":"report"},selected="report-b.txt")
        self.assertEqual((r["status"],r["selected"],r["current_candidates"]),("confirmed","report-b.txt",["report-b.txt"]))
    def test_choice_cannot_expand_reference(self):
        with self.assertRaises(PermissionError):self.run_compare(["A.txt","other.txt"],{"mode":"prefix","value":"report"},selected="A.txt")
    def test_missing_and_case_drift(self):
        for entries,status in [(["other.txt"],"missing"),(["a.txt"],"changed"),(["A.txt","a.txt"],"ambiguous")]:
            with self.subTest(entries=entries):
                self.assertEqual(self.run_compare(entries,{"mode":"exact","value":"a.txt"})["status"],status)
    def test_no_previous_candidate(self):
        r=self.run_compare(["new.txt"],{"mode":"exact","value":"new.txt"})
        self.assertEqual((r["status"],r["selected"],r["current_candidates"]),("previous_missing",None,["new.txt"]))
    def test_same_mission_cross_scope_and_tampering(self):
        old,m,new=self.snapshots(["A.txt"]);q={"mode":"exact","value":"A.txt"}
        with self.assertRaises(PermissionError):revalidate_reference(self.m,old,self.m,old,q)
        m["scope"]["project_id"]="foreign"
        with self.assertRaises(PermissionError):revalidate_reference(self.m,old,m,new,q)
        old,m,new=self.snapshots(["A.txt"]);new["evidence"]["entries"]=["fake.txt"]
        with self.assertRaises(PermissionError):revalidate_reference(self.m,old,m,new,q)
