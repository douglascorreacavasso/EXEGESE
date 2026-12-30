"""D18: confirmação de ensino verifica o vencedor persistido, não leitura anterior."""
import json,tempfile,unittest
from pathlib import Path
from exegese.learning import LearningInterpreter,partition,alias_key
from exegese.protocolo import digest,utc
class D18(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup);p=Path(tmp.name)
        self.m=json.loads((Path(__file__).resolve().parents[1]/"exemplos/mission.json").read_text())
        self.x=LearningInterpreter(p/"x.db",p/"l.db");self.addCleanup(self.x.close)
        self.c=self.x.translate(self.m,"t","listar arquivos")
        self.e={"entries":["a.txt"]};h=digest(self.e)
        self.r={**{k:self.c[k] for k in ("schema_version","mission_id","task_id","command_id","scope")},
            "receipt_id":"receipt-example","command_sha256":digest(self.c),"adapter_id":"fixture-test","adapter_version":"1.0.0",
            "status":"succeeded","effect_status":"verified","verification":{"verifier":self.c["verifier"],"status":"passed",
            "evidence_sha256":h,"checks":[{"predicate_id":self.c["verifier"],"passed":True,"evidence_ref":"sha256:"+h}]},
            "result_summary":"teste sintético","started_at":utc(),"ended_at":utc(),"fixture":False}
    def teach(self):
        self.x.teach(self.m,"inventariar","listar arquivos",self.c,self.r,self.e,confirmed=True)
    def test_conflict_at_insert_not_reported_as_taught(self):
        # Trigger injects a conflicting winner precisely at INSERT, emulating
        # the stale SELECT / ignored INSERT race without a nondeterministic wait.
        self.x.db.executescript("""CREATE TRIGGER competing BEFORE INSERT ON aliases
          WHEN NEW.instruction='listar arquivos' BEGIN
          INSERT OR IGNORE INTO aliases VALUES(NEW.space,NEW.alias,'listar até 2 arquivos',NEW.proof);
          END;""")
        with self.assertRaises(ValueError):self.teach()
        self.assertEqual(self.x.db.execute("SELECT count(*) FROM aliases").fetchone()[0],0)
    def test_same_instruction_replay_keeps_first_proof(self):
        self.teach();before=self.x.db.execute("SELECT * FROM aliases").fetchall()
        self.teach();self.assertEqual(self.x.db.execute("SELECT * FROM aliases").fetchall(),before)
    def test_existing_conflict_not_replaced(self):
        self.x.db.execute("INSERT INTO aliases VALUES(?,?,?,?)",(partition(self.m),alias_key("inventariar"),"listar até 2 arquivos","original"))
        self.x.db.commit()
        with self.assertRaises(ValueError):self.teach()
        self.assertEqual(self.x.db.execute("SELECT instruction,proof FROM aliases").fetchone(),("listar até 2 arquivos","original"))
