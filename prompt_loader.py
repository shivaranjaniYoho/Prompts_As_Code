
from pathlib import Path

PROMPT_FOLDER = Path(__file__).parent / "prompts"


def load_prompt(name, version, **variables):
    file_path = PROMPT_FOLDER / f"{name}_{version}.txt"

    with open(file_path, "r", encoding="utf-8") as file:
        prompt = file.read()

    return prompt.format(**variables)
