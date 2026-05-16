import base64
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
    )