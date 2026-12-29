
import json
import ast
from pathlib import Path

folder = Path(__file__).parent

# Read expected answers
with open(folder / "tickets.json", "r", encoding="utf-8") as file:
    tickets = json.load(file)

# Read AI results (PowerShell UTF-16 encoding)
with open(folder / "compare_output.txt", "r", encoding="utf-16") as file:
    output = file.readlines()

results = {
    "Zero-shot": [],
    "Few-shot": []
}

# Extract AI predictions
for line in output:
    if line.startswith("Zero-shot :"):
        prediction = ast.literal_eval(
            line.split(":", 1)[1].strip()
        )
        results["Zero-shot"].append(prediction)

    elif line.startswith("Few-shot :"):
        prediction = ast.literal_eval(
            line.split(":", 1)[1].strip()
        )
        results["Few-shot"].append(prediction)

# Calculate accuracy
fields = ["category", "priority", "team"]

for method, predictions in results.items():

    correct = 0

    for ticket, prediction in zip(tickets, predictions):

        if all(
            ticket[field] == prediction.get(field)
            for field in fields
        ):
            correct += 1

    accuracy = (correct / len(tickets)) * 100

    print(f"\n{method} Accuracy: {accuracy:.2f}%")
    print(f"Correct: {correct}/{len(tickets)}")
    print(f"Total: {len(tickets)}")

print("\nAccuracy comparison completed!")
