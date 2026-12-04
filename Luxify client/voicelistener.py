import logging
log = logging.getLogger(__name__)

try:
    import speech_recognition as sr
    _rec = sr.Recognizer()
except Exception:
    _rec = None
    log.warning("speech_recognition недоступен")

def listen_text() -> str | None:
    """Ввод с микрофона (если есть), иначе — с клавиатуры."""
    if _rec:
        try:
            with sr.Microphone() as source:
                print("🎤 Слушаю…")
                audio = _rec.listen(source, timeout=5, phrase_time_limit=5)
            try:
                # офлайн-распознавание через Vosk (если установлен)
                return _rec.recognize_vosk(audio)
            except Exception:
                return _rec.recognize_google(audio, language="ru-RU")
        except Exception as e:
            log.debug(f"Mic fail: {e}")
    return input("⌨️  Введите команду: ").strip()