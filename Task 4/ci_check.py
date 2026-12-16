
from run_eval import run_eval

MINIMUM_ACCURACY = 85

print("\n========== CI PROMPT QUALITY CHECK ==========")

accuracy = run_eval("v2")

if accuracy < MINIMUM_ACCURACY:
    print("\nCI FAILED!")
    print(f"Accuracy {accuracy:.0f}% is below {MINIMUM_ACCURACY}%.")
    exit(1)
else:
    print("\nCI PASSED!")
    print(f"Accuracy {accuracy:.0f}% meets the {MINIMUM_ACCURACY}% requirement.")
    exit(0)
