## Dataset (Ali)

We use the “Wildlife Animals Images” dataset from Kaggle.

Selected classes: -> /dataset
- cheetah
- fox
- hyena
- lion
- tiger
- wolf

All images were resized to 224x224 pixels.

Dataset split:
- Train: 70%
- Validation: 15%
- Test: 15%

-----------------------------
# MobileNetV2 Training Pipeline — Full Explanation

This document explains the complete MobileNetV2 training pipeline used in our animal image classification project.

The goal of this pipeline is to:

* Load and preprocess animal images
* Use Transfer Learning with MobileNetV2
* Train a CNN classifier
* Save the trained model
* Evaluate model performance

---

# Block 1 — Imports

```python
import tensorflow as tf

from tensorflow.keras.preprocessing.image import ImageDataGenerator

from tensorflow.keras.applications import MobileNetV2

from tensorflow.keras import layers, models

from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint
```

## What We Do

We import all required libraries and modules.

## Why We Do It

Each module has a specific role:

| Module             | Purpose                              |
| ------------------ | ------------------------------------ |
| tensorflow         | Main Deep Learning framework         |
| ImageDataGenerator | Image preprocessing and augmentation |
| MobileNetV2        | Pretrained CNN model                 |
| layers/models      | Build custom neural network          |
| callbacks          | Control training process             |

## Result

The environment becomes ready for Deep Learning training.

---

# Block 2 — Configuration

```python
IMG_SIZE = 224

BATCH_SIZE = 32

EPOCHS = 10
```

## What We Do

We define the main training parameters.

## Why We Do It

### IMG_SIZE

MobileNetV2 is optimized for 224 × 224 images.

### BATCH_SIZE

Defines how many images are processed at the same time.

### EPOCHS

Defines how many times the model sees the entire dataset.

## Result

Training becomes configurable and easier to manage.

---

# Block 3 — Data Generators

```python
train_generator = ImageDataGenerator(

    rescale=1./255,

    rotation_range=20,

    zoom_range=0.2,

    horizontal_flip=True
)

val_generator = ImageDataGenerator(
    rescale=1./255
)
```

## What We Do

We preprocess and augment image data.

## Why We Do It

Data augmentation helps the model generalize better.

### Techniques Used

| Technique       | Purpose                    |
| --------------- | -------------------------- |
| rotation        | Handle rotated images      |
| zoom            | Handle distance changes    |
| horizontal flip | Increase dataset diversity |
| rescale         | Normalize pixel values     |

## Result

The model becomes more robust and less prone to overfitting.

---

# Block 4 — Load Dataset

```python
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
```

## What We Do

We load training and validation images.

## Why We Do It

TensorFlow needs:

* images
* labels
* batches

to train the model.

## Result

The dataset becomes ready for CNN training.

### Example Output

```text
Found 1206 images belonging to 6 classes.
```

---

# Block 5 — Load MobileNetV2

```python
base_model = MobileNetV2(

    weights='imagenet',

    include_top=False,

    input_shape=(224, 224, 3)
)
```

## What We Do

We load a pretrained MobileNetV2 model.

## Why We Do It

MobileNetV2 has already learned millions of image features from ImageNet.

This is called:

# Transfer Learning

Instead of training from scratch, we reuse pretrained knowledge.

## Result

* Faster training
* Better accuracy
* Less data required

---

# Block 6 — Freeze Base Model

```python
base_model.trainable = False
```

## What We Do

We freeze the pretrained layers.

## Why We Do It

We only want to train the new classification layers.

The pretrained feature extractor should remain unchanged.

## Result

* Faster training
* More stable learning
* Reduced overfitting

---

# Block 7 — Build Final Model

```python
model = models.Sequential([

    base_model,

    layers.GlobalAveragePooling2D(),

    layers.Dense(128, activation='relu'),

    layers.Dropout(0.3),

    layers.Dense(6, activation='softmax')
])
```

## What We Do

We create a custom classifier on top of MobileNetV2.

## Layer Explanation

### base_model

Extracts image features.

### GlobalAveragePooling2D

Reduces feature map dimensions.

### Dense(128)

Learns animal-specific patterns.

### Dropout

Helps prevent overfitting.

### Dense(6, softmax)

Predicts probabilities for 6 animal classes.

## Example Prediction

```text
cheetah → 0.90
lion → 0.04
wolf → 0.01
```

## Result

The final classification model is built.

---

# Block 8 — Compile Model

```python
model.compile(

    optimizer='adam',

    loss='categorical_crossentropy',

    metrics=['accuracy']
)
```

## What We Do

We configure the learning process.

## Why We Do It

### optimizer='adam'

Efficient optimizer for CNN training.

### loss='categorical_crossentropy'

Used for multi-class classification problems.

### metrics=['accuracy']

Measures prediction accuracy.

## Result

The model becomes ready for training.

---

# Block 9 — Callbacks

```python
early_stop = EarlyStopping(

    monitor='val_loss',

    patience=3,

    restore_best_weights=True
)

checkpoint = ModelCheckpoint(

    MODEL_SAVE_PATH,

    save_best_only=True
)
```

## What We Do

We add intelligent training controls.

## Why We Do It

### EarlyStopping

Stops training if validation performance stops improving.

### ModelCheckpoint

Saves the best-performing model automatically.

## Result

* Prevents overfitting
* Saves best model version

---

# Block 10 — Train Model

```python
history = model.fit(

    train_data,

    validation_data=val_data,

    epochs=EPOCHS,

    callbacks=[early_stop, checkpoint]
)
```

## What We Do

We start the actual training process.

## What Happens During Training

The model:

* sees images
* learns patterns
* updates weights
* improves predictions

Each epoch:

* trains on training data
* validates on validation data

## Result

The model learns to classify animal images.

### Example Output

```text
accuracy: 0.89
val_accuracy: 0.85
```

---

# Block 11 — Save Model

```python
model.save(MODEL_SAVE_PATH)

print("Model saved successfully.")
```

## What We Do

We save the trained model.

## Why We Do It

The saved model will later be used in:

* Flask backend
* API endpoints
* Real-time predictions

## Result

A trained model file is created.

### Example

```text
mobilenet_model.h5
```

---

# Block 12 — Evaluate Model

```python
loss, accuracy = model.evaluate(val_data)

print(f"\nValidation Accuracy: {accuracy:.2f}")
```

## What We Do

We evaluate final model performance.

## Why We Do It

We must measure:

* prediction quality
* classification accuracy
* model usability

## Result

### Example

```text
Validation Accuracy: 0.87
```

---

# Complete Pipeline Summary

| Step            | Purpose                       |
| --------------- | ----------------------------- |
| Imports         | Load required tools           |
| Configuration   | Define training settings      |
| Data Generators | Preprocess images             |
| Load Dataset    | Load image batches            |
| MobileNetV2     | Use pretrained CNN            |
| Freeze Layers   | Preserve pretrained knowledge |
| Build Model     | Create classifier             |
| Compile         | Configure learning            |
| Callbacks       | Control training              |
| Train           | Learn image patterns          |
| Save            | Store trained model           |
| Evaluate        | Measure performance           |

---

# Final Project Goal

This system can:

 - Receive an animal image
 - Analyze the image using CNN
 - Predict the animal class
 - Connect to Flask web application
 - Support future webcam integration

----------------------------------------------

# Project Update — Animal Image Classification

## Completed Work

### Dataset Preparation

* Selected and prepared the wildlife animal dataset from Kaggle
* Chosen 6 animal classes:

  * cheetah
  * fox
  * hyena
  * lion
  * tiger
  * wolf
* Cleaned corrupted and invalid image files
* Split dataset into:

  * train
  * validation
  * test
* Added data augmentation for better generalization

---

### Machine Learning Development

* Built and tested a basic CNN model
* Implemented Transfer Learning using MobileNetV2
* Configured:

  * image preprocessing
  * training pipeline
  * callbacks
  * model saving
* Trained the model successfully

---

### Evaluation & Testing

* Evaluated model performance on test dataset
* Generated:

  * classification report
  * confusion matrix
  * accuracy metrics
* Achieved approximately 99% test accuracy

---

### Git & Project Structure

* Organized ML project structure
* Created feature branch:

  * `feature/mobilenet-training`
* Added project documentation and training notes

---

## Current Status

 - Dataset preparation completed
 - Model training completed
 - Model evaluation completed

### Next Step

* Build prediction pipeline
* Connect model to Flask backend
* Develop frontend integration
* Add image upload and real-time prediction

------------------------------------------
(Ali)
Upload image
      ↓
Predict animal
      ↓
Generate GradCAM
      ↓
Save heatmap image
      ↓
Display in HTML

Prediction Result
Animal: elephant
Confidence: 97%

[ Original Image ]
[ AI Heatmap Image ]