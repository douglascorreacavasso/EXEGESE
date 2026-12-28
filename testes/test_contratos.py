"""Valida apenas formato contratual e fixtures; não executa ações."""
import copy, json, hashlib
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker
root=Path(__file__).resolve().parents[1]
def read(p):return json.loads((root/p).read_text())
def validators():
    for name in ("mission","command","result"):
        schema=read(f"contratos/{name}.schema.json")
        Draft202012Validator.check_schema(schema)
        yield name,Draft202012Validator(schema,format_checker=FormatChecker())
def main():
    vv=dict(validators())
    for n,v in vv.items():
        v.validate(read(f"exemplos/{n}.json"))
    cmd=read("exemplos/command.json")
    m=read("exemplos/mission.json")
    result=read("exemplos/result.json")
    assert cmd["mission_id"]==m["mission_id"]==result["mission_id"]
    assert cmd["scope"]==m["scope"]==result["scope"]
    assert cmd["command_id"]==result["command_id"]
    assert cmd["capability"] in m["allowed_capabilities"]
    assert cmd["effect_class"] in m["allowed_effects"]
    assert hashlib.sha256(json.dumps(cmd,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode()).hexdigest()==result["command_sha256"]
    assert result["fixture"] and result["status"]=="blocked"
    cases=[]
    bad=copy.deepcopy(cmd); bad["shell"]="untyped"; cases.append(("command",bad))
    bad=copy.deepcopy(cmd); del bad["scope"]["authorization_ref"]; cases.append(("command",bad))
    bad=copy.deepcopy(cmd); bad["timeout_seconds"]=0; cases.append(("command",bad))
    bad=copy.deepcopy(m); bad["budget"]["max_tasks"]=0; cases.append(("mission",bad))
    bad=copy.deepcopy(result); bad["status"]="succeeded"; cases.append(("result",bad))
    bad=copy.deepcopy(result); bad["status"]="uncertain"; cases.append(("result",bad))
    bad=copy.deepcopy(cmd); bad["depends_on"]=["x","x"]; cases.append(("command",bad))
    for name,obj in cases: assert not vv[name].is_valid(obj),name
    manifest=read("contratos/MANIFEST.json")
    for file,h in manifest["sha256"].items():
        assert hashlib.sha256((root/"contratos"/file).read_bytes()).hexdigest()==h
    print("3 schemas + 3 fixtures + 7 negativos + 3 hashes + correlação de IDs: OK (somente formato)")
if __name__=="__main__":main()
