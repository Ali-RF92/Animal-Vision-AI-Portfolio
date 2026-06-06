# inference.py / load model + predict
"""
What does this file do?
The model is loaded only once

It is very important because:

It improves performance
It makes Flask faster

"""
import json
from pathlib import Path

import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
import gdown

BASE_DIR = Path(__file__).resolve().parents[1]

MODEL_PATH = BASE_DIR / "ml" / "models" / "mobilenet_model.keras"
CLASS_INDEX_PATH = BASE_DIR / "ml" / "models" / "class_indices.json"

IMG_HEIGHT = 224
IMG_WIDTH = 224


# Load class names dynamically
with open(CLASS_INDEX_PATH, "r") as f:
    class_indices = json.load(f)

# Reverse dictionary:
# {"lion":0} -> {0:"lion"}
class_names = {
    value: key
    for key, value in class_indices.items()
}

# download model frome google-Drive
if not MODEL_PATH.exists():

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)

    print("Downloading model from Google Drive...")

    gdown.download(
        "https://drive.google.com/uc?id=1ioEgj7LdvkVII0smoeqOCp9gJTBBKYtg",
        str(MODEL_PATH),
        quiet=False
    )

    print("Model downloaded successfully.")


# Load model once
model = tf.keras.models.load_model(MODEL_PATH)

# Force model build
dummy_input = tf.random.normal((1, 224, 224, 3))
_ = model(dummy_input)

def predict_image(image_path):

    img = image.load_img(
        image_path,
        target_size=(IMG_HEIGHT, IMG_WIDTH)
    )

    img_array = image.img_to_array(img)

    img_array = np.expand_dims(img_array, axis=0)

    img_array = img_array / 255.0

    # Predict
    predictions = model.predict(img_array)[0]

    # Get top 3 predictions
    top_indices = predictions.argsort()[-3:][::-1]

    # Best prediction
    predicted_index = top_indices[0]

    predicted_class = class_names[predicted_index]

    confidence = float(predictions[predicted_index])

    # Create top predictions list
    top_predictions = []

    for idx in top_indices:

        top_predictions.append({
            "animal": class_names[idx],
            "confidence": round(
                float(predictions[idx]) * 100,
                2
            )
        })

    return {
        "class": predicted_class,
        "confidence": round(confidence * 100, 2),
        "top_predictions": top_predictions
    }
