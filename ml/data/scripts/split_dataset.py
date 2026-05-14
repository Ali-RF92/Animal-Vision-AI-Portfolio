import os
import shutil
import random

SOURCE_DIR = "dataset"
TARGET_DIR = "dataset_split"

SPLIT_RATIO = (0.7, 0.15, 0.15)

for split in ["train", "val", "test"]:
    for cls in os.listdir(SOURCE_DIR):
        os.makedirs(os.path.join(TARGET_DIR, split, cls), exist_ok=True)

for cls in os.listdir(SOURCE_DIR):
    cls_path = os.path.join(SOURCE_DIR, cls)
    images = os.listdir(cls_path)
    random.shuffle(images)

    train_end = int(len(images) * SPLIT_RATIO[0])
    val_end = train_end + int(len(images) * SPLIT_RATIO[1])

    train_imgs = images[:train_end]
    val_imgs = images[train_end:val_end]
    test_imgs = images[val_end:]

    for img in train_imgs:
        shutil.copy(os.path.join(cls_path, img),
                    os.path.join(TARGET_DIR, "train", cls, img))

    for img in val_imgs:
        shutil.copy(os.path.join(cls_path, img),
                    os.path.join(TARGET_DIR, "val", cls, img))

    for img in test_imgs:
        shutil.copy(os.path.join(cls_path, img),
                    os.path.join(TARGET_DIR, "test", cls, img))

print("Dataset split done!")