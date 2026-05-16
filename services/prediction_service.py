import json
from PIL import Image
import numpy as np
from tensorflow.keras.models import load_model
from ml.src.config import MODELS_DIR, IMAGE_SIZE


MODEL_PATH = MODELS_DIR / "mobilenet_model.keras"
CLASS_PATH = MODELS_DIR / "class_indices.json"


# Load once (important)
model = load_model(MODEL_PATH)

with open(CLASS_PATH, "r") as file:
    class_indices = json.load(file)

index_to_class = {index: class_name for class_name, index in class_indices.items()}


def predict_image(uploaded_file):
    image = Image.open(uploaded_file).convert("RGB")
    image = image.resize(IMAGE_SIZE)

    image_array = np.array(image) / 255.0
    image_array = np.expand_dims(image_array, axis=0)

    predictions = model.predict(image_array)

    predicted_index = int(np.argmax(predictions[0]))
    confidence = float(np.max(predictions[0])) * 100

    return {
        "class": index_to_class[predicted_index],
        "confidence": round(confidence, 2)
    }