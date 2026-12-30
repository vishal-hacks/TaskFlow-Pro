import os
from pathlib import Path

APP_NAME = "TaskFlow Pro"
APP_VERSION = "1.0.0"

DEVELOPER = "Vishal Rakhonde"
COMPANY = "Auspify Technologies"

PRIORITIES = ["Low", "Medium", "High"]
STATUSES = ["Pending", "Completed"]

DATA_DIR = Path(
    os.getenv("LOCALAPPDATA") or Path.home()
) / "TaskFlow-Pro"

DATA_FILE = DATA_DIR / "tasks.json"