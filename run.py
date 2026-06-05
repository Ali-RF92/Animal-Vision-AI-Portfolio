# Flask application
from app import create_app




app = create_app()

# load trained model







if __name__ == "__main__":
    print("Rendering index.html")
    app.run(
    host="0.0.0.0",
    port=5000,
    debug=True,
    ssl_context="adhoc"
)