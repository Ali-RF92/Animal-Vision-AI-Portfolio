# API endpoints (predict)

"""
What does this route do?
/
Home
   - /predict
   - image upload
   - save image
   - AI prediction
   - send result to frontend
"""

import os
from flask import Blueprint, render_template, request
from services.prediction_service import predict_animal


main_bp = Blueprint("main", __name__)


UPLOAD_FOLDER = "app/static/images"


@main_bp.route("/")
def index():

    return render_template("index.html")


@main_bp.route("/predict", methods=["POST"])
def predict():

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


    # Create upload folder if not exists
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)


    # Save uploaded image
    image_path = f"{UPLOAD_FOLDER}/{image.filename}"

    image.save(image_path)

    # Image path for browser
    image_url = f"/static/images/{image.filename}"

    # Run AI prediction
    result = predict_animal(image_path)

    return render_template(
        "index.html",
        result=result,
        image_path=image_url
    )