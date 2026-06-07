# DecoBot — Rule-Based AI Chatbot

**DecodeLabs Industrial Training Kit | Batch 2026 | Project 1**

---

## What is this project?

DecoBot is a rule-based AI chatbot built entirely in Python — no external libraries, no machine learning, no internet connection required. It responds to user input using a dictionary-based lookup system, demonstrating the foundational concepts of control flow, decision-making logic, and basic AI architecture.

This is **Project 1** of the DecodeLabs AI internship programme. Completing it unlocks the remaining projects for the week.

---

## Project structure

```
decobot-project/
│
├── chatbot.py        # Main program — loop, sanitization, logic
├── responses.py      # Knowledge base — all intents and replies
├── README.md         # This file
│
└── .vscode/
    ├── settings.json # Editor settings
    └── launch.json   # Debug configuration
```

---

## How it works

The chatbot follows the **IPO Model** — Input → Process → Output.

```
User types something
        │
        ▼
  [ INPUT ]  raw_input = input("You: ")
        │
        ▼
  [ PROCESS ]  clean_input = raw_input.lower().strip()
        │
        ├── Is it an exit command? ──► print goodbye → break
        │
        └── Look up in RESPONSES dict ──► O(1) lookup
                │
                ├── Match found?  ──► return matched reply
                └── No match?     ──► return FALLBACK message
        │
        ▼
  [ OUTPUT ]  print("Bot:", reply)
        │
        ▼
   ↺ Loop repeats — while True
```

### Key design decisions

| Decision | What was done | Why |
|---|---|---|
| Loop | `while True` with `break` | Keeps bot alive indefinitely until exit |
| Matching | `dict.get(key, fallback)` | O(1) lookup — faster and cleaner than if-elif |
| Sanitization | `.lower().strip()` | Normalizes input so casing and spaces do not matter |
| Separation | Two files — `chatbot.py` + `responses.py` | Logic and data kept separate for easy expansion |
| Exit | Set of exit commands | Handles multiple ways a user might want to quit |

---

## Getting started

### Requirements

- Python 3.8 or newer
- VS Code (recommended) with the Python extension by Microsoft
- No pip installs needed — only Python built-ins are used

### Installation

**Step 1** — Clone or download this project folder to your machine.

**Step 2** — Open the folder in VS Code:
```
File → Open Folder → select decobot-project/
```

**Step 3** — Open the integrated terminal in VS Code:
```
Ctrl + `  (backtick)
```

**Step 4** — Run the chatbot:
```bash
python chatbot.py
```

That is it. No setup, no installs.

---

## Running the chatbot

```
=============================================
   DecoBot — Rule-Based AI Chatbot
   DecodeLabs | Batch 2026 | Project 1
=============================================
   Type 'help' to see what I can do.
   Type 'exit' or 'quit' to stop.

You: hello
Bot: Hi there! I am DecoBot. How can I help you today?

You: tell me a joke
Bot: Why do Python devs wear glasses? Because they cannot C!

You: what is ai
Bot: AI stands for Artificial Intelligence — teaching machines to simulate smart behaviour.

You: exit
Bot: Goodbye! It was great chatting with you. Keep coding!
```

---

## What DecoBot knows

The knowledge base in `responses.py` contains **80+ intents** across 12 categories:

| Category | Example inputs |
|---|---|
| Greetings | hello, hi, good morning, assalam o alaikum |
| Identity | who are you, what is your name, who made you |
| Wellbeing | how are you, are you tired, are you happy |
| Capabilities | what can you do, help, commands |
| Small talk | i am bored, i love python, i am learning python |
| Jokes | tell me a joke, another joke, make me laugh |
| Facts | interesting fact, fun fact, did you know |
| AI & ML | what is ai, what is machine learning, what is llm |
| Python tips | python tips, what is a dictionary, what is a loop |
| DecodeLabs | what is project 1, what is ipo model, next project |
| Motivation | motivate me, i am giving up, i feel stuck |
| Farewells | bye, goodbye, thanks, you are great |

---

## How to add new intents

Open `responses.py` and find the relevant category. Add a new line inside that dictionary:

```python
# Inside the JOKES dictionary in responses.py
JOKES = {
    "tell me a joke":   "Why do Python devs wear glasses? Because they cannot C!",
    "joke":             "What do you call a fake noodle? An impasta!",

    # Add your new intent here:
    "riddle":           "I speak without a mouth and hear without ears. I am an echo. What am I?",
}
```

Save the file. Run `chatbot.py` again. DecoBot now knows the new response. No changes to `chatbot.py` required.

---

## Architecture concepts covered

This project teaches the following AI engineering fundamentals:

**Control flow** — `while True`, `if`, `break`, `continue` — the skeleton of any intelligent loop.

**Input sanitization** — `.lower().strip()` converts messy raw input into a clean, matchable string. This is Phase 1 of the IPO model.

**Hash map / dictionary lookup** — `dict.get(key, default)` retrieves a response in constant time O(1), regardless of how many intents the knowledge base contains. This is the professional alternative to a long `if-elif` ladder.

**Fallback handling** — when no intent matches, a default response is returned instead of crashing. This makes the system robust.

**White-box AI** — every decision this chatbot makes is fully traceable: input → logic → output. No mystery. This is the foundation of AI guardrails used in production systems (NVIDIA NeMo, Llama Guard, etc.).

**Separation of concerns** — logic lives in `chatbot.py`, data lives in `responses.py`. Changing one does not break the other.

**The `if __name__ == "__main__"` guard** — ensures the chatbot loop only starts when the file is run directly, not when it is imported by another module.

---

## File reference

### `chatbot.py`

| Function | Purpose |
|---|---|
| `sanitize(raw_text)` | Converts input to lowercase and strips whitespace |
| `get_reply(clean_input)` | Looks up input in RESPONSES, returns FALLBACK if not found |
| `display_reply(reply)` | Prints the bot's response to the terminal |
| `print_banner()` | Prints the welcome header once at startup |
| `run_chatbot()` | Main loop — ties all functions together |

### `responses.py`

| Export | Type | Purpose |
|---|---|---|
| `RESPONSES` | `dict` | Merged knowledge base — all intents and replies |
| `FALLBACK` | `str` | Default reply for unrecognized inputs |
| `EXIT_COMMANDS` | `set` | Words that trigger the break and shut down the bot |

---

## Extending this project (bonus ideas)

Once the base project is working, try these upgrades:

- **Add partial matching** — use `any(key in clean_input for key in RESPONSES)` to match phrases that contain a keyword rather than requiring an exact match.
- **Add a conversation counter** — track how many turns the conversation has had and print it at exit.
- **Add random responses** — use `import random` and store a list of replies per intent to avoid repetition.
- **Add logging** — write each conversation turn to a `.txt` file using `open()` and `write()`.
- **Add colour** — use ANSI escape codes to colour the bot's responses green and the user prompt white.

These extensions build toward Project 2, which upgrades from exact dictionary matching to semantic vector matching.

---

## Project checklist

Before submitting, verify all of the following:

- [ ] Chatbot runs without errors using `python chatbot.py`
- [ ] Handles greetings — `hello`, `hi`, `hey`
- [ ] Handles exit — `exit`, `quit`
- [ ] Handles unknown input — prints fallback message
- [ ] Knowledge base has 5 or more intents
- [ ] Uses `while True` loop with `break`
- [ ] Uses `dict.get()` for O(1) lookup (not if-elif ladder)
- [ ] Input is sanitized with `.lower().strip()`
- [ ] Code is split across `chatbot.py` and `responses.py`
- [ ] `README.md` is present and filled in

---

## Author

**Intern name:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
**Batch:** 2026  
**Organization:** DecodeLabs  
**Project:** 1 — Rule-Based AI Chatbot  
**Submission date:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

*DecodeLabs — Lucknow, India | decodelabs.tech | decodelabs.tech@gmail.com*