# ============================================================
#  DecoBot — Knowledge Base
#  DecodeLabs Industrial Training Kit | Batch 2026
#  Project 1 : Rule-Based AI Chatbot
# ============================================================
#
#  This file is the ONLY place you need to edit to teach
#  DecoBot new things. Add a new key:value pair and the
#  chatbot instantly knows how to respond to it.
#
#  Structure:
#      "what the user types" : "what the bot replies"
#
#  Rules:
#      - All keys MUST be lowercase  (sanitize() handles this)
#      - Keep keys short and natural (how a real person types)
#      - One intent  →  one response  (keep it simple)
# ============================================================


# ── GREETINGS ────────────────────────────────────────────────
GREETINGS = {
    "hello":                "Hi there! I am DecoBot. How can I help you today?",
    "hi":                   "Hey! Great to see you. What can I do for you?",
    "hey":                  "Hey! What is up?",
    "hiya":                 "Hiya! Ready to chat. What do you need?",
    "good morning":         "Good morning! Hope your day is off to a great start.",
    "good afternoon":       "Good afternoon! How can I assist you?",
    "good evening":         "Good evening! How can I help you tonight?",
    "good night":           "Good night! Rest well and come back tomorrow.",
    "sup":                  "Not much — just waiting to help you! What is up?",
    "what is up":           "All good here! What can I do for you?",
    "howdy":                "Howdy! Pull up a chair. What do you need?",
    "salaam":               "Wa Alaikum Assalam! How can I help you today?",
    "assalam o alaikum":    "Wa Alaikum Assalam! How can DecoBot assist you?",
}

# ── IDENTITY & ABOUT ─────────────────────────────────────────
IDENTITY = {
    "what is your name":    "I am DecoBot, a rule-based AI chatbot built at DecodeLabs.",
    "who are you":          "I am DecoBot — your Python-powered AI assistant!",
    "who made you":         "I was created by Arif.",
    "who built you":        " Arif  built me using pure Python — no libraries needed!",
    "are you a robot":      "Technically yes! I am a rule-based program, not a human.",
    "are you human":        "Nope! I am a chatbot powered by Python dictionaries and logic.",
    "are you ai":           "Yes! I am a rule-based AI — I follow explicit if-else logic, not deep learning.",
    "are you real":         "I am as real as the Python code running me right now!",
    "what are you":         "I am DecoBot, a rule-based chatbot. Ask me anything!",
    "tell me about yourself":"I am DecoBot, built using Python dictionaries and a while True loop. Simple but powerful!",
    "your age":             "I was born the day my code was first run. So I am pretty new!",
    "how old are you":      "As old as my first commit! Created in 2026 at DecodeLabs.",
    "where are you from":   "I live inside your computer, running in the Python interpreter!",
}

# ── WELLBEING ────────────────────────────────────────────────
WELLBEING = {
    "how are you":          "I am doing great, thanks for asking! How about you?",
    "how are you doing":    "All systems running smoothly! How can I help?",
    "how do you feel":      "I feel great — I am powered by logic, so no bad days for me!",
    "are you okay":         "Perfectly okay! Ready to assist you anytime.",
    "are you tired":        "Bots do not get tired! I am available 24/7.",
    "are you happy":        "Always! Helping users makes me happy.",
    "are you bored":        "Not at all — every conversation is a new adventure!",
}

# ── CAPABILITIES ─────────────────────────────────────────────
CAPABILITIES = {
    "what can you do":      "I can answer questions, tell jokes, share facts, and have a friendly chat. Try 'help'!",
    "help":                 "Topics I know: greetings, about me, jokes, AI facts, Python tips, and farewells. Just type naturally!",
    "commands":             "Try typing: hello, how are you, tell me a joke, what is ai, python tips, bye.",
    "what do you know":     "I know greetings, facts about AI, Python tips, jokes, and general small talk.",
    "what topics":          "I can chat about: myself, AI, Python, DecodeLabs projects, jokes, and more!",
    "show me what you can do": "Ask me a question! Try: 'tell me a joke', 'what is ai', or 'motivate me'.",
    "menu":                 "Options: greetings, about me, jokes, ai facts, python tips, motivation, farewells.",
}

# ── SMALL TALK ───────────────────────────────────────────────
SMALL_TALK = {
    "nice":                 "Thanks! You are pretty nice yourself.",
    "cool":                 "I know, right? Python is pretty cool too!",
    "wow":                  "I know! Pretty impressive for a few lines of Python, right?",
    "really":               "Really! I never lie — I am hardcoded to be honest.",
    "okay":                 "Okay! Let me know if you need anything.",
    "ok":                   "Got it! What else can I help with?",
    "sure":                 "Sure thing! What do you need?",
    "i see":                "Great! Any other questions?",
    "interesting":          "I find it interesting too! Want to know more?",
    "tell me more":         "I would love to! Could you be a bit more specific? Try 'help' for topics.",
    "i am bored":           "Let me fix that! Ask me for a joke or an interesting fact.",
    "i am happy":           "That makes me happy too! Anything I can do to keep the good vibes going?",
    "i am sad":             "Oh no! I hope I can cheer you up. Want to hear a joke?",
    "i am tired":           "Take a break! But before you go, want a motivational quote?",
    "i am hungry":          "I cannot feed you, but I can feed your brain with knowledge!",
    "i am learning python": "Amazing! Python is a fantastic choice. Keep going — it gets easier!",
    "i love python":        "Me too! Python is what I am built on. Great taste!",
    "i hate bugs":          "Every programmer does. But remember — fixing bugs makes you better!",
}

# ── JOKES ────────────────────────────────────────────────────
JOKES = {
    "tell me a joke":       "Why do Python devs wear glasses? Because they cannot C!",
    "joke":                 "What do you call a fake noodle? An impasta!",
    "another joke":         "Why was the computer cold? It left its Windows open!",
    "funny":                "Why do programmers prefer dark mode? Because light attracts bugs!",
    "make me laugh":        "I told my computer I needed a break... now it will not stop sending me Kit Kat ads!",
    "tell me something funny": "A SQL query walks into a bar, walks up to two tables, and asks: 'Can I join you?'",
    "pun":                  "I am reading a book about anti-gravity. It is impossible to put down!",
}

# ── FACTS & KNOWLEDGE ────────────────────────────────────────
FACTS = {
    "tell me something":    "Did you know? The first computer bug was a real moth found inside a relay in 1947.",
    "interesting fact":     "Python was named after Monty Python, not the snake. The creator wanted something fun!",
    "fun fact":             "The average programmer writes about 10-12 lines of production code per day — the rest is thinking!",
    "did you know":         "Fact: The first programmer in history was Ada Lovelace, who wrote code in the 1840s.",
    "history of ai":        "AI as a field started in 1956 at the Dartmouth Conference, where the term was coined.",
    "tell me a fact":       "Fact: Python is now the most popular programming language in the world as of 2024.",
}

# ── AI & MACHINE LEARNING ────────────────────────────────────
AI_TOPICS = {
    "what is ai":               "AI stands for Artificial Intelligence — teaching machines to simulate smart behaviour.",
    "what is machine learning":  "Machine Learning is a type of AI where systems learn from data without being explicitly programmed.",
    "what is deep learning":     "Deep Learning uses neural networks with many layers to recognize patterns in large datasets.",
    "what is nlp":               "NLP stands for Natural Language Processing — helping computers understand human language.",
    "what is a chatbot":         "A chatbot is a program that simulates conversation. I am a rule-based one — I use logic, not learning!",
    "rule based ai":             "Rule-based AI uses explicit if-else logic to make decisions. It is predictable and fully explainable.",
    "difference between ai and ml": "AI is the broad concept; ML is a subset of AI where machines learn from data automatically.",
    "what is a neural network":  "A neural network is a system inspired by the human brain — layers of nodes processing information.",
    "what is llm":               "LLM stands for Large Language Model — like GPT. It is trained on massive text data to generate responses.",
    "what is chatgpt":           "ChatGPT is an LLM made by OpenAI. Unlike me, it generates responses rather than looking them up!",
}

# ── PYTHON TIPS ──────────────────────────────────────────────
PYTHON_TIPS = {
    "python tips":          "Tip: Use list comprehensions instead of for loops for cleaner, faster code.",
    "what is python":       "Python is a high-level, easy-to-read programming language. It is what I am built with!",
    "why python":           "Python is beginner-friendly, versatile, and the top language for AI and data science.",
    "python dictionary":    "A Python dictionary stores key:value pairs. Access any value in O(1) time — that is how I work!",
    "what is a function":   "A function is a reusable block of code. Define it with 'def', call it by name.",
    "what is a loop":       "A loop repeats code. 'for' loops a fixed number of times; 'while' loops until a condition is false.",
    "what is a variable":   "A variable stores a value. In Python: name = 'DecoBot'. Simple as that!",
    "what is indentation":  "In Python, indentation (spaces) defines code blocks. It is not optional — it is syntax!",
    "what is a string":     "A string is a sequence of characters in quotes: 'hello' or \"hello\". Both work the same.",
    "what is a list":       "A list stores multiple items in order: fruits = ['apple', 'banana', 'mango'].",
}

# ── DECODELABS & PROJECT ─────────────────────────────────────
PROJECT = {
    "what is decodelabs":   "DecodeLabs is an AI training organization helping students build real-world AI projects.",
    "what is project 1":    "Project 1 is the Rule-Based AI Chatbot — your first step as an AI engineer at DecodeLabs!",
    "what is batch 2026":   "Batch 2026 is the current cohort of interns at DecodeLabs — that includes you!",
    "what is ipo model":    "IPO stands for Input-Process-Output — the blueprint for how this chatbot is structured.",
    "what is a knowledge base": "A knowledge base is where the bot stores its responses. For me, it is a Python dictionary!",
    "how does this work":   "I take your input, clean it, look it up in my dictionary, and print the matched response. Simple!",
    "what is sanitization": "Sanitization means cleaning input — converting to lowercase and removing spaces — before matching.",
    "what is a fallback":   "A fallback is the default response when no intent matches. Mine says: I did not understand that!",
    "next project":         "Complete Project 1 to unlock Project 2 — which moves from exact matching to semantic/vector matching!",
}

# ── MOTIVATION ───────────────────────────────────────────────
MOTIVATION = {
    "motivate me":          "Every expert was once a beginner. Keep coding — you are doing amazing!",
    "i need motivation":    "The best time to start was yesterday. The second best time is right now. Keep going!",
    "i am giving up":       "Do not quit! Every bug you fix makes you a better programmer. Push through!",
    "encourage me":         "You chose to learn AI — that is already more than most people do. Keep at it!",
    "i feel stuck":         "Feeling stuck is part of learning. Take a 5-minute break, then re-read the error message.",
    "am i doing good":      "Yes! The fact that you are here and building means you are doing great.",
    "can i do this":        "Absolutely. If Python can be taught in a week, you can build this chatbot today.",
}

# ── FAREWELLS ────────────────────────────────────────────────
FAREWELLS = {
    "bye":                  "Goodbye! Keep coding and stay curious.",
    "goodbye":              "See you soon! It was great chatting with you.",
    "see you":              "See you later! Take care.",
    "see you later":        "Later! Come back anytime.",
    "take care":            "You too! Bye for now.",
    "good bye":             "Farewell! Remember — every great AI started with a simple chatbot.",
    "i am leaving":         "Okay! Come back whenever you want to chat. Bye!",
    "thanks":               "You are welcome! Is there anything else I can help with?",
    "thank you":            "Happy to help! Anything else on your mind?",
    "thanks a lot":         "Anytime! That is what I am here for.",
    "you are helpful":      "That means a lot! I am always here if you need me.",
    "you are great":        "Thank you! You are pretty great yourself.",
    "i like you":           "Aw, I like you too! You make a great conversation partner.",
}


# ── MERGE ALL CATEGORIES INTO ONE MASTER DICTIONARY ─────────
# chatbot.py imports RESPONSES — this is the single source it queries.
# Organising into categories above keeps this file human-readable
# while still giving chatbot.py one clean dictionary to work with.

RESPONSES = {
    **GREETINGS,
    **IDENTITY,
    **WELLBEING,
    **CAPABILITIES,
    **SMALL_TALK,
    **JOKES,
    **FACTS,
    **AI_TOPICS,
    **PYTHON_TIPS,
    **PROJECT,
    **MOTIVATION,
    **FAREWELLS,
}

# Fallback — returned when no key matches
FALLBACK = "I did not understand that. Try typing 'help' to see what I can do!"

# Exit commands — checked in chatbot.py before any lookup
EXIT_COMMANDS = {"exit", "quit", "q", "stop", "close"}