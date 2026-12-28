"""D11: resolução informativa de referência a partir de listagem comprovada.
Hash prova correlação, não autenticação de quem forneceu o recibo.
"""
import re
from .core import NAME,available
from .protocolo import validate,digest

def resolve_reference(mission,command,receipt,evidence,query,*,executor_catalog=None):
    validate("mission",mission);validate("command",command);validate("result",receipt)
    if type(query) is not dict or set(query)!={"mode","value"} or query["mode"] not in ("exact","prefix"):
        raise ValueError("consulta inválida")
    if not isinstance(query["value"],str) or not re.fullmatch(NAME,query["value"]):
        raise ValueError("referência inválida")
    # Somente critérios estáticos de listagem conhecidos, não expandir busca.
    if ("files.list" not in available(mission,executor_catalog) or command["capability"]!="files.list" or
        command["mission_id"]!=mission["mission_id"] or command["scope"]!=mission["scope"] or
        command["effect_class"]!="read_only" or command["capability_version"]!="1.0.0" or
        command["inputs"]!={"path":".","max_entries":50} or command["verifier"]!="files.list.receipt" or
        command["timeout_seconds"]>min(30,mission["budget"]["max_duration_seconds"]) or
        command["preconditions"]!=[{"predicate_id":"scope.root.authorized","arguments":{}}] or
        command["postconditions"]!=[{"predicate_id":"files.list.receipt","arguments":command["inputs"]}]):
        raise PermissionError("listagem não autorizada")
    tid=command["task_id"]
    idx=int(tid[5:])-1 if re.fullmatch(r"task-[0-9]{3}",tid) else -1
    if not 0<=idx<len(mission["criteria"]):raise PermissionError("critério não declarado")
    criterion=mission["criteria"][idx];a=criterion["arguments"]
    if (criterion["predicate_id"]!="files.list.contains_any" or set(a)!={"min_count"} or
        type(a["min_count"]) is not int or not 1<=a["min_count"]<=50):
        raise PermissionError("critério de listagem inválido")
    if (receipt["fixture"] or receipt["status"]!="succeeded" or receipt["effect_status"]!="verified" or
        receipt["command_sha256"]!=digest(command) or
        any(receipt[k]!=command[k] for k in ("scope","mission_id","task_id","command_id"))):
        raise PermissionError("recibo não correlacionado")
    if type(evidence) is not dict or set(evidence)!={"entries"}:raise ValueError("evidência inválida")
    entries=evidence["entries"]
    if (type(entries) is not list or not a["min_count"]<=len(entries)<=50 or
        not all(type(x) is str for x in entries) or entries!=sorted(set(entries))):
        raise ValueError("listagem inválida")
    h=digest(evidence);v=receipt["verification"]
    if (v["status"]!="passed" or v["verifier"]!=command["verifier"] or v.get("evidence_sha256")!=h or
        v["checks"]!=[{"predicate_id":command["verifier"],"passed":True,"evidence_ref":"sha256:"+h}]):
        raise PermissionError("evidência não comprovada")
    # Nomes simples ASCII apenas. Literal, sem glob/regex fornecida pelo usuário.
    value=query["value"].casefold()
    choices=[x for x in entries if re.fullmatch(NAME,x) and
             (x.casefold()==value if query["mode"]=="exact" else x.casefold().startswith(value))]
    return {"status":"unique" if len(choices)==1 else "ambiguous" if choices else "missing",
            "candidates":choices,"evidence_sha256":h}

def revalidate_reference(previous_mission,previous_proof,current_mission,current_proof,query,*,selected=None,executor_catalog=None):
    """D12: compara dois snapshots comprovados; não confere autorização de ação."""
    validate("mission",previous_mission);validate("mission",current_mission)
    if (previous_mission["scope"]!=current_mission["scope"] or
        previous_mission["mission_id"]==current_mission["mission_id"]):
        raise PermissionError("nova missão independente no mesmo escopo exigida")
    for p in (previous_proof,current_proof):
        if type(p) is not dict or set(p)!={"command","receipt","evidence"}:raise ValueError("prova inválida")
    old=resolve_reference(previous_mission,**previous_proof,query=query)
    # Validar a nova evidência mesmo se ainda houver ambiguidade a esclarecer.
    new=resolve_reference(current_mission,**current_proof,query=query,executor_catalog=executor_catalog)
    if previous_proof["receipt"]["command_sha256"]==current_proof["receipt"]["command_sha256"]:
        raise PermissionError("recibo repetido")
    if selected is not None and (not isinstance(selected,str) or selected not in old["candidates"]):
        raise PermissionError("seleção não pertence à evidência anterior")
    choice=selected if selected is not None else old["candidates"][0] if old["status"]=="unique" else None
    if choice is None:
        status="clarification_required" if old["status"]=="ambiguous" else "previous_missing"
        candidates=new["candidates"]
    else:
        exact=resolve_reference(current_mission,**current_proof,query={"mode":"exact","value":choice},executor_catalog=executor_catalog)
        candidates=exact["candidates"]
        status=("confirmed" if candidates==[choice] else "ambiguous" if len(candidates)>1
                else "changed" if candidates else "missing")
    return {"status":status,"selected":choice,"previous_candidates":old["candidates"],
            "current_candidates":candidates,"previous_evidence_sha256":old["evidence_sha256"],
            "current_evidence_sha256":new["evidence_sha256"],"authority":False}
