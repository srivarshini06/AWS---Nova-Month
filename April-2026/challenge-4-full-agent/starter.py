from datetime import datetime
import os

# Bypass tool consent for automated execution
os.environ["BYPASS_TOOL_CONSENT"] = "true"

from strands import Agent, tool
from strands_tools import calculator

MODEL = "us.amazon.nova-pro-v1:0"


@tool
def weather(city: str) -> str:
    """Get the current weather for a specific city.

    Args:
        city: The name of the city (e.g., 'London', 'Tokyo').
    """
    return f"The weather in {city} is sunny, 32°C."


@tool
def age_calculator(birth_date: str) -> str:
    """Calculate age based on a birth date string.

    Args:
        birth_date: The birth date formatted strictly as YYYY-MM-DD.
    """
    try:
        birth = datetime.strptime(birth_date.strip(), "%Y-%m-%d")
        today = datetime.today()
        age = today.year - birth.year
        if (today.month, today.day) < (birth.month, birth.day):
            age -= 1
        return f"Age: {age} years"
    except ValueError:
        return (
            "Error: Invalid date format. Please provide the date as YYYY-MM-DD."
        )


# Initialise the tool-enabled agent
agent = Agent(
    model=MODEL,
    tools=[calculator, weather, age_calculator],
    system_prompt=(
        "You are a helpful assistant. You have access to tools. When using the"
        " age_calculator, you MUST convert any date mentioned by the user into"
        " YYYY-MM-DD format before passing it to the tool."
    ),
)

print("🤖 Full Agent Ready!")
print("Type 'quit' to exit.\n")

while True:
    user_input = input("You: ").strip()

    if user_input.lower() == "quit":
        break

    if not user_input:
        continue

    print("\nAgent:")
    print(agent(user_input))

print("\n✅ Challenge 4 complete!")
