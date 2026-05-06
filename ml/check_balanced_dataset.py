# check_balanced_dataset
# terminal -> python ml/check_balanced_dataset

import os

base = "dataset_split/train"

for cls in os.listdir(base):
    path = os.path.join(base, cls)
    print(cls, len(os.listdir(path)))
    
"""
Data augmentation increases dataset diversity 
and helps reduce overfitting by generating slightly 
modified versions of training images.

"""
