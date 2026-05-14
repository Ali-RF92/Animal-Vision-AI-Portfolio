# API endpoints (predict)

from flask import Blueprint, render_template, request
from services.prediction_service import predict_image


main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    return render_template("index.html")


@main_bp.route("/predict", methods=["POST"])
def predict():
    uploaded_image = request.files.get("file")

    if not uploaded_image:
        return render_template("index.html", error="No file uploaded")

    if not uploaded_image.mimetype.startswith("image/"):
        return render_template("index.html", error="Invalid file type")

    result = predict_image(uploaded_image)

    return render_template(
        "index.html",
        predicted_class=result["class"],
        confidence=result["confidence"]
    )