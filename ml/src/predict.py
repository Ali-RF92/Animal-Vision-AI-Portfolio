import numpy as np
from tensorflow.keras.preprocessing import image
from tensorflow.keras.models import load_model

from PIL import Image
import json

from config import MODELS_DIR, IMAGE_SIZE


MODEL_PATH = MODELS_DIR / "mobilenet_model.keras"

model = load_model(MODEL_PATH)


with open(MODELS_DIR / "class_indices.json") as f:
    class_indices = json.load(f)

class_names = list(class_indices.keys())


def predict_image(img: Image.Image):
    img = img.resize(IMAGE_SIZE)

    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = img_array / 255.0

    predictions = model.predict(img_array)

    predicted_index = np.argmax(predictions[0])
    predicted_class = class_names[predicted_index]
    confidence = predictions[0][predicted_index]

    return predicted_class, confidence