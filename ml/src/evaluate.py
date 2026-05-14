# Imports

import numpy as np
import tensorflow as tf

from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import ImageDataGenerator

from config import TEST_DIR, MODELS_DIR, IMAGE_SIZE, BATCH_SIZE, MODELS_DIR



# Test dataset generator
test_generator = ImageDataGenerator(rescale=1./255)

test_data = test_generator.flow_from_directory(
    TEST_DIR,
    target_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    shuffle=False
)


# Load trained model
model_path = MODELS_DIR / "mobilenet_model.keras"

cnn_model = load_model(MODELS_DIR / "cnn_model.keras")
# mobilenet_model = load_model(model_path)

print("Model loaded successfully.")



# Predict
predictions = model.predict(test_data)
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

print(cm)


# Final Accuracy
loss, accuracy = model.evaluate(test_data)

print(f"\nTest Accuracy: {accuracy:.2f}")