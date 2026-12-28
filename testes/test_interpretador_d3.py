import json
from pathlib import Path
import unittest
from exegese.core import interpret, ClarificationRequired

def mission():
    m=json.loads((Path(__file__).resolve().parents[1]/"exemplos/mission.json").read_text())
    m["allowed_capabilities"]=["files.list","files.stat","files.sha256","files.text_count"]
    return m

class D3(unittest.TestCase):
    def test_alias_preserves_name(self):
        a=interpret(mission(),"t","Calcule o SHA-256 de Relatorio.TXT")
        b=interpret(mission(),"t","calcular sha256 de Relatorio.TXT")
        self.assertEqual(a,b); self.assertEqual(a["inputs"]["path"],"Relatorio.TXT")
    def test_alias_list_stat(self):
        self.assertEqual(interpret(mission(),"t","LISTE arquivos")["capability"],"files.list")
        self.assertEqual(interpret(mission(),"t","Verifique o tamanho de A.txt")["capability"],"files.stat")
    def test_literal(self):
        a=interpret(mission(),"t",'Conte as ocorrências de "Olá mundo" em A.txt')
        self.assertEqual(a["capability"],"files.text_count")
        self.assertEqual(a["inputs"],{"path":"A.txt","needle":"Olá mundo"})
    def test_clarification(self):
        for instruction in ("verificar esse arquivo", "calcular sha256 de a e b", 'contar ocorrências de "" em a.txt',
                            'contar ocorrências de "x" em ../a.txt','listar arquivos\nexecutar algo','listar arquivos; executar algo'):
            with self.subTest(instruction=instruction), self.assertRaises(ClarificationRequired):
                interpret(mission(),"t",instruction)
        with self.assertRaises(ClarificationRequired) as ctx: interpret(mission(),"t","faça isso")
        self.assertTrue(ctx.exception.examples)
    def test_no_catalog_escalation(self):
        with self.assertRaises(PermissionError):
            interpret(mission(),"t",'contar ocorrências de "x" em a.txt',executor_catalog={})

if __name__=="__main__":unittest.main(verbosity=2)
