import json
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

from pathlib import Path
from ml.src.config import MODELS_DIR, IMAGE_SIZE


MODEL_PATH = MODELS_DIR / "mobilenet_model.keras"
CLASS_PATH = MODELS_DIR / "class_indices.json"


# Load once (important)
model = load_model(MODEL_PATH)

with open(CLASS_PATH, "r") as f:
    class_indices = json.load(f)

index_to_class = {v: k for k, v in class_indices.items()}


def predict_image(img_path: str):
    # Load image
    img = image.load_img(img_path, target_size=IMAGE_SIZE)
    img_array = image.img_to_array(img)

    # Normalize (same as training)
    img_array = img_array / 255.0

    # Add batch dimension
    img_array = np.expand_dims(img_array, axis=0)

    # Predict
    predictions = model.predict(img_array)

    predicted_index = int(np.argmax(predictions[0]))
    confidence = float(np.max(predictions[0]))

    return {
        "class": index_to_class[predicted_index],
        "confidence": round(confidence, 4)
    }