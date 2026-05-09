# Imports
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras import layers, models
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint

print("TensorFlow version:", tf.__version__)


# Configuration
IMG_SIZE = 224
BATCH_SIZE = 32
EPOCHS = 10
TRAIN_PATH = "dataset_split/train"
VAL_PATH = "dataset_split/val"
MODEL_SAVE_PATH = "ml/model/mobilenet_model.keras"

# Data Generators
train_generator = ImageDataGenerator(

                                    rescale=1./255,
                                    rotation_range=20,
                                    zoom_range=0.2,
                                    horizontal_flip=True
                                )

val_generator = ImageDataGenerator(
    rescale=1./255
)

# Load Dataset
train_data = train_generator.flow_from_directory(
                                                    TRAIN_PATH,
                                                    target_size=(IMG_SIZE, IMG_SIZE),
                                                    batch_size=BATCH_SIZE,
                                                    class_mode='categorical'
                                                )

val_data = val_generator.flow_from_directory(
                                                VAL_PATH,
                                                target_size=(IMG_SIZE, IMG_SIZE),
                                                batch_size=BATCH_SIZE,
                                                class_mode='categorical'
                                            )

# Load MobileNetV2
base_model = MobileNetV2(
                            weights='imagenet',
                            include_top=False,
                            input_shape=(224, 224, 3)
                        )

# Freeze Base Model
base_model.trainable = False
"""
Why freeze?
Because:
MobileNet is already trained on ImageNet
We just train a new classifier
It will be faster and more accurate

"""

# Build Final Model
model = models.Sequential([
                            base_model,
                            layers.GlobalAveragePooling2D(),
                            layers.Dense(128, activation='relu'),
                            layers.Dropout(0.3),
                            layers.Dense(6, activation='softmax') # we have 6 classes
                        ])


# Compile Model
model.compile(
                optimizer='adam',
                loss='categorical_crossentropy',
                metrics=['accuracy']
            )

# Callbacks
# EarlyStopping -> Stops, if the model is overfitted
early_stop = EarlyStopping(
                            monitor='val_loss',
                            patience=3,
                            restore_best_weights=True
                        )

# ModelCheckpoint -> Saves the best model
checkpoint = ModelCheckpoint(
                                MODEL_SAVE_PATH,
                                save_best_only=True
                            )

# Train Model
history = model.fit(
                    train_data,
                    validation_data=val_data,
                    epochs=EPOCHS,
                    callbacks=[early_stop, checkpoint]
                )

# Save Final Model
model.save(MODEL_SAVE_PATH)

print("Model saved successfully.")

# Show Accuracy
loss, accuracy = model.evaluate(val_data)

print(f"\nValidation Accuracy: {accuracy:.2f}")