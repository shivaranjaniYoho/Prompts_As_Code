
from prompt_loader import load_prompt

ticket = "I was charged twice"

prompt = load_prompt(
    "classifier",
    "v2",
    ticket=ticket
)

print("LOADED PROMPT:")
print("--------------------")
print(prompt)
