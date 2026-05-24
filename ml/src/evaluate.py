# Imports

import numpy as np
import tensorflow as tf

from sklearn.metrics import classification_report, confusion_matrix

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import ImageDataGenerator

from config import TEST_DIR, MODELS_DIR, IMAGE_SIZE, BATCH_SIZE


# Test dataset generator
test_generator = ImageDataGenerator(rescale=1./255)

test_data = test_generator.flow_from_directory(
    TEST_DIR,
    target_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    shuffle=False
)


# Load trained models
models = {
    "CNN": load_model(MODELS_DIR / "cnn_model.keras"),
    "MobileNetV2": load_model(MODELS_DIR / "mobilenet_model.keras"),
    "ResNet50": load_model(MODELS_DIR / "resnet50_model.keras"),
    "VGG16": load_model(MODELS_DIR / "vgg16_model.keras"),
}

print("Models loaded successfully.")


# Compare accuracy
results = {}

for model_name, model in models.items():
    test_data.reset()

    loss, accuracy = model.evaluate(test_data)

    results[model_name] = {
        "loss": loss,
        "accuracy": accuracy
    }


print("\nModel Accuracy Comparison:\n")

for model_name, result in results.items():
    print(f"{model_name}:")
    print(f"Test loss: {result['loss']:.4f}")
    print(f"Test accuracy: {result['accuracy']:.4f}")
    print("-" * 30)


# Best model
best_model_name = max(results, key=lambda name: results[name]["accuracy"])

print("\nBest model:")
print(f"{best_model_name} with accuracy {results[best_model_name]['accuracy']:.4f}")