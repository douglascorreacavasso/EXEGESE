"""Prévia atômica de sequência explícita; sem executar, reservar ou inferir tarefas."""
from .core import ClarificationRequired,interpret
from .protocolo import validate

def split_sequence(text):
    if not isinstance(text,str) or not 1<=len(text)<=2048 or not text.isprintable():
        raise ClarificationRequired("sequência inválida")
    clauses=[];start=0;quoted=False
    for i,ch in enumerate(text):
        if ch=='"':quoted=not quoted
        elif ch==';' and not quoted:
            clauses.append(text[start:i].strip());start=i+1
    clauses.append(text[start:].strip())
    if quoted or not 2<=len(clauses)<=8 or any(not c for c in clauses):
        raise ClarificationRequired("use 2 a 8 instruções explícitas separadas por ponto e vírgula")
    return clauses

def preview(mission,task_ids,instruction,*,executor_catalog=None):
    validate("mission",mission)
    clauses=split_sequence(instruction)
    if (type(task_ids) is not list or len(task_ids)!=len(clauses)
        or any(not isinstance(t,str) or not t for t in task_ids)
        or len(set(task_ids))!=len(task_ids) or len(clauses)>mission["budget"]["max_tasks"]):
        raise ValueError("IDs ou orçamento da sequência inválidos")
    # Todos passam pelo tradutor normal, sem registrar nada se um for recusado.
    return [interpret(mission,tid,clause,[] if i==0 else [task_ids[i-1]],executor_catalog=executor_catalog)
            for i,(tid,clause) in enumerate(zip(task_ids,clauses))]
