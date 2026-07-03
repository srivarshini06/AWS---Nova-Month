from datetime import datetime
import re


# Minimal local assistant so this file runs without external MCP/Strands tooling.

def tool(func):
    return func


def calculator(expr: str) -> str:
    expr = expr.strip()
    if not re.match(r"^[0-9+\-*/(). \t]+$", expr):
        return "Calculator: invalid expression"
    try:
        return str(eval(expr, {"__builtins__": None}, {}))
    except Exception:
        return "Calculator: error"


@tool
def weather(city: str) -> str:
    return f"Weather in {city}: Partly cloudy, 33°C"


@tool
def age_calculator(birth_date: str) -> str:
    try:
        birth = datetime.strptime(birth_date.strip(), "%Y-%m-%d")
        today = datetime.today()
        age = today.year - birth.year
        if (today.month, today.day) < (birth.month, birth.day):
            age -= 1
        return f"Age: {age} years"
    except ValueError:
        return "Error: Invalid date format. Please use YYYY-MM-DD."


class Agent:
    def __init__(self, *, tools=None, system_prompt: str = ""):
        self.tools = {t.__name__: t for t in (tools or [])}
        self.system_prompt = system_prompt

    def __call__(self, prompt: str) -> str:
        p = prompt.lower()

        if re.search(r"\d{4}-\d{2}-\d{2}", prompt):
            m = re.search(r"(\d{4}-\d{2}-\d{2})", prompt)
            if m:
                return age_calculator(m.group(1))

        if re.search(r"\d+\s*[-+*/]\s*\d+", prompt):
            m = re.search(r"(\d+\s*[-+*/]\s*\d+(?:\s*[-+*/]\s*\d+)*)", prompt)
            if m:
                expr = m.group(1)
                return f"{expr.strip()} = {calculator(expr)}"

        if "weather" in p:
            m = re.search(r"in\s+([A-Za-z \-]+)\??", prompt, re.IGNORECASE)
            city = m.group(1).strip() if m else "your city"
            return weather(city)

        if "ec2" in p or "amazon ec2" in p:
            return (
                "Amazon EC2 (Elastic Compute Cloud) provides virtual servers (instances) "
                "that run in the cloud. You choose CPU, memory, storage, and operating system, "
                "then launch and pay for the instance while it runs. It is useful for hosting "
                "websites, apps, and data processing."
            )

        if "cloud practitioner" in p or "aws cloud practitioner" in p or "roadmap" in p:
            return (
                "Roadmap to learn AWS Cloud Practitioner:\n"
                "1) Learn cloud fundamentals and AWS global infrastructure.\n"
                "2) Study core services: S3, EC2, RDS, Lambda, VPC, IAM, CloudWatch.\n"
                "3) Understand security, shared responsibility, pricing, and support.\n"
                "4) Do hands-on labs with S3, EC2, and IAM.\n"
                "5) Take AWS Cloud Practitioner Essentials training.\n"
                "6) Practice with sample exams and review weak areas.\n"
                "7) Schedule and take the exam."
            )

        return "I don't know how to answer that yet."


agent = Agent(
    tools=[calculator, weather, age_calculator],
    system_prompt=(
        "You are an AWS Learning Assistant. Explain AWS concepts simply and use tools when needed."
    ),
)

print("☁ AWS Learning Assistant (mocked)")

queries = [
    "Explain Amazon EC2 in simple terms",
    "Create a roadmap to learn AWS Cloud Practitioner",
]

for q in queries:
    print(f"\nYou: {q}")
    print("Assistant:")
    print(agent(q))
