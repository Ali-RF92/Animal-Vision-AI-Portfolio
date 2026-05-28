# gradcam_service.py

import uuid

import tensorflow as tf
import numpy as np
import cv2
import matplotlib.cm as cm

from tensorflow.keras.preprocessing import image

from services.inference import model


IMG_SIZE = 224


# MobileNetV2 backbone
base_model = model.layers[0]

LAST_CONV_LAYER = "out_relu"


def generate_gradcam(image_path):

    # Load image
    img = image.load_img(
        image_path,
        target_size=(IMG_SIZE, IMG_SIZE)
    )

    img_array = image.img_to_array(img)

    img_array = np.expand_dims(
        img_array,
        axis=0
    )

    img_array = img_array / 255.0


    # Create feature extractor
    last_conv_layer = base_model.get_layer(
        LAST_CONV_LAYER
    )

    grad_model = tf.keras.models.Model(
        [base_model.inputs],
        [
            last_conv_layer.output,
            base_model.output
        ]
    )


    with tf.GradientTape() as tape:

        conv_outputs, predictions = grad_model(
            img_array
        )

        pooled = model.layers[1](predictions)

        pooled = model.layers[2](pooled)

        final_predictions = model.layers[3](pooled)

        predicted_class = tf.argmax(
            final_predictions[0]
        )

        loss = final_predictions[
            :,
            predicted_class
        ]


    grads = tape.gradient(
        loss,
        conv_outputs
    )

    pooled_grads = tf.reduce_mean(
        grads,
        axis=(0, 1, 2)
    )

    conv_outputs = conv_outputs[0]

    heatmap = conv_outputs @ pooled_grads[
        ...,
        tf.newaxis
    ]

    heatmap = tf.squeeze(heatmap)

    heatmap = np.maximum(
        heatmap,
        0
    )

    heatmap = heatmap / np.max(heatmap)


    # Original image
    original_img = cv2.imread(image_path)


    heatmap = cv2.resize(
        np.uint8(255 * heatmap),
        (
            original_img.shape[1],
            original_img.shape[0]
        )
    )


    heatmap = cm.jet(heatmap)[:, :, :3]

    heatmap = np.uint8(255 * heatmap)


    # Overlay heatmap on image
    superimposed_img = (
        heatmap * 0.4
        + original_img
    )


    # Generate unique filename
    filename = (
        f"gradcam_{uuid.uuid4()}.jpg"
    )

    save_path = (
        f"app/static/uploads/{filename}"
    )


    cv2.imwrite(
        save_path,
        superimposed_img
    )


    return (
        f"/static/uploads/{filename}"
    )

