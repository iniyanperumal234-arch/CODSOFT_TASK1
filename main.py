import random

RULES = {
    ("hello", "hi", "hey"): ["Hello! How can I help?", "Hi there!"],
    ("your name", "who are you"): ["I'm CodBot, a simple rule-based chatbot."],
    ("python",): ["Python is a popular programming language used in AI, web development and automation."],
    ("what is ai", "artificial intelligence"): ["AI helps computers perform tasks that normally need human intelligence."],
    ("how are you",): ["I'm doing well. Thanks for asking!"],
    ("thank",): ["You're welcome!"],
    ("help",): ["Ask me about Python, AI, or my name."],
    ("bye", "goodbye", "exit", "quit"): ["Goodbye! Have a great day."]
}

def get_response(message):
    text = message.lower().strip()
    for keywords, answers in RULES.items():
        if any(word in text for word in keywords):
            return random.choice(answers)
    return "Sorry, I don't understand. Type 'help' to see what I can answer."

def main():
    print("=== CODBOT: RULE-BASED CHATBOT ===")
    print("Type 'help' for topics or 'bye' to exit.")
    while True:
        message = input("\nYou: ").strip()
        if not message:
            print("CodBot: Please type something.")
            continue
        print("CodBot:", get_response(message))
        if message.lower() in ("bye", "goodbye", "exit", "quit"):
            break

if __name__ == "__main__":
    main()
