import os
import shutil

folders_to_delete = [
    "dataset_split",
    "app/static/uploads",
    "ml/__pycache__",
    "services/__pycache__"
]

files_to_delete = [
    "ml/model/mobilenet_model.keras"
]

print("Starting project cleanup...\n")

# Delete folders
for folder in folders_to_delete:
    if os.path.exists(folder):
        shutil.rmtree(folder)
        print(f"Deleted folder: {folder}")
    else:
        print(f"Folder not found: {folder}")

# Delete files
for file in files_to_delete:
    if os.path.exists(file):
        os.remove(file)
        print(f"Deleted file: {file}")
    else:
        print(f"File not found: {file}")

# Recreate uploads folder
os.makedirs("app/static/uploads", exist_ok=True)
print("\nCreated clean uploads folder.")

print("\nProject cleanup completed successfully.")