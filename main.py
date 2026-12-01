
"""
GLOBAL FINDS HUB AI
Initial Multilingual AI Prototype
"""

class GlobalFindsAI:

    def __init__(self):
        self.name = "Global Finds Hub AI"
        self.version = "0.1.0"
        self.supported_languages = [
            "English",
            "Sesotho",
            "French",
            "Spanish",
            "Portuguese",
            "Chinese"
        ]

    def welcome(self):
        return (
            f"Welcome to {self.name}!\n"
            "Building Intelligence. Connecting the World."
        )

    def respond(self, message):
        message = message.strip()

        if not message:
            return "Please enter a message."

        return (
            "Global Finds Hub AI received your message: "
            + message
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

        print("AI:", ai.respond(user_input))
