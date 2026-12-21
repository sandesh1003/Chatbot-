"""A simple rule-based chatbot using regular-expression pattern matching."""
import random
import re
from datetime import datetime

BOT_NAME = "RuleBot"

# Each rule is (intent, pattern, possible responses). The first match wins,
# so specific intents come before general ones such as greetings.
RULES = [
    ("goodbye", r"\b(bye|goodbye|exit|quit|see (you|ya))\b",
     ["Goodbye! Have a great day.", "See you later!"]),
    ("set_name", r"\b(?:my name is|call me)\s+([a-z]+)",
     ["Nice to meet you, {name}!"]),
    ("get_name", r"\bwhat(?: is|'s) my name\b", []),
    ("bot_name", r"\b(your name|who are you)\b",
     [f"I'm {BOT_NAME}, a rule-based chatbot."]),
    ("how_are_you", r"\bhow are (you|u)\b",
     ["I'm doing well, thanks! How are you?"]),
    ("time", r"\btime\b", []),
    ("date", r"\b(date|today|what day)\b", []),
    ("help", r"\b(help|what can you do)\b",
     ["I can greet you, remember your name, tell the time or date, "
      "and tell jokes. Type 'bye' to exit."]),
    ("joke", r"\bjokes?\b",
     ["Why do programmers prefer dark mode? Because light attracts bugs.",
      "Why did the developer go broke? He used up all his cache."]),
    ("thanks", r"\b(thanks|thank you)\b",
     ["You're welcome!", "Happy to help."]),
    ("greeting", r"\b(hi|hello|hey|good (morning|afternoon|evening))\b",
     ["Hello! How can I help you?", "Hi there!"]),
]

FALLBACKS = [
    "Sorry, I don't understand that yet. Type 'help' to see what I can do.",
    "Could you rephrase that?",
]


def normalize(text):
    """Lowercase, unify apostrophes and collapse extra spaces."""
    return " ".join(text.lower().replace("’", "'").split())


def get_response(text, memory):
    """Return (reply, intent). `memory` keeps context between turns."""
    cleaned = normalize(text)
    if not cleaned:
        return "Please type something.", "empty"

    for intent, pattern, responses in RULES:
        match = re.search(pattern, cleaned)
        if not match:
            continue

        if intent == "set_name":
            memory["name"] = match.group(1).title()
            return random.choice(responses).format(name=memory["name"]), intent
        if intent == "get_name":
            if "name" in memory:
                return f"Your name is {memory['name']}.", intent
            return "You haven't told me your name yet.", intent
        if intent == "time":
            return f"It's {datetime.now():%I:%M %p}.", intent
        if intent == "date":
            return f"Today is {datetime.now():%A, %d %B %Y}.", intent
        return random.choice(responses), intent

    return random.choice(FALLBACKS), "unknown"


def main():
    memory = {}
    print(f"{BOT_NAME}: Hi! Type 'help' for options or 'bye' to exit.")
    while True:
        try:
            user_input = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print(f"\n{BOT_NAME}: Goodbye!")
            break
        reply, intent = get_response(user_input, memory)
        print(f"{BOT_NAME}: {reply}")
        if intent == "goodbye":
            break


if __name__ == "__main__":
    main()
