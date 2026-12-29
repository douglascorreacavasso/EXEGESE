import copy,hashlib,unittest
import test_interpretador_d11 as prior
from exegese.core import interpret
from exegese.protocolo import digest
from exegese.content_reference import compare_content,fingerprint

class D13(unittest.TestCase):
    setUp=prior.D11.setUp
    rehash=prior.D11.rehash
    def proof(self,mid,path,data,*,equals=False):
        m=copy.deepcopy(self.m);m["mission_id"]=mid;m["allowed_capabilities"]=["files.sha256"]
        h=hashlib.sha256(data).hexdigest()
        m["criteria"]=[{"predicate_id":"files.sha256.equals" if equals else "files.sha256.verified",
                        "arguments":{"path":path,**({"sha256":h} if equals else {})}}]
        c=interpret(m,"task-001","calcular sha256 de "+path)
        e={"path":path,"sha256":h,"bytes":len(data)}
        r=copy.deepcopy(self.r);r.update({k:c[k] for k in ("scope","mission_id","task_id","command_id")})
        r["command_sha256"]=digest(c);eh=digest(e)
        r["verification"]={"verifier":c["verifier"],"status":"passed","evidence_sha256":eh,
                           "checks":[{"predicate_id":c["verifier"],"passed":True,"evidence_ref":"sha256:"+eh}]}
        return m,{"command":c,"receipt":r,"evidence":e}
    def test_same_bytes_different_name_not_identity(self):
        old,p=self.proof("old","a.txt",b"one");new,q=self.proof("new","b.txt",b"one",equals=True)
        r=compare_content(old,p,new,q)
        self.assertEqual((r["status"],r["same_name"],r["physical_identity_proven"],r["authority"]),("same_content",False,False,False))
    def test_same_name_different_content(self):
        old,p=self.proof("old","a.txt",b"one");new,q=self.proof("new","a.txt",b"two")
        r=compare_content(old,p,new,q);self.assertEqual((r["status"],r["same_name"]),("different_content",True))
    def test_same_mission_and_cross_scope_refused(self):
        old,p=self.proof("old","a.txt",b"one");new,q=self.proof("new","b.txt",b"one")
        with self.assertRaises(PermissionError):compare_content(old,p,old,p)
        new["scope"]["project_id"]="foreign"
        with self.assertRaises(PermissionError):compare_content(old,p,new,q)
    def test_evidence_tampering_and_catalog_denial(self):
        m,p=self.proof("new","b.txt",b"one")
        with self.assertRaises(PermissionError):fingerprint(m,p,executor_catalog={})
        p["evidence"]["bytes"]=7
        with self.assertRaises(PermissionError):fingerprint(m,p)
    def test_expected_hash_mismatch(self):
        m,p=self.proof("new","b.txt",b"one",equals=True)
        m["criteria"][0]["arguments"]["sha256"]="0"*64
        with self.assertRaises(PermissionError):fingerprint(m,p)
    def test_unapproved_path_or_receipt(self):
        m,p=self.proof("new","b.txt",b"one")
        m["criteria"][0]["arguments"]["path"]="a.txt"
        with self.assertRaises(PermissionError):fingerprint(m,p)
        m,p=self.proof("new","b.txt",b"one");p["receipt"]["scope"]["project_id"]="other"
        with self.assertRaises(PermissionError):fingerprint(m,p)
