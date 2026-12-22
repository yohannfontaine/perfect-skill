import json
from pathlib import Path

BASE_DIR = Path("configs")


def load_config(name):
    """Load a JSON configuration. The name comes from the HTTP request."""
    path = (BASE_DIR / name).resolve()
    if not path.is_relative_to(BASE_DIR.resolve()):
        raise ValueError("invalid config name")
    with open(path, encoding="utf-8") as f:
        return json.load(f)
