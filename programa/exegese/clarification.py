"""D9: diagnóstico de slots sem adivinhar valores, editar missão ou emitir comando."""
from .core import available, valid_needle
from .objective import METRICS, integer_in, path_ok, valid_digest, selected_seed
from .core import ClarificationRequired
from .protocolo import validate
from .goal_logic import goal_conflict

def rules():
    specs={
        "files.sha256.equals":("files.sha256",{"path":lambda v:path_ok({"path":v}),"sha256":valid_digest}),
        "files.list.contains_any":("files.list",{"min_count":lambda v:integer_in(v,1,50)}),
        "files.text_count.at_least":("files.text_count",{"path":lambda v:path_ok({"path":v}),
            "needle":valid_needle,"min_count":lambda v:integer_in(v,1,1048576)})}
    for pred,(_,limits) in METRICS.items():
        specs[pred]=(pred.rsplit(".",1)[0],{"path":lambda v:path_ok({"path":v}),
             **{field:(lambda v,lim=lim:integer_in(v,*lim)) for field,lim in limits.items()}})
    return specs

def diagnose_objective(mission,*,list_first=False,seed_index=None,executor_catalog=None):
    validate("mission",mission)
    if type(list_first) is not bool:raise ValueError("política inválida")
    specs=rules();issues=[];criteria=mission["criteria"];catalog=available(mission,executor_catalog)
    def add(index,code,fields=()):
        issues.append({"criterion_index":index,"code":code,"fields":sorted(fields)})
    if len(criteria)>min(16,mission["budget"]["max_tasks"]):
        add(0,"budget_exceeded")
    try:selected_seed(mission,list_first,seed_index)
    except ClarificationRequired:add(0,"list_seed_ambiguous")
    for index,c in enumerate(criteria,1):
        pred=c["predicate_id"];a=c["arguments"]
        if pred not in specs:
            add(index,"unsupported_predicate");continue
        cap,fields=specs[pred]
        missing=set(fields)-set(a)
        invalid=[k for k in fields if k in a and not fields[k](a[k])]
        if missing:add(index,"missing_fields",missing)
        if invalid:add(index,"invalid_fields",invalid)
        # Nomes arbitrários de campos extras não são ecoados.
        if set(a)-set(fields):add(index,"unexpected_fields")
        if cap not in catalog:add(index,"capability_unavailable")
    # Não inferir relação de slots inválidos; corrigir diagnóstico primeiro.
    if not issues:
        conflict=goal_conflict(criteria)
        if conflict is not None:
            for index in sorted(set(conflict)):
                add(index,"contradictory_criteria")
    return {"ready":not issues,"issues":issues}
