"""Interpretador determinístico PT-BR; não executa nem autoriza ações."""
import json
import re
import sqlite3
from .protocolo import canonical, digest, validate

NAME = r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}"

def interpret(mission, task_id, instruction, depends_on=()):
    validate("mission", mission)
    text = instruction.strip()
    if text == "listar arquivos":
        cap, inputs = "files.list", {"path": ".", "max_entries": 50}
    elif (m := re.fullmatch(r"calcular sha256 de (" + NAME + ")", text)):
        cap, inputs = "files.sha256", {"path": m.group(1)}
    else:
        raise ValueError("instrução ambígua ou capacidade não implementada")
    if cap not in mission["allowed_capabilities"] or "read_only" not in mission["allowed_effects"]:
        raise PermissionError("capacidade/efeito fora da missão")
    verifier = cap + ".receipt"
    ident = digest([mission["scope"], mission["mission_id"], task_id, cap, inputs, list(depends_on)])
    command = {
        "schema_version": "1.0.0", "mission_id": mission["mission_id"], "task_id": task_id,
        "command_id": "cmd-" + ident, "scope": mission["scope"].copy(), "capability": cap,
        "capability_version": "1.0.0", "inputs": inputs,
        "preconditions": [{"predicate_id": "scope.root.authorized", "arguments": {}}],
        "postconditions": [{"predicate_id": verifier, "arguments": inputs.copy()}],
        "verifier": verifier, "effect_class": "read_only",
        "timeout_seconds": min(30, mission["budget"]["max_duration_seconds"]),
        "idempotency_key": "idem-" + ident, "depends_on": list(depends_on),
    }
    validate("command", command)
    return command

class Interpreter:
    def __init__(self, db_path):
        self.db = sqlite3.connect(db_path)
        self.db.execute("CREATE TABLE IF NOT EXISTS interpretations (id TEXT PRIMARY KEY, mission TEXT NOT NULL, command TEXT NOT NULL)")
        self.db.commit()

    def close(self):
        self.db.close()

    def translate(self, mission, task_id, instruction, depends_on=()):
        cmd = interpret(mission, task_id, instruction, depends_on)
        key = digest([cmd["scope"], cmd["mission_id"], task_id])
        value = canonical(cmd)
        mission_hash = digest(mission)
        with self.db:
            self.db.execute("INSERT OR IGNORE INTO interpretations VALUES(?,?,?)", (key, mission_hash, value))
            old = self.db.execute("SELECT mission, command FROM interpretations WHERE id=?", (key,)).fetchone()
            if old != (mission_hash, value):
                raise ValueError("tarefa já interpretada com conteúdo diferente")
        return json.loads(value)
