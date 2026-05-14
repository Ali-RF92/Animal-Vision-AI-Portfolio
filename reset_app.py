import os

print("\nSTEP 1 -> Creating dataset split...\n")
os.system("python ml/split.py")

print("\nSTEP 2 -> Training MobileNetV2 model...\n")
os.system("python ml/mobilenet_train.py")

print("\nSTEP 3 -> Evaluating model...\n")
os.system("python ml/evaluate.py")

print("\nSTEP 4 -> Running Flask application...\n")
os.system("python run.py")