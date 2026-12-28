"""Compilação de critérios estáticos conhecidos para prévia; objetivo em texto é dado."""
import re
from .core import NAME,valid_needle,ClarificationRequired
from .dag import preview_dag
from .protocolo import validate

METRICS={
 "files.sha256.verified":("calcular sha256 de ",{}),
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
    if pred in METRICS:
        prefix,limits=METRICS[pred]
        if set(a)=={"path",*limits} and path_ok(a) and all(integer_in(a[k],*v) for k,v in limits.items()):
            return prefix+a["path"]
    raise ClarificationRequired("critério desconhecido, dinâmico ou malformado")

def preview_objective(mission,*,list_first=False,executor_catalog=None):
    validate("mission",mission)
    if type(list_first) is not bool:raise ValueError("política de dependência inválida")
    criteria=mission["criteria"]
    if not 1<=len(criteria)<=min(16,mission["budget"]["max_tasks"]):raise ValueError("limite de critérios")
    steps=[{"task_id":f"task-{i+1:03d}","instruction":instruction_for(c),"depends_on":[]} for i,c in enumerate(criteria)]
    if list_first:
        seeds=[s["task_id"] for s,c in zip(steps,criteria) if c["predicate_id"]=="files.list.contains_any"]
        if len(seeds)!=1:raise ClarificationRequired("list_first requer exatamente uma listagem")
        for s in steps:
            if s["task_id"]!=seeds[0]:s["depends_on"]=seeds.copy()
    return preview_dag(mission,steps,executor_catalog=executor_catalog)
