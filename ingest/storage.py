import json
from datetime import date
from pathlib import Path

RAW_DIR = Path('data/raw/estat')


def raw_path(table_id, suffix):
    return RAW_DIR / f'{table_id}_{date.today().isoformat()}{suffix}'

def save_json(data, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def save_bytes(data, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return path
