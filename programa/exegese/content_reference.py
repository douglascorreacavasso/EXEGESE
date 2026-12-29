"""D13: comparar fingerprints de conteúdo comprovados, sem inferir identidade física."""
import re
from .core import NAME,available
from .protocolo import validate,digest

HEX=re.compile(r"[a-f0-9]{64}\Z")
def fingerprint(mission,proof,*,executor_catalog=None):
    validate("mission",mission)
    if type(proof) is not dict or set(proof)!={"command","receipt","evidence"}:raise ValueError("prova inválida")
    c,r,e=(proof[k] for k in ("command","receipt","evidence"))
    validate("command",c);validate("result",r)
    tid=c["task_id"];idx=int(tid[5:])-1 if re.fullmatch(r"task-[0-9]{3}",tid) else -1
    if not 0<=idx<len(mission["criteria"]):raise PermissionError("tarefa não declarada")
    t=mission["criteria"][idx];a=t["arguments"]
    if (t["predicate_id"] not in ("files.sha256.verified","files.sha256.equals")
        or set(a)!=({"path"} if t["predicate_id"]=="files.sha256.verified" else {"path","sha256"})
        or not isinstance(a["path"],str) or re.fullmatch(NAME,a["path"]) is None):
        raise PermissionError("critério estático SHA-256 necessário")
    if ("files.sha256" not in available(mission,executor_catalog) or c["capability"]!="files.sha256"
        or c["scope"]!=mission["scope"] or c["mission_id"]!=mission["mission_id"]
        or c["capability_version"]!="1.0.0" or c["effect_class"]!="read_only"
        or c["inputs"]!={"path":a["path"]} or c["verifier"]!="files.sha256.receipt"
        or c["timeout_seconds"]>min(30,mission["budget"]["max_duration_seconds"])
        or c["preconditions"]!=[{"predicate_id":"scope.root.authorized","arguments":{}}]
        or c["postconditions"]!=[{"predicate_id":"files.sha256.receipt","arguments":c["inputs"]}]):
        raise PermissionError("comando de fingerprint divergente")
    if (type(e) is not dict or set(e)!={"path","bytes","sha256"} or e["path"]!=a["path"]
        or type(e["bytes"]) is not int or not 0<=e["bytes"]<=1048576 or not isinstance(e["sha256"],str) or not HEX.fullmatch(e["sha256"])
        or (t["predicate_id"]=="files.sha256.equals" and e["sha256"]!=a["sha256"])):
        raise PermissionError("evidência ou critério divergente")
    h=digest(e);v=r["verification"]
    if (r["fixture"] or r["status"]!="succeeded" or r["effect_status"]!="verified" or r["command_sha256"]!=digest(c)
        or any(r[k]!=c[k] for k in ("scope","mission_id","task_id","command_id"))
        or v["status"]!="passed" or v["verifier"]!=c["verifier"] or v.get("evidence_sha256")!=h
        or v["checks"]!=[{"predicate_id":c["verifier"],"passed":True,"evidence_ref":"sha256:"+h}]):
        raise PermissionError("recibo inválido")
    return {"path":e["path"],"bytes":e["bytes"],"sha256":e["sha256"],"evidence_sha256":h}

def compare_content(previous_mission,previous_proof,current_mission,current_proof,*,executor_catalog=None):
    validate("mission",previous_mission);validate("mission",current_mission)
    if (previous_mission["scope"]!=current_mission["scope"] or
        previous_mission["mission_id"]==current_mission["mission_id"]):
        raise PermissionError("missões distintas do mesmo escopo exigidas")
    old=fingerprint(previous_mission,previous_proof);new=fingerprint(current_mission,current_proof,executor_catalog=executor_catalog)
    same=old["sha256"]==new["sha256"] and old["bytes"]==new["bytes"]
    return {"status":"same_content" if same else "different_content","same_name":old["path"]==new["path"],
            "previous":old,"current":new,"physical_identity_proven":False,"authority":False}
