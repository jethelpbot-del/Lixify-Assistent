import os
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DB_PATH = DATA_DIR / "memory.db"
COMMANDS_PATH = DATA_DIR / "commands.json"

# Порог нечёткого сопоставления (0..1)
MATCH_THRESHOLD = 0.72
# Сколько последних использований учитывать для адаптивного приоритета
RECENCY_WINDOW = 20