import json
from pathlib import Path

from core.game_state import GameState

SAVE_PATH = Path(__file__).resolve().parent.parent / "saves" / "save.json"


def save(state, path=SAVE_PATH):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state.to_dict(), indent=2), encoding="utf-8")


def load(path=SAVE_PATH):
    """Return the saved GameState, or a fresh one if there is no save."""
    if not path.exists():
        return GameState()
    return GameState(**json.loads(path.read_text(encoding="utf-8")))
