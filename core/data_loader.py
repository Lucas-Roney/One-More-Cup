import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_json(relative_path):
    return json.loads((DATA_DIR / relative_path).read_text(encoding="utf-8"))
