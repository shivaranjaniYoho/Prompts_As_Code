
from run_eval import run_eval

print("\n========== PROMPT COMPARISON ==========")

v1_accuracy = run_eval("v1")
v2_accuracy = run_eval("v2")

print("\n========== FINAL COMPARISON ==========")
print(f"Prompt v1 Accuracy: {v1_accuracy:.0f}%")
print(f"Prompt v2 Accuracy: {v2_accuracy:.0f}%")

if v2_accuracy > v1_accuracy:
    print("Result: Prompt v2 performs better.")
elif v2_accuracy < v1_accuracy:
    print("Result: Prompt v1 performs better.")
else:
    print("Result: Both prompts perform equally.")
