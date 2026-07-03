from datetime import datetime
import re


# Minimal local implementations so this starter runs without external packages.
def tool(func):
    return func


def calculator(expr: str) -> str:
    """Evaluate a simple math expression like '42 * 17'."""
    # Allow only digits, spaces and basic operators
    if not re.match(r"^[0-9+\-*/(). \t]+$", expr):
        return "Calculator: invalid expression"
    try:
        # safe eval using eval on restricted globals
        result = eval(expr, {"__builtins__": None}, {})
        return str(result)
    except Exception:
        return "Calculator: error"


@tool
def weather(city: str) -> str:
    """Get weather for a city (mocked)."""
    return f"Weather in {city}: Partly cloudy, 33°C"


@tool
def age_calculator(birth_date: str) -> str:
    """Calculate age from YYYY-MM-DD."""
    birth = datetime.strptime(birth_date, "%Y-%m-%d")
    today = datetime.today()
    age = today.year - birth.year
    if (today.month, today.day) < (birth.month, birth.day):
        age -= 1
    return f"Age: {age} years"


class Agent:
    def __init__(self, *, tools=None, system_prompt: str = ""):
        self.tools = {t.__name__: t for t in (tools or [])}
        self.system_prompt = system_prompt

    def __call__(self, prompt: str) -> str:
        p = prompt.lower()
        # Math: only treat as math when there's a number-operator-number pattern
        # but avoid treating ISO dates like YYYY-MM-DD as math.
        if re.search(r"\d{4}-\d{2}-\d{2}", prompt):
            pass
        else:
            if re.search(r"\d+\s*[-+*/]\s*\d+", prompt):
                m = re.search(r"(\d+\s*[-+*/]\s*\d+(?:\s*[-+*/]\s*\d+)*)", prompt)
                if m:
                    expr = m.group(1)
                    res = calculator(expr)
                    return f"{expr.strip()} = {res}"
        # Weather
        if "weather" in p:
            m = re.search(r"in\s+([A-Za-z \-]+)\??", prompt, re.IGNORECASE)
            city = m.group(1).strip() if m else "your city"
            return weather(city)
        # Age
        if "born" in p or "how old" in p:
            m = re.search(r"(\d{4}-\d{2}-\d{2})", prompt)
            if m:
                return age_calculator(m.group(1))
        return "I'm not sure how to help with that."


agent = Agent(tools=[calculator, weather, age_calculator], system_prompt="You are a helpful assistant.")


print("🧮 Math Test")
print(agent("What is 42 * 17?"))

print("\n🌤 Weather Test")
print(agent("What's the weather in Chennai?"))

print("\n🎂 Age Test")
print(agent("How old is someone born on 2000-05-15?"))

print("\n✅ Challenge 2 complete!")