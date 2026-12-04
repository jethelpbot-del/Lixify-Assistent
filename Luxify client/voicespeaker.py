import logging
log = logging.getLogger(__name__)

try:
    import pyttsx3
    _engine = pyttsx3.init()
except Exception:
    _engine = None
    log.warning("pyttsx3 недоступен — только текст")

def speak(text: str):
    print(f"🔊 Luxify: {text}")
    if _engine:
        try:
            _engine.say(text)
            _engine.runAndWait()
        except Exception as e:
            log.error(e)