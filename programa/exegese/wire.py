"""Envelope D4 de uma mensagem por processo; transporte JSON, sem pickle."""
import json
import uuid
from .protocolo import canonical,digest,validate

MAX_WIRE=262144

def check(value):
    validate("wire",value)
    if len(canonical(value).encode("utf-8"))>MAX_WIRE:
        raise ValueError("envelope grande demais")
    return value

def load(raw):
    if len(raw)>MAX_WIRE:
        raise ValueError("envelope grande demais")
    def unique(pairs):
        out={}
        for key,value in pairs:
            if key in out: raise ValueError("chave duplicada")
            out[key]=value
        return out
    return check(json.loads(raw.decode("utf-8"),object_pairs_hook=unique))

def request(mission, service, operation, arguments):
    validate("mission",mission)
    return check({"schema_version":"1.0.0","kind":"rpc.request","request_id":uuid.uuid4().hex,
                  "mission_sha256":digest(mission),"service":service,"operation":operation,"arguments":arguments})

def response(req,status,data):
    return check({"schema_version":"1.0.0","kind":"rpc.response","request_id":req["request_id"],
                  "mission_sha256":req["mission_sha256"],"request_sha256":digest(req),
                  "service":req["service"],"operation":req["operation"],"status":status,"data":data})

def correlated(req,res):
    check(req);check(res)
    if (req["kind"]!="rpc.request" or res["kind"]!="rpc.response" or
        any(res[k]!=req[k] for k in ("request_id","mission_sha256","service","operation")) or
        res["request_sha256"]!=digest(req)):
        raise ValueError("resposta não correlacionada")
    if res["status"]!="ok":
        if res["data"]: raise ValueError("resposta de erro contém dados")
        error={"denied":PermissionError,"clarify":ValueError,"invalid":ValueError,
               "unavailable":ConnectionError}[res["status"]]
        raise error("worker: "+res["status"])
    return res["data"]

def proposal_request(mission,goal,candidates):
    validate("mission",mission)
    return check({"schema_version":"1.0.0","kind":"proposal.request","request_id":uuid.uuid4().hex,
                  "mission_sha256":digest(mission),"goal_sha256":goal,"candidates":list(candidates)})

def proposal_response(req,ranking):
    return check({"schema_version":"1.0.0","kind":"proposal.response","request_id":req["request_id"],
                  "mission_sha256":req["mission_sha256"],"request_sha256":digest(req),"ranking":list(ranking)})

def accepted_ranking(req,res):
    check(req);check(res)
    if (req["kind"]!="proposal.request" or res["kind"]!="proposal.response" or
        any(res[k]!=req[k] for k in ("request_id","mission_sha256")) or res["request_sha256"]!=digest(req) or
        len(res["ranking"])!=len(req["candidates"]) or set(res["ranking"])!=set(req["candidates"])):
        raise ValueError("proposta divergente ou fora das alternativas")
    return res["ranking"].copy()
