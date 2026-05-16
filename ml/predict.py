# run in terminal: python -m ml.predict

from services.prediction_service import predict_animal


IMAGE_PATH = "predict_image/image.png"


result = predict_animal(IMAGE_PATH)


print(result)

"""
This command:
rub i terminal: python -m ml.predict
caused:

    - model to be loaded
    - image to be preprocessed
    - MobileNet to perform prediction
    - service layer to be executed
    - return result

"""