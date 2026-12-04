import logging
from config import MATCH_THRESHOLD
from core.memory import Memory
from core.intent_engine import IntentEngine
from core.actions import execute
from core.scenarios import run_scenario
from voice.listener import listen_text
from voice.speaker import speak

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

def bootstrap():
    mem = Memory()
    if not mem.commands:
        # дефолтные команды
        mem.add_command("открой youtube", "open_url", {"url": "https://youtube.com"})
        mem.add_command("открой почту", "open_url", {"url": "https://mail.google.com"})
        mem.add_command("сделай громче", "volume_set", {"level": 80})
        mem.add_command("громкость на пятьдесят", "volume_set", {"level": 50})
        mem.add_command("запиши заметку", "note", {"text": "новая заметка"})
        mem.add_command("протокол у нас гости", "__scenario__", {"name": "у нас гости"})
    return mem

def main():
    mem = bootstrap()
    engine = IntentEngine(mem)
    speak("Luxify Voice готов. Скажите команду.")

    while True:
        try:
            phrase = listen_text()
            if not phrase:
                continue
            if phrase.lower() in ("выход", "exit", "quit"):
                speak("До встречи.")
                break

            # 1) сценарий?
            if phrase.lower().startswith("сценарий"):
                name = phrase[len("сценарий"):].strip()
                print(run_scenario(name))
                continue

            # 2) поиск интента
            match = engine.match(phrase)
            if not match:
                speak(f"Не понял '{phrase}'. Сохранить как новую команду?")
                ans = input("Сохранить? (y/n): ").strip().lower()
                if ans == "y":
                    action = input("Действие (open_url/open_app/say/note): ").strip()
                    params = {}
                    if action == "open_url":
                        params["url"] = input("URL: ").strip()
                    elif action == "open_app":
                        params["name"] = input("Имя программы: ").strip()
                    elif action in ("say", "note"):
                        params["text"] = input("Текст: ").strip()
                    mem.add_command(phrase, action, params)
                    speak("Команда сохранена.")
                continue

            cmd_phrase, action, params, score = match
            print(f"→ Совпадение '{cmd_phrase}' (score={score:.2f})")
            result = execute(action, params)
            mem.bump(cmd_phrase)
            speak(result)
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    main()