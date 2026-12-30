"""D24: mesa local de interpretação, prévias e histórico. Não despacha nem ensina."""
import argparse
import json
import sqlite3
from contextlib import closing
from pathlib import Path
from .core import available,interpret
from .clarification import diagnose_objective
from .objective import preview_objective
from .protocolo import canonical,digest,validate

class InterpretationDesktop:
    def __init__(self,config_path):
        config=json.loads(Path(config_path).read_text(encoding="utf-8"))
        if type(config) is not dict or set(config) not in ({"mission","db","catalog"},{"mission","db","catalog","learning_db"}) or type(config["catalog"]) is not dict:
            raise ValueError("configuração EXEGESE inválida")
        validate("mission",config["mission"])
        self._mission=json.loads(canonical(config["mission"]));self._catalog=json.loads(canonical(config["catalog"]))
        self._db=Path(config["db"]).resolve()
    def catalog(self):return available(self._mission,self._catalog)
    def context(self):return {"mission_id":self._mission["mission_id"],"scope":self._mission["scope"],"objective":self._mission["objective"]}
    def preview(self,task_id,instruction):
        # Usa a gramática existente sem criar interpretação persistida.
        return interpret(self._mission,task_id,instruction,executor_catalog=self._catalog)
    def objective(self):
        d=diagnose_objective(self._mission,executor_catalog=self._catalog)
        return {"diagnosis":d,"commands":preview_objective(self._mission,executor_catalog=self._catalog) if d["ready"] else []}
    def history(self):
        if not self._db.is_file():return {"available":False,"commands":[]}
        results=[]
        with closing(sqlite3.connect(self._db.as_uri()+"?mode=ro",uri=True,timeout=2)) as db:
            for ident,body in db.execute("SELECT id,command FROM interpretations WHERE mission=? ORDER BY id",(digest(self._mission),)):
                cmd=json.loads(body);validate("command",cmd)
                if cmd["mission_id"]!=self._mission["mission_id"] or cmd["scope"]!=self._mission["scope"] or ident!=digest([cmd["scope"],cmd["mission_id"],cmd["task_id"]]):
                    raise PermissionError("histórico divergente")
                results.append(cmd)
                if len(results)>self._mission["budget"]["max_tasks"]:raise ValueError("histórico excede orçamento")
        return {"available":True,"commands":results}

def build(root,model):
    from .desktop_ui import Desktop,ttk,tk,pretty
    app=Desktop(root,"EXEGESE","Interpretação de comandos e catálogo contextual","#b4a0f6")
    desk=app.tab("Mesa de interpretação"); commands=app.tab("Comandos e referências"); history=app.tab("Histórico")
    app.label(desk,"Configuração local: "+model.context()["mission_id"]+" — prévia sem persistência ou execução.").pack(anchor="w")
    form=ttk.Frame(desk);form.pack(fill="x",pady=8)
    task=tk.StringVar(value="task-001");instruction=tk.StringVar()
    ttk.Label(form,text="Tarefa").grid(row=0,column=0,sticky="w",padx=(0,12),pady=4)
    ttk.Entry(form,textvariable=task,width=30).grid(row=0,column=1,sticky="ew")
    ttk.Label(form,text="Instrução").grid(row=1,column=0,sticky="w",padx=(0,12),pady=4)
    ttk.Entry(form,textvariable=instruction).grid(row=1,column=1,sticky="ew");form.columnconfigure(1,weight=1)
    bar=ttk.Frame(desk);bar.pack(fill="x")
    result=app.text(desk,height=18)
    catalog=app.table(commands,[("cap","Capacidade",280),("version","Versão",170),("effect","Efeito",180)],height=6)
    app.label(commands,"Diagnóstico e prévia do objetivo autorizado").pack(anchor="w")
    objective=app.text(commands,height=12)
    history_table=app.table(history,[("task","Tarefa",130),("cap","Capacidade",220),("id","ID do comando",350)],height=7)
    history_detail=app.text(history,height=13)
    state={"command":None,"history":[]}
    def controls():
        check.state(["!disabled"] if instruction.get().strip() and task.get().strip() and not app.busy else ["disabled"])
        copy.state(["!disabled"] if state["command"] is not None and not app.busy else ["disabled"])
    def invalidate(*_):
        state["command"]=None;app.set_text(result,"");controls()
    def preview():
        t,i=task.get(),instruction.get()
        invalidate()
        def done(cmd):
            if (t,i)!=(task.get(),instruction.get()):
                app.status.set("Entrada alterada; valide novamente.");return
            state["command"]=cmd;app.set_text(result,cmd);app.status.set("Prévia validada; nenhuma tarefa persistida ou executada.")
        def fail(exc):
            invalidate();app.status.set("Prévia recusada: "+type(exc).__name__)
        app.submit(lambda:model.preview(t,i),done,fail,controls)
    def copy_command():
        if state["command"] is not None and not app.busy:
            root.clipboard_clear();root.clipboard_append(pretty(state["command"]))
            app.status.set("Contrato copiado; isto não autoriza despacho.")
    def inspect():
        def done(data):
            caps,proposal=data
            app.rows(catalog,[(k,v["version"],v["effect"]) for k,v in caps.items()])
            app.set_text(objective,proposal);app.status.set("Catálogo declarado e diagnóstico atualizados; não há execução.")
        def fail(exc):
            app.rows(catalog,[]);app.set_text(objective,"Indisponível");app.status.set("Consulta recusada: "+type(exc).__name__)
        app.submit(lambda:(model.catalog(),model.objective()),done,fail,controls)
    def load_history():
        def done(data):
            state["history"]=data["commands"];app.rows(history_table,[(c["task_id"],c["capability"],c["command_id"]) for c in data["commands"]]);app.set_text(history_detail,"Selecione um registro." if data["commands"] else "Nenhum registro." if data["available"] else "Journal ainda indisponível.")
            app.status.set("Histórico restrito à missão configurada; não alterado.")
        def fail(exc):
            state["history"]=[];app.rows(history_table,[]);app.set_text(history_detail,"Indisponível");app.status.set("Histórico recusado: "+type(exc).__name__)
        app.submit(model.history,done,fail,controls)
    def select(_):
        selected=history_table.selection()
        if selected:
            idx=history_table.index(selected[0])
            if idx<len(state["history"]):app.set_text(history_detail,state["history"][idx])
    history_table.bind("<<TreeviewSelect>>",select)
    check=app.button(bar,"Validar prévia",preview);check.pack(side="left")
    copy=app.button(bar,"Copiar contrato",copy_command);copy.pack(side="left",padx=8)
    inspect_b=app.button(commands,"Consultar catálogo e diagnóstico",inspect);inspect_b.pack(anchor="w")
    history_b=app.button(history,"Atualizar histórico",load_history);history_b.pack(anchor="w")
    task.trace_add("write",invalidate);instruction.trace_add("write",invalidate);controls()
    app.task=task;app.instruction=instruction;app.check_button=check;app.copy_button=copy;app.inspect_button=inspect_b;app.history_button=history_b;app.state=state;app.catalog_table=catalog;app.history_table=history_table
    return app

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--config",required=True);a=p.parse_args()
    import tkinter as tk
    model=InterpretationDesktop(a.config);root=tk.Tk();build(root,model);root.mainloop()
if __name__=="__main__":main()
