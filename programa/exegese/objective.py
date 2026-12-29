"""Compilação de critérios estáticos conhecidos para prévia; objetivo em texto é dado."""
import re
from .core import NAME,valid_needle,ClarificationRequired
from .dag import preview_dag
from .protocolo import validate
from .goal_logic import goal_conflict

METRICS={
 "files.sha256.verified":("calcular sha256 de ",{}),
 "files.stat.size_at_most":("verificar tamanho de ",{"max_bytes":(0,1048576)}),
 "files.stat.size_is":("verificar tamanho de ",{"bytes":(0,1048576)}),
 "files.line_count.at_least":("contar linhas de ",{"min_lines":(1,1048576)}),
 "files.word_count.at_least":("contar palavras de ",{"min_words":(1,1048576)}),
 "files.text_stats.at_least":("medir texto de ",{"min_words":(1,1048576),"min_lines":(1,1048576)})
}
def integer_in(value,lo,hi):return type(value) is int and lo<=value<=hi
def path_ok(a):return isinstance(a.get("path"),str) and re.fullmatch(NAME,a["path"]) is not None

def instruction_for(c):
    pred,a=c["predicate_id"],c["arguments"]
    if pred=="files.list.contains_any" and set(a)=={"min_count"} and integer_in(a["min_count"],1,50):
        return "listar arquivos"
    if pred=="files.text_count.at_least" and set(a)=={"path","needle","min_count"} and path_ok(a) and valid_needle(a["needle"]) and integer_in(a["min_count"],1,1048576):
        return 'contar ocorrências de "'+a["needle"]+'" em '+a["path"]
    if pred=="files.sha256.equals" and set(a)=={"path","sha256"} and path_ok(a) and valid_digest(a["sha256"]):
        return "calcular sha256 de "+a["path"]
    if pred in METRICS:
        prefix,limits=METRICS[pred]
        if set(a)=={"path",*limits} and path_ok(a) and all(integer_in(a[k],*v) for k,v in limits.items()):
            return prefix+a["path"]
    raise ClarificationRequired("critério desconhecido, dinâmico ou malformado")

def valid_digest(value):return isinstance(value,str) and bool(re.fullmatch("[a-f0-9]{64}",value))

def seed_choices(mission):
    validate("mission",mission)
    return [i for i,c in enumerate(mission["criteria"],1) if c["predicate_id"]=="files.list.contains_any"]

def selected_seed(mission,list_first,seed_index):
    if type(list_first) is not bool:raise ValueError("política de dependência inválida")
    if seed_index is not None and (type(seed_index) is not int or not list_first or seed_index not in seed_choices(mission)):
        raise ValueError("seed não declarado")
    if not list_first:return None
    choices=seed_choices(mission)
    if seed_index is None and len(choices)!=1:raise ClarificationRequired("escolha uma listagem autorizada")
    return seed_index if seed_index is not None else choices[0]

def preview_objective(mission,*,list_first=False,seed_index=None,executor_catalog=None):
    validate("mission",mission)
    if type(list_first) is not bool:raise ValueError("política de dependência inválida")
    criteria=mission["criteria"]
    if not 1<=len(criteria)<=min(16,mission["budget"]["max_tasks"]):raise ValueError("limite de critérios")
    steps=[{"task_id":f"task-{i+1:03d}","instruction":instruction_for(c),"depends_on":[]} for i,c in enumerate(criteria)]
    conflict=goal_conflict(criteria)
    if conflict is not None:
        raise ClarificationRequired(f"critérios incompatíveis: {conflict[0]} e {conflict[1]}")
    seed=selected_seed(mission,list_first,seed_index)
    if seed is not None:
        seed_id=f"task-{seed:03d}"
        for s in steps:
            if s["task_id"]!=seed_id:s["depends_on"]=[seed_id]
    return preview_dag(mission,steps,executor_catalog=executor_catalog)
