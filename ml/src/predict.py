import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing import image
from PIL import Image


MODEL_PATH = "ml/model/mobilenet_model.h5"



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


model = tf.keras.models.load_model(MODEL_PATH)




def predict_image(img: Image.Image):
    img = img.resize((IMG_WIDTH, IMG_HEIGHT))

    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = img_array / 255.0

    predictions = model.predict(img_array)

    predicted_index = np.argmax(predictions[0])
    predicted_class = class_names[predicted_index]
    confidence = predictions[0][predicted_index]

    return predicted_class, confidence