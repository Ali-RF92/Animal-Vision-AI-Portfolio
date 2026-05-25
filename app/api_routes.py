from flask import Blueprint, request, jsonify
import os
import uuid
from services.prediction_service import predict_animal
from services.gradcam_service import generate_gradcam
from services.ela_service import generate_ela


api_bp = Blueprint("api", __name__)

UPLOAD_FOLDER = "app/static/uploads"


@api_bp.route("/api/v1/predict", methods=["POST"])
def api_predict():

    image = request.files.get("file")

    if not image:
        return jsonify({
            "success": False,
            "error": "No file uploaded"
        }), 400

    if not image.mimetype.startswith("image/"):
        return jsonify({
            "success": False,
            "error": "Invalid file type"
        }), 400

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    filename = f"{uuid.uuid4()}.jpg"

    image_path = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    image.save(image_path)

    result = predict_animal(image_path)

    gradcam_url = generate_gradcam(image_path)

    ela_url = generate_ela(image_path)

    return jsonify({
        "success": True,
        "prediction": result,
        "gradcam": gradcam_url,
        "ela": ela_url,
        "uploaded_image": filename
    })