# Imports

import numpy as np
import tensorflow as tf

from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

ImageDataGenerator = tf.keras.preprocessing.image.ImageDataGenerator


# Load trained model
model = tf.keras.models.load_model(
    "ml/model/mobilenet_model.keras"
)

print("Model loaded successfully.")


# Configuration
IMG_SIZE = 224
BATCH_SIZE = 32


# Test dataset generator
test_generator = ImageDataGenerator(rescale=1./255)

test_data = test_generator.flow_from_directory(

                                                "dataset_split/test",
                                                target_size=(IMG_SIZE, IMG_SIZE),
                                                batch_size=BATCH_SIZE,
                                                class_mode='categorical',
                                                shuffle=False
                                            )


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