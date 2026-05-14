from pathlib import Path
from PIL import Image
import sys

# Allow import from src/
sys.path.append(str(Path(__file__).resolve().parents[2] / "src"))

from config import RAW_DATA_DIR, VALID_IMAGE_EXTENSIONS

DATASET_PATH = RAW_DATA_DIR  

removed_files = 0
checked_files = 0

if not DATASET_PATH.exists():
    raise FileNotFoundError(f"Dataset folder not found: {DATASET_PATH}")

for class_path in DATASET_PATH.iterdir():
    if not class_path.is_dir():
        continue

    print(f"\nChecking class: {class_path.name}")

    for file_path in class_path.iterdir():
        if not file_path.is_file():
            continue

        # Remove non-image files
        if file_path.suffix.lower() not in VALID_IMAGE_EXTENSIONS:
            print(f"Removing non-image file: {file_path}")
            file_path.unlink()
            removed_files += 1
            continue

        # Check corruption
        try:
            with Image.open(file_path) as img:
                img.verify()
            checked_files += 1

        except Exception:
            print(f"Removing corrupted image: {file_path}")
            file_path.unlink()
            removed_files += 1

print("\nDataset cleaning completed.")
print(f"Checked files: {checked_files}")
print(f"Removed files: {removed_files}")