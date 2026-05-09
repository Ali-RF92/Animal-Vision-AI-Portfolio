import os

from PIL import Image


DATASET_PATH = "dataset_split/test"


for class_name in os.listdir(DATASET_PATH):

    class_path = os.path.join(DATASET_PATH, class_name)

    print(f"\nChecking class: {class_name}")

    for image_name in os.listdir(class_path):

        image_path = os.path.join(class_path, image_name)

        try:
            img = Image.open(image_path)
            img.verify()

        except Exception:

            print(f"Removing corrupted image: {image_path}")

            os.remove(image_path)


print("\nTest dataset cleaning completed.")