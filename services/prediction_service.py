from services.inference import predict_image

"""
Why did we build a service layer?

Because:
    - Flask doesn't connect directly to ML
    - The architecture is cleaner
    - Later the API becomes easier

"""


def predict_animal(image_path):

    try:
        result = predict_image(image_path)

        predicted_class = result["class"]
        confidence = result["confidence"]

        # Confidence severity
        if confidence >= 85:
            confidence_level = "HIGH"
        elif confidence >= 60:
            confidence_level = "MEDIUM"
        else:
            confidence_level = "LOW"

        # Display-friendly result
        if predicted_class.lower() in ["not_animals", "not_animal", "not animals", "not animal"]:
            display_animal = "This image does not seem to be an animal."
        elif confidence < 60:
            display_animal = "Unknown animal or unclear image."
        else:
            display_animal = predicted_class.replace("_", " ").title()

        return {
            "success": True,
            "animal": display_animal,
            "predicted_class": predicted_class,
            "confidence": confidence,
            "top_predictions": result["top_predictions"],
            "confidence_level": confidence_level
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }