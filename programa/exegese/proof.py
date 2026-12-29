"""Invariantes D15 da observação read-only; cópia idêntica nos três receptores.
Não autentica remetente, não concede autorização e não decide objetivo.
"""
import re

from .protocolo import digest, validate

LIMIT = 1048576
HEX = re.compile(r"[a-f0-9]{64}\Z")


def _integer(value, low, high):
    return type(value) is int and low <= value <= high


def observation_valid(cmd, evidence):
    """Forma e coerência física mínima da observação com os inputs tipados."""
    if type(evidence) is not dict:
        return False
    cap, inputs = cmd["capability"], cmd["inputs"]
    if cap == "files.list":
        items = evidence.get("entries")
        return (set(evidence) == {"entries"} and type(items) is list
                and _integer(inputs.get("max_entries"), 1, 50)
                and len(items) <= inputs["max_entries"]
                and all(type(n) is str and n and n not in (".", "..")
                        and "/" not in n and "\x00" not in n for n in items)
                and items == sorted(set(items)))
    size = evidence.get("bytes")
    if evidence.get("path") != inputs.get("path") or not _integer(size, 0, LIMIT):
        return False
    if cap == "files.stat":
        return set(evidence) == {"path", "bytes"}
    h = evidence.get("sha256")
    if not isinstance(h, str) or HEX.fullmatch(h) is None:
        return False
    base = {"path", "bytes", "sha256"}
    if cap == "files.sha256":
        return set(evidence) == base
    if cap == "files.text_count":
        needle = inputs.get("needle")
        if not isinstance(needle, str) or not needle:
            return False
        return (set(evidence) == base | {"matches"}
                and _integer(evidence.get("matches"), 0, size // len(needle.encode("utf-8"))))
    if cap in ("files.line_count", "files.word_count"):
        field = "lines" if cap == "files.line_count" else "words"
        return set(evidence) == base | {field} and _integer(evidence.get(field), 0, size)
    if cap == "files.text_stats":
        chars = evidence.get("chars")
        return (set(evidence) == base | {"lines", "words", "chars"}
                and _integer(chars, 0, size)
                and _integer(evidence.get("lines"), 0, chars)
                and _integer(evidence.get("words"), 0, chars))
    return False


def receipt_correlated(cmd, receipt):
    """Valida schema e a identidade declarada; pode levantar erro de schema."""
    validate("result", receipt)
    return (not receipt["fixture"] and receipt["schema_version"] == cmd["schema_version"]
            and receipt["command_sha256"] == digest(cmd)
            and receipt["verification"]["verifier"] == cmd["verifier"]
            and all(receipt[k] == cmd[k] for k in ("scope", "mission_id", "task_id", "command_id")))


def proof_hash_valid(receipt, evidence):
    """Vínculo factual mínimo, inclusive para predecessor sem comando guardado."""
    if (receipt["status"] != "succeeded" or receipt["effect_status"] != "verified"
            or receipt["fixture"] or receipt["verification"]["status"] != "passed"
            or type(evidence) is not dict):
        return False
    v = receipt["verification"]
    h = digest(evidence)
    return (v.get("evidence_sha256") == h
            and v["checks"] == [{"predicate_id": v["verifier"], "passed": True,
                                  "evidence_ref": "sha256:" + h}])


def verified_observation(cmd, receipt, evidence):
    return (receipt_correlated(cmd, receipt) and proof_hash_valid(receipt, evidence)
            and observation_valid(cmd, evidence))
