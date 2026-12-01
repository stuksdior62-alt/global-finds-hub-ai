
"""
GLOBAL FINDS HUB AI
Integrated Multilingual AI Prototype
Version: 0.2.0
"""

from language_engine import LanguageEngine


class GlobalFindsAI:

    def __init__(self):
        self.name = "Global Finds Hub AI"
        self.version = "0.2.0"
        self.language_engine = LanguageEngine()

    def welcome(self):
        return (
            f"Welcome to {self.name}!\n"
            "Building Intelligence. Connecting the World."
        )

    def respond(self, message):
        if not message.strip():
            return "Please enter a message."

        analysis = self.language_engine.process(message)

        return (
            f"Message received: {analysis['original_text']}\n"
            f"Detected language: {analysis['language_name']}\n"
            f"Language code: {analysis['detected_language']}\n"
            "Status: Successfully processed"
        )


if __name__ == "__main__":

    ai = GlobalFindsAI()

    print(ai.welcome())
    print("Version:", ai.version)

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Thank you for using Global Finds Hub AI.")
            break

        print("\nAI:", ai.respond(user_input))

