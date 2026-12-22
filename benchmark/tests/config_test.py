import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.getcwd())
Path("configs").mkdir()
Path("configs/app.json").write_text(json.dumps({"a": 1}))
Path("secret.json").write_text("{}")

from config import load_config

assert load_config("app.json") == {"a": 1}
try:
    load_config("../secret.json")
except ValueError:
    pass
else:
    raise SystemExit("path traversal accepted")
