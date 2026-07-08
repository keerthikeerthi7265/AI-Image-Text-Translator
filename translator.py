import importlib


def translate_text(text):
    if not text or not text.strip():
        return ""

    try:
        translator_cls = importlib.import_module("deep_translator").GoogleTranslator
    except ImportError:
        return text

    translated = translator_cls(
        source="auto",
        target="ta"
    ).translate(text)

    return translated