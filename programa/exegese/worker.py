"""Worker EXEGESE: um envelope stdin, uma resposta stdout, sem rede."""
import argparse
import json
import sys
from pathlib import Path
from jsonschema.exceptions import ValidationError
from .core import Interpreter,ClarificationRequired,available
from .learning import LearningInterpreter
from .sequence import preview
from .dag import preview_dag
from .objective import preview_objective,seed_choices
from .clarification import diagnose_objective
from .reference import resolve_reference,revalidate_reference
from .content_reference import compare_content
from .protocolo import canonical,digest,validate
from .wire import MAX_WIRE,load,response

def handle(req,config):
    m=config["mission"]
    validate("mission",m)
    if req["kind"]!="rpc.request" or req["service"]!="exegese" or req["mission_sha256"]!=digest(m):
        return response(req,"denied",{})
    op,a=req["operation"],req["arguments"]
    try:
        if op=="catalog" and a=={}:
            return response(req,"ok",{"catalog":available(m,config["catalog"])})
        if op=="translate" and set(a)=={"mode","previous_mission","previous_proof","current_proof"} and a["mode"]=="compare_content":
            return response(req,"ok",compare_content(a["previous_mission"],a["previous_proof"],m,a["current_proof"],executor_catalog=config["catalog"]))
        if op=="translate" and set(a)=={"mode","previous_mission","previous_proof","current_proof","query","selected"} and a["mode"]=="revalidate_reference":
            return response(req,"ok",revalidate_reference(a["previous_mission"],a["previous_proof"],m,a["current_proof"],a["query"],selected=a["selected"],executor_catalog=config["catalog"]))
        if op=="translate" and set(a)=={"mode","command","receipt","evidence","query"} and a["mode"]=="resolve_reference":
            return response(req,"ok",resolve_reference(m,a["command"],a["receipt"],a["evidence"],a["query"],executor_catalog=config["catalog"]))
        if op=="translate" and a=={"mode":"seed_choices"}:
            return response(req,"ok",{"choices":seed_choices(m)})
        if op=="translate" and set(a) in ({"mode","list_first"},{"mode","list_first","seed_index"}) and a["mode"]=="diagnose_objective":
            return response(req,"ok",diagnose_objective(m,list_first=a["list_first"],seed_index=a.get("seed_index"),executor_catalog=config["catalog"]))
        if op=="translate" and set(a) in ({"mode","list_first"},{"mode","list_first","seed_index"}) and a["mode"]=="objective":
            return response(req,"ok",{"commands":preview_objective(m,list_first=a["list_first"],seed_index=a.get("seed_index"),executor_catalog=config["catalog"])})
        if op=="translate" and set(a)=={"mode","steps"} and a["mode"]=="dag":
            return response(req,"ok",{"commands":preview_dag(m,a["steps"],executor_catalog=config["catalog"])})
        if op=="translate" and set(a)=={"mode","task_ids","instruction"} and a["mode"]=="sequence":
            return response(req,"ok",{"commands":preview(m,a["task_ids"],a["instruction"],executor_catalog=config["catalog"])})
        if op!="translate" or set(a)!={"task_id","instruction","depends_on"} or not isinstance(a["depends_on"],list):
            raise PermissionError("operação não permitida")
        x=(LearningInterpreter(config["db"],config["learning_db"],executor_catalog=config["catalog"]) if "learning_db" in config else Interpreter(config["db"],executor_catalog=config["catalog"]))
        try: command=x.translate(m,a["task_id"],a["instruction"],a["depends_on"])
        finally: x.close()
        return response(req,"ok",{"command":command})
    except ClarificationRequired: return response(req,"clarify",{})
    except PermissionError as exc:
        # Recusa explícita da política (sem errno) não é falha do SO.
        # Acesso a recurso local indisponível não prova ausência de efeito.
        return response(req,"unavailable" if exc.errno is not None else "denied",{})
    except (ValueError,TypeError,KeyError,ValidationError): return response(req,"invalid",{})
    except Exception: return response(req,"unavailable",{})

def main():
    p=argparse.ArgumentParser();p.add_argument("--config",required=True);a=p.parse_args()
    config=json.loads(Path(a.config).read_text(encoding="utf-8"))
    if type(config) is not dict or set(config) not in ({"mission","db","catalog"},{"mission","db","catalog","learning_db"}) or not isinstance(config["catalog"],dict):
        return 2
    try:
        req=load(sys.stdin.buffer.read(MAX_WIRE+1))
        if req["kind"]!="rpc.request": return 2
        res=handle(req,config)
        sys.stdout.buffer.write(canonical(res).encode("utf-8"))
    except Exception: return 2
    return 0

if __name__=="__main__":raise SystemExit(main())
