
"""
GLOBAL FINDS HUB AI
Multilingual Language Engine
Version: 0.2.0
"""

import re


class LanguageEngine:

    def __init__(self):
        self.languages = {
            "en": "English",
            "st": "Sesotho",
            "fr": "French",
            "es": "Spanish",
            "pt": "Portuguese",
            "zh": "Chinese"
        }

    def supported_languages(self):
        return self.languages

    def identify_language(self, text):
        if not text or not text.strip():
            return "unknown"

        text = text.lower()

        sesotho_words = [
            "lumela", "kea", "leboha",
            "joang", "ntle", "khotsong"
        ]

        if any(word in text.split() for word in sesotho_words):
            return "st"

        if re.search(r"[你好世界]", text):
            return "zh"

        return "en"

    def process(self, text):
        language = self.identify_language(text)

        return {
            "original_text": text,
            "detected_language": language,
            "language_name": self.languages.get(
                language, "Unknown"
            ),
            "status": "processed"
        }


if __name__ == "__main__":
    engine = LanguageEngine()

    print("GLOBAL FINDS HUB AI - LANGUAGE ENGINE")
    print("Supported languages:", engine.supported_languages())

    while True:
        message = input("\nEnter text (or exit): ")

        if message.lower() == "exit":
            break

        print(engine.process(message))
