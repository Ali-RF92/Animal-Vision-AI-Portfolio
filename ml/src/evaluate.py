# Imports

import numpy as np
import tensorflow as tf

from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import ImageDataGenerator

from config import TEST_DIR, MODELS_DIR, IMAGE_SIZE, BATCH_SIZE


# Test dataset generator
test_generator = ImageDataGenerator(rescale=1./255)

test_data = test_generator.flow_from_directory(
    TEST_DIR,
    target_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    shuffle=False
)


# Load trained models
cnn_model = load_model(MODELS_DIR / "cnn_model.keras")
mobilenet_model = load_model(MODELS_DIR / "mobilenet_model.keras")

print("Model loaded successfully.")



#  Accuracy
test_data.reset()
cnn_loss, cnn_accuracy = cnn_model.evaluate(test_data)


test_data.reset()  # Reset generator for second evaluation
mobilenet_loss, mobilenet_accuracy = mobilenet_model.evaluate(test_data)
test_data.reset()


print("\nAccuracy in CNN model:")
print("Test loss:", cnn_loss)
print("Test accuracy:", cnn_accuracy)


print("\nAccuracy in MobileNetV2 model:")
print("Test loss:", mobilenet_loss)
print("Test accuracy:", mobilenet_accuracy)


"""
# Predict
predictions = cnn_model.predict(test_data)
predicted_classes = np.argmax(predictions, axis=1)
true_classes = test_data.classes
class_names = list(test_data.class_indices.keys())


# Classification Report
print("\nClassification Report:\n")

report = classification_report(
    true_classes,
    predicted_classes,
    target_names=class_names
)

print(report)


# Confusion Matrix
print("\nConfusion Matrix:\n")

cm = confusion_matrix(
    true_classes,
    predicted_classes
)

print(cm)"""


