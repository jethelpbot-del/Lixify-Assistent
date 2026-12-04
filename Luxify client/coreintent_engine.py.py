import difflib
import re
from config import MATCH_THRESHOLD
from core.memory import Memory

def normalize(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", "", text)
    # простая нормализация синонимов
    synonyms = {
        "запусти": "открой",
        "включи": "открой",
        "ютуб": "youtube",
        "браузер": "browser",
    }
    for k, v in synonyms.items():
        text = text.replace(k, v)
    return text

class IntentEngine:
    def __init__(self, memory: Memory):
        self.memory = memory

    def match(self, phrase: str):
        """Возвращает (команда, действие, параметры, score) или None."""
        norm = normalize(phrase)
        candidates = []

        for cmd_phrase, payload in self.memory.commands.items():
            ratio = difflib.SequenceMatcher(
                None, norm, normalize(cmd_phrase)
            ).ratio()
            # адаптивный приоритет: частые команды получают бонус
            count = self.memory.get_count(cmd_phrase)
            bonus = min(count * 0.01, 0.1)
            candidates.append((ratio + bonus, cmd_phrase, payload))

        if not candidates:
            return None

        candidates.sort(reverse=True, key=lambda x: x[0])
        score, cmd_phrase, payload = candidates[0]

        if score < MATCH_THRESHOLD:
            return None
        return cmd_phrase, payload["action"], payload.get("params", {}), score