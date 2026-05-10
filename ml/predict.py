import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
import matplotlib.pyplot as plt


MODEL_PATH = "ml/model/mobilenet_model.h5"
IMAGE_PATH = "predict_image/image.png"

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


img = image.load_img(
    IMAGE_PATH,
    target_size=(IMG_HEIGHT, IMG_WIDTH)
)


plt.imshow(img)
plt.axis("off")


img_array = image.img_to_array(img)

img_array = np.expand_dims(img_array, axis=0)

img_array = img_array / 255.0

predictions = model.predict(img_array)


predicted_index = np.argmax(predictions[0])
predicted_class = class_names[predicted_index]
confidence = predictions[0][predicted_index]


print(f"Predicted class: {predicted_class}")
print(f"Confidence: {confidence:.2%}")

plt.title(f"{predicted_class} ({confidence:.2%})")
plt.show()