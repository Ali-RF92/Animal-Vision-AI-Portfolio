from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[2] / "src"))

from config import PROCESSED_DIR

base = PROCESSED_DIR  

if not base.exists():
    print(f"Error: Folder '{base}' does not exist.")
    exit()

for split_path in base.iterdir():  # train / val / test
    if not split_path.is_dir():
        continue

    print(f"\n{split_path.name.upper()}")

    for cls_path in split_path.iterdir():
        if not cls_path.is_dir():
            continue

        count = len([f for f in cls_path.iterdir() if f.is_file()])
        print(f"{cls_path.name}: {count}")