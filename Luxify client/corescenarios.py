from core.actions import execute

SCENARIOS = {
    "утро": [
        ("open_url", {"url": "https://mail.google.com"}),
        ("say", {"text": "Доброе утро. Почта открыта."}),
    ],
    "работа": [
        ("open_app", {"name": "code"}),
        ("note", {"text": "Старт рабочего дня"}),
    ],
    "у нас гости": [
        ("volume_set", {"level": 0}),
        ("say", {"text": "Протокол у нас гости выполнен"}),
    ],
}

def run_scenario(name: str):
    steps = SCENARIOS.get(name.lower())
    if not steps:
        return f"Сценарий '{name}' не найден"
    results = []
    for action, params in steps:
        results.append(execute(action, params))
    return " | ".join(results)