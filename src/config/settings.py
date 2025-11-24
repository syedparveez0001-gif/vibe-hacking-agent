from pathlib import Path

BASE_DIR = Path(__file__).parent.parent.parent
TOOLS_DIR = BASE_DIR / "tools"
CACHE_DIR = BASE_DIR / "cache"
REPORTS_DIR = BASE_DIR / "reports"

TOOLS_DIR.mkdir(exist_ok=True)
CACHE_DIR.mkdir(exist_ok=True)
REPORTS_DIR.mkdir(exist_ok=True)
