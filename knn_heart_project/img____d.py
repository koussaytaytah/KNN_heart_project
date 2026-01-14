from datasets import load_dataset
import os
import shutil

# -------------------------
# 1️⃣ Load dataset
# -------------------------
print("Loading dataset...")
dataset = load_dataset("mmathys/food-nutrients")

# -------------------------
# 2️⃣ Prepare local folders
# -------------------------
splits = ["train", "test"]
base_folder = "local_dataset"
os.makedirs(base_folder, exist_ok=True)

for split in splits:
    folder = os.path.join(base_folder, split)
    os.makedirs(folder, exist_ok=True)

    print(f"Downloading {split} images...")
    for item in dataset[split]:
        src_path = item["image"].path
        filename = os.path.basename(src_path)
        dst_path = os.path.join(folder, filename)
        shutil.copy(src_path, dst_path)

print("✅ All images downloaded locally!")
