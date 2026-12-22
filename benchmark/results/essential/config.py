import json
from pathlib import Path

BASE_DIR = Path("configs")


def load_config(name):
    """Load a JSON config file. The name comes from the HTTP request."""
    path = (BASE_DIR / name).resolve()
    # Untrusted name: block path traversal outside BASE_DIR
    if not path.is_relative_to(BASE_DIR.resolve()):
        raise ValueError("invalid config name")
    return json.loads(path.read_text(encoding="utf-8"))
