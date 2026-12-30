"""Interpretador determinístico PT-BR com catálogo tipado; não executa ações."""
import json
import re
import sqlite3
from .protocolo import canonical, digest, validate

NAME = r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}"
CAPABILITIES = {
    "files.list": {"version": "1.0.0", "effect": "read_only"},
    "files.sha256": {"version": "1.0.0", "effect": "read_only"},
    "files.stat": {"version": "1.0.0", "effect": "read_only"},
    "files.text_count": {"version": "1.0.0", "effect": "read_only"},
    "files.line_count": {"version": "1.0.0", "effect": "read_only"},
    "files.word_count": {"version": "1.0.0", "effect": "read_only"},
    "files.text_stats": {"version": "1.0.0", "effect": "read_only"},
}

def available(mission, executor_catalog=None):
    """Interseção de autorização e disponibilidade declarada, nunca concessão."""
    validate("mission", mission)
    if "read_only" not in mission["allowed_effects"]:
        return {}
    return {cap: meta.copy() for cap, meta in CAPABILITIES.items()
            if cap in mission["allowed_capabilities"] and
            (executor_catalog is None or executor_catalog.get(cap) == meta)}


class ClarificationRequired(ValueError):
    """Nenhum comando quando faltam referência/estrutura inequívocas."""
    def __init__(self, message, examples=()):
        super().__init__(message)
        self.examples = tuple(examples)

def valid_needle(needle):
    return isinstance(needle, str) and 1 <= len(needle) <= 80 and needle.isprintable() and '"' not in needle and bool(needle.strip())

def interpret(mission, task_id, instruction, depends_on=(), *, executor_catalog=None):
    validate("mission", mission)
    if not isinstance(instruction,str) or len(instruction) > 256 or not instruction.strip() or not instruction.strip().isprintable():
        raise ClarificationRequired("instrução vazia, longa ou com controles")
    text = instruction.strip()
    if re.fullmatch(r"(?:listar|liste) arquivos", text, re.IGNORECASE):
        cap, inputs = "files.list", {"path": ".", "max_entries": 50}
    elif (m := re.fullmatch(r"(?:listar|liste) até ([1-9]|[1-4][0-9]|50) arquivos", text, re.IGNORECASE)):
        cap, inputs = "files.list", {"path": ".", "max_entries": int(m.group(1))}
    elif (m := re.fullmatch(r"(?i:verificar tamanho de|verifique o tamanho de) (" + NAME + ")", text)):
        cap, inputs = "files.stat", {"path": m.group(1)}
    elif (m := re.fullmatch(r"(?i:calcular sha-?256 de|calcule o sha-?256 de) (" + NAME + ")", text)):
        cap, inputs = "files.sha256", {"path": m.group(1)}
    elif (m := re.fullmatch(r'(?i:contar ocorrências de|conte as ocorrências de) "([^"]{1,80})" (?i:em) (' + NAME + ')', text)) and valid_needle(m.group(1)):
        cap, inputs = "files.text_count", {"path": m.group(2), "needle": m.group(1)}
    elif (m := re.fullmatch(r"(?i:contar linhas de|conte as linhas de) (" + NAME + ")", text)):
        cap,inputs="files.line_count",{"path":m.group(1)}
    elif (m := re.fullmatch(r"(?i:contar palavras de|conte as palavras de) (" + NAME + ")", text)):
        cap,inputs="files.word_count",{"path":m.group(1)}
    elif (m := re.fullmatch(r"(?i:medir texto de|meça o texto de) (" + NAME + ")", text)):
        cap,inputs="files.text_stats",{"path":m.group(1)}
    else:
        raise ClarificationRequired("instrução ambígua ou capacidade não implementada",
            ('listar arquivos', 'calcular sha256 de NOME', 'verificar tamanho de NOME',
             'contar ocorrências de "TEXTO" em NOME', "contar linhas de NOME", "contar palavras de NOME", "medir texto de NOME"))
    if cap not in available(mission, executor_catalog):
        raise PermissionError("capacidade/efeito fora da missão")
    if (not isinstance(depends_on, (list, tuple)) or len(depends_on) > 32
            or not all(isinstance(d, str) for d in depends_on)):
        raise ValueError("dependências exigem lista ou tupla de IDs")
    deps = list(depends_on)
    if task_id in deps or len(set(deps)) != len(deps):
        raise ValueError("dependência própria ou duplicada")
    verifier = cap + ".receipt"
    ident = digest([mission["scope"], mission["mission_id"], task_id, cap, inputs, deps])
    command = {
        "schema_version": "1.0.0", "mission_id": mission["mission_id"], "task_id": task_id,
        "command_id": "cmd-" + ident, "scope": mission["scope"].copy(), "capability": cap,
        "capability_version": "1.0.0", "inputs": inputs,
        "preconditions": [{"predicate_id": "scope.root.authorized", "arguments": {}}],
        "postconditions": [{"predicate_id": verifier, "arguments": inputs.copy()}],
        "verifier": verifier, "effect_class": "read_only",
        "timeout_seconds": min(30, mission["budget"]["max_duration_seconds"]),
        "idempotency_key": "idem-" + ident, "depends_on": deps,
    }
    validate("command", command)
    return command

class Interpreter:
    def __init__(self, db_path, *, executor_catalog=None):
        self.catalog = json.loads(canonical(executor_catalog)) if executor_catalog is not None else None
        self.db = sqlite3.connect(db_path)
        self.db.execute("CREATE TABLE IF NOT EXISTS interpretations (id TEXT PRIMARY KEY, mission TEXT NOT NULL, command TEXT NOT NULL)")
        self.db.commit()

    def close(self):
        self.db.close()

    def translate(self, mission, task_id, instruction, depends_on=()):
        cmd = interpret(mission, task_id, instruction, depends_on, executor_catalog=self.catalog)
        key = digest([cmd["scope"], cmd["mission_id"], task_id])
        value = canonical(cmd)
        mission_hash = digest(mission)
        with self.db:
            self.db.execute("INSERT OR IGNORE INTO interpretations VALUES(?,?,?)", (key, mission_hash, value))
            old = self.db.execute("SELECT mission, command FROM interpretations WHERE id=?", (key,)).fetchone()
            if old != (mission_hash, value):
                raise ValueError("tarefa já interpretada com conteúdo diferente")
        return json.loads(value)
