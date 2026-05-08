# Flask application
from app import create_app




app = create_app()

# load trained model







if __name__ == "__main__":
    print("Rendering index.html")
    app.run(debug=True)