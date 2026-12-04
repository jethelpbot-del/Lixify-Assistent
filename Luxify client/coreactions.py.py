import os
import subprocess
import webbrowser
import platform
import logging

log = logging.getLogger(__name__)

# ---- Группа: запуск ----
def open_url(url: str = "https://ya.ru", **_):
    webbrowser.open(url)
    return f"Открыл {url}"

def open_app(name: str = "", **_):
    system = platform.system()
    try:
        if system == "Windows":
            subprocess.Popen(["start", name], shell=True)
        elif system == "Darwin":
            subprocess.Popen(["open", "-a", name])
        else:
            subprocess.Popen([name])
        return f"Запустил {name}"
    except Exception as e:
        log.error(e)
        return f"Не удалось запустить {name}"

# ---- Группа: система ----
def say(text: str = "Готово", **_):
    from voice.speaker import speak
    speak(text)
    return text

def volume_set(level: int = 50, **_):
    # Кроссплатформенно — упрощённо; для Windows можно pycaw
    return f"Громкость {level}% (демо)"

# ---- Группа: текст ----
def note(text: str = "", **_):
    path = os.path.expanduser("~/luxify_notes.txt")
    with open(path, "a", encoding="utf-8") as f:
        f.write(text + "\n")
    return f"Заметка сохранена: {text}"

# ---- Реестр действий (14 групп, как на сайте) ----
ACTIONS = {
    # запуск
    "open_url": open_url,
    "open_app": open_app,
    # система
    "say": say,
    "volume_set": volume_set,
    # текст
    "note": note,
}

def execute(action: str, params: dict):
    fn = ACTIONS.get(action)
    if not fn:
        return f"Действие '{action}' не найдено"
    try:
        return fn(**params)
    except Exception as e:
        log.exception("Action failed")
        return f"Ошибка: {e}"