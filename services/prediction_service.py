from PIL import Image
from src.predict import predict_image


def predict_animal(uploaded_file):
    img = Image.open(uploaded_file.stream).convert("RGB")

    predicted_class, confidence = predict_image(img)

    return {
        "class": predicted_class,
        "confidence": round(float(confidence) * 100, 2)
    }