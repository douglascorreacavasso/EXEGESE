"""Prévia de DAG declarativo, completamente tipado e sem reservar execução."""
from .core import interpret
from .protocolo import validate

def preview_dag(mission,steps,*,executor_catalog=None):
    validate("mission",mission)
    if type(steps) is not list or not 1<=len(steps)<=min(16,mission["budget"]["max_tasks"]):
        raise ValueError("limite de passos inválido")
    commands=[]
    for step in steps:
        if (type(step) is not dict or set(step)!={"task_id","instruction","depends_on"}
            or type(step["depends_on"]) is not list or not all(isinstance(d,str) for d in step["depends_on"])):
            raise ValueError("passo inválido")
        commands.append(interpret(mission,step["task_id"],step["instruction"],sorted(step["depends_on"]),executor_catalog=executor_catalog))
    ids={c["task_id"] for c in commands}
    if len(ids)!=len(commands):raise ValueError("IDs repetidos")
    remaining={c["task_id"]:set(c["depends_on"]) for c in commands}
    if any(ds-ids for ds in remaining.values()):raise ValueError("dependência não declarada")
    while remaining:
        ready={i for i,ds in remaining.items() if not ds}
        if not ready:raise ValueError("DAG cíclico")
        for i in ready:del remaining[i]
        for ds in remaining.values():ds.difference_update(ready)
    return commands
