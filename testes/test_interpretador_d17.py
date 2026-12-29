"""D17: indisponibilidade do processo não é recusa semântica."""
import json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from exegese.worker import handle
from exegese.wire import request,correlated

class D17(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup)
        self.m=json.loads((Path(__file__).resolve().parents[1]/"exemplos/mission.json").read_text())
        self.conf={"mission":self.m,"db":str(Path(tmp.name)/"x.db"),
                   "catalog":{"files.list":{"version":"1.0.0","effect":"read_only"}}}
        self.q=request(self.m,"exegese","translate",{"task_id":"task-001","instruction":"listar arquivos","depends_on":[]})
    def test_os_access_failure_is_unavailable(self):
        with patch("exegese.worker.Interpreter",side_effect=PermissionError(13,"fixture")):
            r=handle(self.q,self.conf)
        self.assertEqual(r["status"],"unavailable")
        with self.assertRaises(ConnectionError):correlated(self.q,r)
    def test_policy_denial_still_denied(self):
        with patch("exegese.worker.Interpreter",side_effect=PermissionError("contrato")):
            r=handle(self.q,self.conf)
        self.assertEqual(r["status"],"denied")
        with self.assertRaises(PermissionError):correlated(self.q,r)
    def test_retry_after_unavailability_keeps_canonical_command(self):
        with patch("exegese.worker.Interpreter",side_effect=PermissionError(13,"fixture")):
            self.assertEqual(handle(self.q,self.conf)["status"],"unavailable")
        first=correlated(self.q,handle(self.q,self.conf))
        q=request(self.m,"exegese","translate",self.q["arguments"])
        self.assertEqual(first,correlated(q,handle(q,self.conf)))
