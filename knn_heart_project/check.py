import json  # or use pandas if your data is CSV
from pathlib import Path

# Path to your dataset file
dataset_path = Path("path/to/your/dataset.json")  # change this to your actual file

# Load dataset
with open(dataset_path, "r", encoding="utf-8") as f:
    data = json.load(f)

# Initialize counters
total_items = len(data)
items_with_nutrition = 0
items_missing_nutrition = 0
missing_indices = []

# Check each item
for i, item in enumerate(data):
    if "nutrition" in item:
        items_with_nutrition += 1
    else:
        items_missing_nutrition += 1
        missing_indices.append(i)

# Print report
print(f"Total items in dataset: {total_items}")
print(f"Items with 'nutrition': {items_with_nutrition}")
print(f"Items missing 'nutrition': {items_missing_nutrition}")
if missing_indices:
    print("Indices of items missing 'nutrition':", missing_indices)
