
from deep_translator import GoogleTranslator

def translate_text(text, target_language="en"):

    try:
        translator = GoogleTranslator(
            source="auto",
            target=target_language
        )

        result = translator.translate(text)

        return result

    except Exception as e:
        print("Translation error:", e)
        return None

