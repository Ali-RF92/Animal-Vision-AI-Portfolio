# clean_dataset
# terminal -> python ml/clean_dataset.py

from PIL import Image
import os

DATASET_PATH = "dataset"

valid_extensions = [".jpg", ".jpeg", ".png"]

for class_name in os.listdir(DATASET_PATH):

    class_path = os.path.join(DATASET_PATH, class_name)

    if not os.path.isdir(class_path):
        continue

    print(f"\nChecking class: {class_name}")

    for filename in os.listdir(class_path):

        file_path = os.path.join(class_path, filename)

        # Delete non-image files
        if not any(filename.lower().endswith(ext) for ext in valid_extensions):
            print(f"Removing non-image file: {file_path}")
            os.remove(file_path)
            continue

        # Check for image corruption
        try:
            img = Image.open(file_path)
            img.verify()

        except Exception as e:
            print(f"Removing corrupted image: {file_path}")
            os.remove(file_path)

print("\nDataset cleaning completed.")