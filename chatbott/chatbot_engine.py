import re

# ──────────────────────────────────────────────
#  Rule definitions
#  Each rule is (compiled_regex, response_or_callable)
# ──────────────────────────────────────────────

RULES = [
    # Greetings
    (re.compile(r'\b(hi|hello|hey|howdy|greetings|sup|what\'?s up)\b', re.I),
     "Hey there! 👋 I'm RuleBot. How can I help you today?"),

    # How are you
    (re.compile(r'\b(how are you|how do you do|how\'?s it going|you ok)\b', re.I),
     "I'm just a bunch of if-else rules, but I'm doing great! 😄 What about you?"),

    # Name
    (re.compile(r'\b(what is your name|who are you|your name)\b', re.I),
     "I'm RuleBot 🤖 — a simple rule-based chatbot built with Python & Flask!"),

    # Help
    (re.compile(r'\b(help|assist|support|what can you do)\b', re.I),
     "I can answer questions about: greetings, my name, the time, jokes, math, and more! Just ask 😊"),

    # Time / Date
    (re.compile(r'\b(time|date|today|what day)\b', re.I),
     lambda _: __import__('datetime').datetime.now().strftime("🕐 It's %I:%M %p on %A, %B %d, %Y")),

    # Joke
    (re.compile(r'\b(joke|funny|laugh|humor)\b', re.I),
     "Why do programmers prefer dark mode? Because light attracts bugs! 🐛😂"),

    # Math — simple addition / subtraction / multiplication / division
    (re.compile(r'(\d+)\s*(\+|\-|\*|\/|x)\s*(\d+)', re.I),
     None),   # handled separately

    # Weather
    (re.compile(r'\b(weather|temperature|forecast|rain|sunny)\b', re.I),
     "I can't check live weather, but I hope it's sunny wherever you are! ☀️"),

    # Age
    (re.compile(r'\b(how old are you|your age|age)\b', re.I),
     "I was born the moment someone typed `python app.py` 😄 — pretty young!"),

    # Creator / made by
    (re.compile(r'\b(who made you|creator|built you|created you)\b', re.I),
     "I was built by a developer learning AI & chatbots! 💻"),

    # Thanks
    (re.compile(r'\b(thanks|thank you|thx|ty|appreciate)\b', re.I),
     "You're welcome! 🙌 Happy to help anytime."),

    # Bye
    (re.compile(r'\b(bye|goodbye|see you|exit|quit|later)\b', re.I),
     "Goodbye! 👋 Have a wonderful day!"),

    # Sad / not ok
    (re.compile(r'\b(sad|depressed|unhappy|bad|terrible|awful)\b', re.I),
     "I'm sorry to hear that 😟. Remember: every storm runs out of rain. You've got this! 💪"),

    # Happy
    (re.compile(r'\b(happy|great|awesome|fantastic|wonderful|good)\b', re.I),
     "That's amazing to hear! 😄 Keep spreading those good vibes! ✨"),

    # What is AI
    (re.compile(r'\b(what is ai|artificial intelligence|machine learning)\b', re.I),
     "AI (Artificial Intelligence) is the simulation of human intelligence by machines. I'm a tiny, rule-based example of it! 🤖"),

    # Python
    (re.compile(r'\bpython\b', re.I),
     "Python 🐍 is a fantastic programming language — clean, readable, and great for AI & web development!"),

    # Love / like
    (re.compile(r'\b(i love you|i like you|you\'?re great)\b', re.I),
     "Aww, that's sweet! 🥰 I like you too!"),
]

# ──────────────────────────────────────────────
#  Math handler
# ──────────────────────────────────────────────

def _handle_math(text):
    match = re.search(r'(\d+(?:\.\d+)?)\s*(\+|\-|\*|x|\/)\s*(\d+(?:\.\d+)?)', text, re.I)
    if not match:
        return None
    a, op, b = float(match.group(1)), match.group(2), float(match.group(3))
    op = op.lower()
    if op == '+':
        result = a + b
    elif op == '-':
        result = a - b
    elif op in ('*', 'x'):
        result = a * b
    elif op == '/':
        if b == 0:
            return "⚠️ Division by zero is undefined!"
        result = a / b
    else:
        return None
    # Remove trailing .0 for whole numbers
    result = int(result) if result == int(result) else round(result, 4)
    return "🧮 The answer is **{}**".format(result)


# ──────────────────────────────────────────────
#  Main get_response function
# ──────────────────────────────────────────────

def get_response(user_input):
    text = user_input.strip()

    if not text:
        return "Please type something so I can help! 😊"

    for pattern, response in RULES:
        if pattern.search(text):
            # Math rule (response is None)
            if response is None:
                math_result = _handle_math(text)
                if math_result:
                    return math_result
                continue
            # Callable rule (e.g. datetime)
            if callable(response):
                return response(text)
            # Normal string response
            return response

    # Default fallback
    return (
        "🤔 Hmm, I'm not sure how to respond to that. "
        "Try asking me about: greetings, time, jokes, math, Python, or AI!"
    )