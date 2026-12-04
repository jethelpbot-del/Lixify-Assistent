import sqlite3
import json
from datetime import datetime
from config import DB_PATH, COMMANDS_PATH

class Memory:
    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH)
        self._init_db()
        self.commands = self._load_commands()

    def _init_db(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS usage (
                phrase TEXT PRIMARY KEY,
                count INTEGER DEFAULT 0,
                last_used TEXT
            )
        """)
        self.conn.commit()

    def _load_commands(self):
        if COMMANDS_PATH.exists():
            return json.loads(COMMANDS_PATH.read_text(encoding="utf-8"))
        return {}

    def save_commands(self):
        COMMANDS_PATH.write_text(
            json.dumps(self.commands, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def bump(self, phrase: str):
        self.conn.execute("""
            INSERT INTO usage(phrase, count, last_used) VALUES(?, 1, ?)
            ON CONFLICT(phrase) DO UPDATE SET
                count = count + 1,
                last_used = excluded.last_used
        """, (phrase, datetime.utcnow().isoformat()))
        self.conn.commit()

    def get_count(self, phrase: str) -> int:
        row = self.conn.execute(
            "SELECT count FROM usage WHERE phrase = ?", (phrase,)
        ).fetchone()
        return row[0] if row else 0

    def add_command(self, phrase: str, action: str, params: dict):
        self.commands[phrase] = {"action": action, "params": params}
        self.save_commands()

    def all_phrases(self):
        return list(self.commands.keys())