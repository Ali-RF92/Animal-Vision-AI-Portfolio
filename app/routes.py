# API endpoints (predict)

"fix this part"
from unittest import result

from flask import Blueprint, render_template, request



main_bp = Blueprint('main', __name__)



@main_bp.route("/")
def index():
    return render_template("index.html")


@main_bp.route("/predict", methods=["POST"])
def predict():
    image = request.files.get("file")

    if not image:
        return render_template("index.html", result="No file uploaded")

    if not image.mimetype.startswith("image/"):
        return render_template("index.html", result="Invalid file type")

    result = predict_animal(image)

    return render_template("index.html", result=result)