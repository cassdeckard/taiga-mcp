import os
import sys
from pathlib import Path

# `app` reads `DESTRUCTIVE_ENABLED` at import time; `/actions/delete_*` routes exist only
# when true. Set before any test module imports `app` so action-proxy delete tests get 200.
os.environ["TAIGA_DESTRUCTIVE_MODE"] = "on"

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
