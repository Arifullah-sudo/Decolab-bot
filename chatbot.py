# ============================================================
#  DecoBot — Rule-Based AI Chatbot
#  DecodeLabs Industrial Training Kit | Batch 2026
#  Project 1 : Rule-Based AI Chatbot
# ============================================================
#
#  Architecture  : IPO Model  (Input → Process → Output)
#  Pattern       : Dictionary-based O(1) lookup (not if-elif ladder)
#  Key concepts  : while True loop, sanitization, fallback, break
#
# ============================================================


# ── KNOWLEDGE BASE ───────────────────────────────────────────
# Store all chatbot responses as a dictionary (hash map).
# Key   = what the user types (lowercase, stripped)
# Value = what the bot replies
#
# O(1) lookup: regardless of how many intents you add,
# retrieval time stays constant. Far better than an if-elif ladder.

RESPONSES = {
    # Greetings
    "hello":               "Hi there! I am DecoBot. How can I help you today?",
    "hi":                  "Hey! Great to see you. What can I do for you?",
    "hey":                 "Hey hey! What is up?",
    "good morning":        "Good morning! Hope your day is off to a great start.",
    "good evening":        "Good evening! How can I assist you tonight?",

    # Identity
    "what is your name":   "I am DecoBot, a rule-based AI chatbot built at DecodeLabs.",
    "who are you":         "I am DecoBot — your friendly AI assistant made with pure Python!",
    "who made you":        "I was created by an intern at DecodeLabs as Project 1.",
    "are you a robot":     "Technically yes — I am a rule-based program, not a human.",
    "are you human":       "Nope! I am a chatbot powered by Python dictionaries and logic.",

    # Wellbeing
    "how are you":         "I am doing great, thanks for asking! How about you?",
    "how are you doing":   "All systems running smoothly! How can I help?",
    "what is up":          "Not much, just waiting to chat with you! What do you need?",

    # Capabilities
    "what can you do":     "I can answer questions, tell jokes, and have a simple chat. Try saying 'help'!",
    "help":                "Available topics: greetings, my name, jokes, time, date, and more. Just type naturally!",
    "what do you know":    "I know greetings, basic facts about myself, some jokes, and general small talk.",
    "commands":            "Try: hello, how are you, tell me a joke, what is your name, bye.",

    # Small talk
    "tell me a joke":      "Why do Python devs wear glasses? Because they cannot C!",
    "another joke":        "What do you call a fake noodle? An impasta!",
    "tell me something":   "Did you know? The first computer bug was an actual bug — a moth found in a relay in 1947.",
    "interesting fact":    "Python was named after Monty Python, not the snake!",
    "motivate me":         "Every expert was once a beginner. Keep coding — you are doing amazing!",

    # Project related
    "what is decodelabs":  "DecodeLabs is an AI training organization helping students build real-world projects.",
    "what is project 1":   "Project 1 is the Rule-Based AI Chatbot — the foundation of your AI engineering journey!",
    "what is ai":          "AI stands for Artificial Intelligence — teaching machines to simulate smart behaviour.",

    # Farewells
    "bye":                 "Goodbye! Keep coding and stay curious.",
    "goodbye":             "See you soon! It was great chatting with you.",
    "see you":             "See you later! Take care.",
    "take care":           "You too! Bye for now.",
    "thanks":              "You are welcome! Is there anything else I can help with?",
    "thank you":           "Happy to help! Anything else on your mind?",
}

# Fallback response — shown when no intent matches
FALLBACK = "I did not understand that. Try typing 'help' to see what I can do!"

# Exit commands — any of these will cleanly shut down the chatbot
EXIT_COMMANDS = {"exit", "quit", "q", "stop", "close"}


# ── PHASE 1 : INPUT & SANITIZATION ──────────────────────────
def sanitize(raw_text):
    """
    Clean raw user input before matching.

    Steps:
        1. .lower()  — converts to lowercase  ("HELLO" → "hello")
        2. .strip()  — removes leading/trailing whitespace ("hello  " → "hello")

    This ensures "HeLLo", "hello", "  HELLO  " all match the same key.
    """
    return raw_text.lower().strip()


# ── PHASE 2 : PROCESS — INTENT MATCHING ─────────────────────
def get_reply(clean_input):
    """
    Look up the user's intent in the knowledge base.

    Uses dict.get(key, default) — a single atomic operation that:
        - Returns the matching value if the key exists   → O(1)
        - Returns FALLBACK if the key does not exist     → no crash

    This is the professional alternative to a long if-elif ladder.
    """
    return RESPONSES.get(clean_input, FALLBACK)


# ── PHASE 3 : OUTPUT — DISPLAY ──────────────────────────────
def display_reply(reply):
    """Print the bot's response to the terminal."""
    print(f"Bot: {reply}\n")


# ── WELCOME BANNER ───────────────────────────────────────────
def print_banner():
    """Print the startup banner — runs once before the loop."""
    print("\n" + "=" * 45)
    print("   DecoBot — Rule-Based AI Chatbot")
    print("   DecodeLabs | Batch 2026 | Project 1")
    print("=" * 45)
    print("   Type 'help' to see what I can do.")
    print("   Type 'exit' or 'quit' to stop.\n")


# ── MAIN LOOP — THE HEARTBEAT ────────────────────────────────
def run_chatbot():
    """
    Core chatbot loop — runs indefinitely until an exit command.

    Structure follows the IPO Model:
        INPUT  → input()   captures raw user text
        PROCESS → sanitize() + get_reply()  matches intent
        OUTPUT → display_reply()  prints the response

    The while True loop keeps the bot alive across unlimited turns.
    The break statement is the only exit point — triggered by EXIT_COMMANDS.
    """
    print_banner()

    while True:

        # ── INPUT ────────────────────────────────────────────
        try:
            raw_input = input("You: ")
        except (KeyboardInterrupt, EOFError):
            # Handles Ctrl+C or Ctrl+D gracefully
            print("\nBot: Goodbye! (interrupted)")
            break

        # ── SANITIZE ─────────────────────────────────────────
        clean_input = sanitize(raw_input)

        # Skip completely empty input (user just pressed Enter)
        if not clean_input:
            print("Bot: Please type something!\n")
            continue

        # ── EXIT CHECK ───────────────────────────────────────
        if clean_input in EXIT_COMMANDS:
            print("Bot: Goodbye! It was great chatting with you. Keep coding!")
            break

        # ── PROCESS + OUTPUT ─────────────────────────────────
        reply = get_reply(clean_input)
        display_reply(reply)


# ── ENTRY POINT ──────────────────────────────────────────────
# This guard ensures run_chatbot() only executes when you run
# this file directly (python chatbot.py).
# If another file imports chatbot.py, the loop will NOT auto-start.

if __name__ == "__main__":
    run_chatbot()