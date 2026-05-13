# load model + predict
"""
What does this file do?
The model is loaded only once

It is very important because:

It improves performance
It makes Flask faster

"""
import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image


MODEL_PATH = "ml/model/mobilenet_model.keras"

IMG_HEIGHT = 224
IMG_WIDTH = 224


class_names = [
    "cheetah",
    "fox",
    "hyena",
    "lion",
    "tiger",
    "wolf"
]


# Load model once
model = tf.keras.models.load_model(MODEL_PATH)


def predict_image(image_path):

    img = image.load_img(
        image_path,
        target_size=(IMG_HEIGHT, IMG_WIDTH)
    )

    img_array = image.img_to_array(img)

    img_array = np.expand_dims(img_array, axis=0)

    img_array = img_array / 255.0


    predictions = model.predict(img_array)

    predicted_index = np.argmax(predictions[0])

    predicted_class = class_names[predicted_index]

    confidence = float(predictions[0][predicted_index])


    return {
        "class": predicted_class,
        "confidence": round(confidence * 100, 2)
    }
