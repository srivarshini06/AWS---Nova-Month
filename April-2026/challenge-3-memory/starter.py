import json
import os
from strands import Agent

MODEL = "us.amazon.nova-pro-v1:0"
MEMORY_FILE = "memory.json"

def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return {"name": "", "food": ""}

def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)

# Initialise memory
memory = load_memory()

# Define a system prompt that injects the current memory state
def get_system_prompt(mem):
    base_prompt = "You are a helpful assistant."
    if mem["name"] or mem["food"]:
        base_prompt += f" Known info about user: Name is {mem['name'] or 'Unknown'}, loves {mem['food'] or 'Unknown'}."
    return base_prompt

# Initialise the agent
agent = Agent(
    model=MODEL,
    system_prompt=get_system_prompt(memory)
)

print(" 🧠 Memory Agent Ready!")
print("Type 'quit' to exit.\n")

while True:
    user_input = input("You: ").strip()
    
    if user_input.lower() == "quit":
        break
        
    if not user_input:
        continue

    # Capture name
    if "my name is" in user_input.lower():
        memory["name"] = user_input.lower().split("my name is")[-1].strip().title()
        save_memory(memory)
        agent.system_prompt = get_system_prompt(memory)  # Update agent context
        print("Agent: Name remembered.")
        continue

    # Capture food preference
    if "i love" in user_input.lower():
        memory["food"] = user_input.lower().split("i love")[-1].strip()
        save_memory(memory)
        agent.system_prompt = get_system_prompt(memory)  # Update agent context
        print("Agent: Preference remembered.")
        continue

    # Debug check for stored data
    if "what do you know about me" in user_input.lower():
        print(f"Agent (Local Memory): {memory}")
        continue

    # Generate response using the agent
    response = agent(user_input)
    print(f"Agent: {response}")

print("\n ✅ Challenge 3 complete!")
