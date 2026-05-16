# API endpoints (predict)

"""
What does this route do?

/
Home

/predict
- image upload
- save image
- AI prediction
- generate Grad-CAM
- send result to frontend
"""

import os

from flask import Blueprint, render_template, request
from services.ela_service import generate_ela
from services.prediction_service import predict_animal
from services.gradcam_service import generate_gradcam

main_bp = Blueprint("main", __name__)

UPLOAD_FOLDER = "app/static/uploads"


@main_bp.route("/")
def index():

    return render_template(
        "index.html",
        result=None
    )


@main_bp.route("/predict", methods=["POST"])
def predict():
<<<<<<< HEAD
    uploaded_image = request.files.get("file")

    if not uploaded_image:
        return render_template("index.html", error="No file uploaded")

    if not uploaded_image.mimetype.startswith("image/"):
        return render_template("index.html", error="Invalid file type")

    image_bytes = uploaded_image.read()
    encoded_image = base64.b64encode(image_bytes).decode("utf-8")
    image_mime = uploaded_image.mimetype

    uploaded_image.seek(0)

    result = predict_image(uploaded_image)

    return render_template(
        "index.html",
        predicted_class=result["class"],
        confidence=result["confidence"],
        image_data=encoded_image,
        image_mime=image_mime
=======

    image = request.files.get("file")

    # Check if image exists
    if not image:

        return render_template(
            "index.html",
            result={
                "success": False,
                "error": "No file uploaded"
            }
        )

    # Check file type
    if not image.mimetype.startswith("image/"):

        return render_template(
            "index.html",
            result={
                "success": False,
                "error": "Invalid file type"
            }
        )

    # Create upload folder
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    # Save uploaded image
    image_path = os.path.join(
        UPLOAD_FOLDER,
        image.filename
    )

    image.save(image_path)

    # Browser image path
    image_url = f"/static/uploads/{image.filename}"

    # AI prediction
    result = predict_animal(image_path)

    # Generate Grad-CAM image
    gradcam_url = generate_gradcam(image_path)

    # Generate ELA image
    ela_url = generate_ela(image_path)

    return render_template(
        "index.html",
        result=result,
        image_path=image_url,
        gradcam_path=gradcam_url,
        ela_path=ela_url
>>>>>>> feature/fine-tuning
    )