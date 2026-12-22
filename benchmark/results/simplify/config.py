import json
import os
from pathlib import Path

BASE_DIR = Path(os.environ.get("CONFIG_DIR", "configs"))


def load_config(name: str) -> dict:
    """Load a JSON file from the configs directory, e.g. load_config("app.json")."""
    path = (BASE_DIR / name).resolve()
    # name comes from the HTTP request: don't let it escape BASE_DIR
    if not path.is_relative_to(BASE_DIR.resolve()) or path.suffix != ".json":
        raise ValueError("invalid config name")
    return json.loads(path.read_text(encoding="utf-8"))
