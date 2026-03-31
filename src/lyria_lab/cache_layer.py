import hashlib
import json
from pathlib import Path

CACHE_DIR = Path(".cache/lyria")
CACHE_DIR.mkdir(parents=True, exist_ok=True)

def prompt_hash(payload: dict) -> str:
    normalized = json.dumps(payload, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()

def cache_get(key: str):
    path = CACHE_DIR / f"{key}.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return None

def cache_set(key: str, value: dict):
    path = CACHE_DIR / f"{key}.json"
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False), encoding="utf-8")

