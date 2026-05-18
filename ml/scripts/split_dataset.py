from pathlib import Path
import shutil
import random
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from config import RAW_DATA_DIR, PROCESSED_DIR, SEED

SOURCE_DIR = RAW_DATA_DIR          # data/raw (NOW DELETED, but we can keep it for reference)
TARGET_DIR = PROCESSED_DIR         # data/processed

SPLIT_RATIO = (0.7, 0.15, 0.15)

random.seed(SEED)


#before splitting, delete old processed folder if it exists, to avoid confusion with old data
if TARGET_DIR.exists():
    shutil.rmtree(TARGET_DIR)

for split in ["train", "val", "test"]:
    for cls_path in SOURCE_DIR.iterdir():
        if cls_path.is_dir():
            (TARGET_DIR / split / cls_path.name).mkdir(parents=True, exist_ok=True)

for cls_path in SOURCE_DIR.iterdir():
    if not cls_path.is_dir():
        continue

    images = [f for f in cls_path.iterdir() if f.is_file()]
    random.shuffle(images)

    train_end = int(len(images) * SPLIT_RATIO[0])
    val_end = train_end + int(len(images) * SPLIT_RATIO[1])

    train_imgs = images[:train_end]
    val_imgs = images[train_end:val_end]
    test_imgs = images[val_end:]

    for img in train_imgs:
        shutil.copy(img, TARGET_DIR / "train" / cls_path.name / img.name)

    for img in val_imgs:
        shutil.copy(img, TARGET_DIR / "val" / cls_path.name / img.name)

    for img in test_imgs:
        shutil.copy(img, TARGET_DIR / "test" / cls_path.name / img.name)

print("Dataset split done!")