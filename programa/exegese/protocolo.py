"""Funções locais para o contrato 1.0.0, sem banco compartilhado."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)

def digest(value):
    return hashlib.sha256(canonical(value).encode("utf-8")).hexdigest()

def validate(kind, value):
    schema = json.loads((ROOT / "contratos" / (kind + ".schema.json")).read_text(encoding="utf-8"))
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(value)
    canonical(value)

def utc():
    return datetime.now(timezone.utc).isoformat()
