# Imports
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras import layers, models
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint

from config import TRAIN_DIR, VAL_DIR, MODELS_DIR, IMAGE_SIZE, BATCH_SIZE, SEED

print("TensorFlow version:", tf.__version__)


# Configuration
EPOCHS = 10
MODEL_SAVE_PATH = MODELS_DIR / "mobilenet_model.keras"

# Ensure model folder exists
MODELS_DIR.mkdir(parents=True, exist_ok=True)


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
    TRAIN_DIR,
    target_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    seed=SEED
)

val_data = val_generator.flow_from_directory(
    VAL_DIR,
    target_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    seed=SEED
)

print("Classes:", train_data.class_indices)


# Load MobileNetV2
base_model = MobileNetV2(
    weights='imagenet',
    include_top=False,
    input_shape=(*IMAGE_SIZE, 3)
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
    layers.Dense(train_data.num_classes, activation='softmax')  # dynamic number of classes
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
    monitor='val_loss',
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