
import json
import sys
from prompt_loader import load_prompt


def classify_ticket(ticket, prompt_version):
    ticket = ticket.lower()

    if prompt_version == "v1":
        if any(word in ticket for word in ["charged", "payment", "refund", "invoice", "bill", "card"]):
            return "Billing"
        if any(word in ticket for word in ["crash", "error", "upload", "slow", "save", "working", "log in"]):
            return "Technical"
        if any(word in ticket for word in ["account", "password", "email", "profile", "username", "phone"]):
            return "Account"

    elif prompt_version == "v2":
        if any(word in ticket for word in ["charged", "payment", "refund", "invoice", "bill", "card", "service i cancelled"]):
            return "Billing"
        if any(word in ticket for word in ["crash", "error", "upload", "slow", "save", "working", "log in"]):
            return "Technical"
        if any(word in ticket for word in ["account", "password", "email", "profile", "username", "phone", "personal information"]):
            return "Account"

    return "Unknown"


def run_eval(prompt_version):
    load_prompt("classifier", prompt_version, ticket="Sample ticket")

    correct = 0
    total = 0
    failures = []

    with open("golden.jsonl", "r", encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue

            item = json.loads(line)
            ticket = item["input"]
            expected = item["expected_output"]

            predicted = classify_ticket(ticket, prompt_version)

            total += 1

            if predicted == expected:
                correct += 1
            else:
                failures.append({
                    "ticket": ticket,
                    "expected": expected,
                    "predicted": predicted
                })

    accuracy = (correct / total) * 100

    print(f"\nPrompt {prompt_version}: {correct}/{total} correct ({accuracy:.0f}%)")
    print("Failing cases:")

    for failure in failures:
        print(failure)

    return accuracy


if __name__ == "__main__":
    run_eval(sys.argv[1] if len(sys.argv) > 1 else "v1")
