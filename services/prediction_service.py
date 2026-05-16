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

        return {
            "success": True,
            "animal": result["class"],
            "confidence": result["confidence"],
            "top_predictions": result["top_predictions"]
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }