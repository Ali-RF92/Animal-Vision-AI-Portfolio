# check_balanced_dataset
# terminal -> python ml/check_balanced_dataset.py

import os

base = "dataset_split/train"

if not os.path.exists(base):
    print(f"Error: Folder '{base}' does not exist.")
    exit()
    

for cls in os.listdir(base):
    path = os.path.join(base, cls)
    if not os.path.isdir(path):
        print(f"Warning: '{path}' is not a directory.")
        continue
    print(cls, len(os.listdir(path)))
    
"""
Data augmentation increases dataset diversity 
and helps reduce overfitting by generating slightly 
modified versions of training images.

"""
