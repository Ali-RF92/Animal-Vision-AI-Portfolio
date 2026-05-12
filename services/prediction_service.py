from PIL import Image
from ml.predict import predict_image


def predict_animal(file):
    img = Image.open(file.stream).convert("RGB")

    predicted_class, confidence = predict_image(img)

    return {
        "class": predicted_class,
        "confidence": f"{confidence:.2%}"
    }