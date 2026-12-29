"""Memória de correções explicitamente ensinadas, sempre revalidadas pela gramática."""
import sqlite3
from .core import Interpreter,interpret,ClarificationRequired
from .protocolo import canonical,digest,validate
from .proof import verified_observation

def partition(m):
    validate("mission",m);s=m["scope"];return digest([s["receptor_id"],s["project_id"],s["scope_ref"]])

def alias_key(text):
    if not isinstance(text,str) or not 1<=len(text.strip())<=256 or not text.strip().isprintable():
        raise ValueError("alias inválido")
    return digest(text.strip())

class LearningInterpreter:
    def __init__(self,db_path,learning_db,*,executor_catalog=None):
        self.base=Interpreter(db_path,executor_catalog=executor_catalog)
        self.catalog=self.base.catalog
        self.db=sqlite3.connect(learning_db)
        self.db.execute("""CREATE TABLE IF NOT EXISTS aliases (space TEXT NOT NULL,alias TEXT NOT NULL,instruction TEXT NOT NULL,proof TEXT NOT NULL,PRIMARY KEY(space,alias))""")
        self.db.commit()

    def close(self):self.base.close();self.db.close()

    def teach(self,mission,alias,instruction,command,receipt,evidence,*,confirmed=False):
        """Somente operador local explícito; não é operação RPC nem autoaprendizado da saída."""
        if confirmed is not True:raise PermissionError("correção exige confirmação explícita")
        key=alias_key(alias)
        try:interpret(mission,command["task_id"],alias,command["depends_on"],executor_catalog=self.catalog)
        except ClarificationRequired:pass
        else:raise ValueError("não substituir expressão existente")
        expected=interpret(mission,command["task_id"],instruction,command["depends_on"],executor_catalog=self.catalog)
        # Um hash autoconsistente não basta: a prova deve ter a forma e
        # o conteúdo esperados para este comando, sem provar a meta global.
        if canonical(expected)!=canonical(command) or not verified_observation(command,receipt,evidence):
            raise ValueError("correção sem observação comprovada")
        with self.db:
            # O INSERT adquire a escrita; conferir o vencedor persistido
            # na mesma transação, nunca confirmar uma escrita ignorada.
            space=partition(mission)
            self.db.execute("INSERT OR IGNORE INTO aliases VALUES(?,?,?,?)",(space,key,instruction,digest(receipt)))
            stored=self.db.execute("SELECT instruction FROM aliases WHERE space=? AND alias=?",(space,key)).fetchone()
            if stored != (instruction,):raise ValueError("alias anterior conflitante")

    def translate(self,mission,task_id,instruction,depends_on=()):
        try:return self.base.translate(mission,task_id,instruction,depends_on)
        except ClarificationRequired:
            row=self.db.execute("SELECT instruction FROM aliases WHERE space=? AND alias=?",(partition(mission),alias_key(instruction))).fetchone()
            if row is None:raise
            # Revalidar sintaxe, catálogo, missão e dependências atuais; alias não concede autorização.
            return self.base.translate(mission,task_id,row[0],depends_on)
