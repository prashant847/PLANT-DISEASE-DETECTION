# ============================================================
# train.py
# ============================================================
# Purpose: Train a MobileNetV2-based plant disease detection
#          model using transfer learning on the PlantDoc dataset.
#
# Usage:
#   python train.py
#
# Output:
#   models/plant_disease_model.keras  -- saved trained model
#   models/class_names.json           -- list of class labels
#   models/accuracy_plot.png          -- training accuracy graph
#   models/loss_plot.png              -- training loss graph
# ============================================================

import os
import json
import numpy as np
import matplotlib.pyplot as plt

import tensorflow as tf
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import (
    GlobalAveragePooling2D, Dense, Dropout, BatchNormalization
)
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import (
    EarlyStopping, ModelCheckpoint, ReduceLROnPlateau
)
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# ── Reproducibility ────────────────────────────────────────
tf.random.set_seed(42)
np.random.seed(42)

# ============================================================
# CONFIGURATION
# ============================================================
IMAGE_SIZE     = (224, 224)   # MobileNetV2 input size
BATCH_SIZE     = 32
EPOCHS         = 20
LEARNING_RATE  = 0.001
DROPOUT_RATE   = 0.4

# Dataset paths (relative to project root)
DATASET_DIR    = "plantdoc_dataset"
TRAIN_DIR      = os.path.join(DATASET_DIR, "train")
# NOTE: Using 20% split from train/ because test/ folder has only 27/28 classes
# If your test/ folder has all 28 classes you can change validation_split to 0
# and set VAL_DIR = os.path.join(DATASET_DIR, "test")

# Output paths - use absolute path to avoid permission issues
MODELS_DIR       = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models")
MODEL_PATH       = os.path.join(MODELS_DIR, "plant_disease_model.keras")
CLASS_NAMES_PATH = os.path.join(MODELS_DIR, "class_names.json")
ACCURACY_PLOT    = os.path.join(MODELS_DIR, "accuracy_plot.png")
LOSS_PLOT        = os.path.join(MODELS_DIR, "loss_plot.png")

# ── Create models directory if it doesn't exist ────────────
os.makedirs(MODELS_DIR, exist_ok=True)

print("=" * 60)
print("   Plant Disease Detection — Model Training")
print("=" * 60)

# ============================================================
# STEP 1: DATA GENERATORS WITH AUGMENTATION
# ============================================================
print("\n[1/5] Setting up data generators with augmentation...")

# Training + validation split from the same train/ folder
# Using 20% of training data as validation (ensures all 28 classes appear)
train_datagen = ImageDataGenerator(
    rescale=1.0 / 255.0,          # Normalize pixel values to [0, 1]
    rotation_range=30,             # Randomly rotate images by up to 30 degrees
    horizontal_flip=True,          # Randomly flip images horizontally
    zoom_range=0.2,                # Randomly zoom in/out by 20%
    brightness_range=[0.8, 1.2],   # Randomly adjust brightness
    width_shift_range=0.1,         # Randomly shift images horizontally
    height_shift_range=0.1,        # Randomly shift images vertically
    shear_range=0.1,               # Apply random shearing
    fill_mode="nearest",           # Fill empty pixels after transformation
    validation_split=0.20          # Reserve 20% for validation
)

# Load training subset (80% of train/ folder)
train_generator = train_datagen.flow_from_directory(
    TRAIN_DIR,
    target_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="training",          # <-- use the training split
    shuffle=True
)

# Load validation subset (20% of train/ folder)
val_generator = train_datagen.flow_from_directory(
    TRAIN_DIR,
    target_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="validation",        # <-- use the validation split
    shuffle=False
)

# ── Save class names to JSON ────────────────────────────────
# class_indices is a dict like {'Apple_Scab_Leaf': 0, 'Apple_leaf': 1, ...}
class_indices = train_generator.class_indices
# Reverse it to get {0: 'Apple_Scab_Leaf', 1: 'Apple_leaf', ...}
class_names = {v: k for k, v in class_indices.items()}
NUM_CLASSES  = len(class_names)

# Save as a sorted list (index 0 → class name 0, etc.)
class_names_list = [class_names[i] for i in range(NUM_CLASSES)]

with open(CLASS_NAMES_PATH, "w") as f:
    json.dump(class_names_list, f, indent=2)

print(f"    ✓ Found {NUM_CLASSES} disease classes")
print(f"    ✓ Class names saved to: {CLASS_NAMES_PATH}")
print(f"    ✓ Training samples   : {train_generator.samples}")
print(f"    ✓ Validation samples : {val_generator.samples}")

# ============================================================
# STEP 2: BUILD THE MODEL WITH MOBILENETV2
# ============================================================
print("\n[2/5] Building MobileNetV2 transfer learning model...")

# Load MobileNetV2 pre-trained on ImageNet (without top classification layer)
base_model = MobileNetV2(
    input_shape=(224, 224, 3),
    include_top=False,           # Remove the original classifier
    weights="imagenet"           # Use ImageNet pre-trained weights
)

# Freeze all layers in the base model
# (we train only our custom layers, not the pre-trained weights)
base_model.trainable = False

print(f"    ✓ MobileNetV2 loaded with {len(base_model.layers)} layers (all frozen)")

# ── Build custom classification head ───────────────────────
x = base_model.output
x = GlobalAveragePooling2D()(x)        # Reduce spatial dimensions to 1D vector
x = BatchNormalization()(x)            # Normalize activations for stable training
x = Dense(256, activation="relu")(x)  # First dense layer with 256 neurons
x = Dropout(DROPOUT_RATE)(x)          # Dropout to prevent overfitting
x = Dense(128, activation="relu")(x)  # Second dense layer with 128 neurons
x = Dropout(DROPOUT_RATE / 2)(x)      # Lighter dropout before final layer
output = Dense(NUM_CLASSES, activation="softmax")(x)  # Output: probability for each class

# Create the full model
model = Model(inputs=base_model.input, outputs=output)

# Compile the model
model.compile(
    optimizer=Adam(learning_rate=LEARNING_RATE),
    loss="categorical_crossentropy",   # Standard loss for multi-class classification
    metrics=["accuracy"]
)

print(f"    ✓ Model compiled with Adam optimizer (lr={LEARNING_RATE})")
print(f"    ✓ Output layer: {NUM_CLASSES} classes with softmax activation")

# ── Print model summary ─────────────────────────────────────
total_params     = model.count_params()
trainable_params = sum(tf.size(w).numpy() for w in model.trainable_weights)
print(f"    ✓ Total parameters    : {total_params:,}")
print(f"    ✓ Trainable parameters: {trainable_params:,}")

# ============================================================
# STEP 3: SET UP TRAINING CALLBACKS
# ============================================================
print("\n[3/5] Setting up training callbacks...")

callbacks = [
    # Stop training early if validation accuracy stops improving
    EarlyStopping(
        monitor="val_accuracy",
        patience=5,              # Wait 5 epochs before stopping
        restore_best_weights=True,
        verbose=1
    ),

    # Save the best model checkpoint during training
    ModelCheckpoint(
        filepath=MODEL_PATH,
        monitor="val_accuracy",
        save_best_only=True,     # Only save when val_accuracy improves
        verbose=1
    ),

    # Reduce learning rate when validation loss plateaus
    ReduceLROnPlateau(
        monitor="val_loss",
        factor=0.3,              # Reduce lr by factor of 0.3
        patience=3,              # Wait 3 epochs before reducing
        min_lr=1e-7,
        verbose=1
    )
]

print("    ✓ EarlyStopping    (patience=5, monitor=val_accuracy)")
print("    ✓ ModelCheckpoint  (saves best model)")
print("    ✓ ReduceLROnPlateau (patience=3, factor=0.3)")

# ============================================================
# STEP 4: TRAIN THE MODEL
# ============================================================
print(f"\n[4/5] Training model for up to {EPOCHS} epochs...")
print("-" * 60)

history = model.fit(
    train_generator,
    steps_per_epoch=train_generator.samples // BATCH_SIZE,
    epochs=EPOCHS,
    validation_data=val_generator,
    validation_steps=val_generator.samples // BATCH_SIZE,
    callbacks=callbacks
)

print("-" * 60)
print("    ✓ Training complete!")

# ── Print final results ─────────────────────────────────────
final_train_acc = history.history["accuracy"][-1]
final_val_acc   = history.history["val_accuracy"][-1]
best_val_acc    = max(history.history["val_accuracy"])

print(f"\n    📊 Final Training Accuracy   : {final_train_acc * 100:.2f}%")
print(f"    📊 Final Validation Accuracy : {final_val_acc * 100:.2f}%")
print(f"    🏆 Best Validation Accuracy  : {best_val_acc * 100:.2f}%")
print(f"\n    ✓ Best model saved to: {MODEL_PATH}")

# ============================================================
# STEP 5: PLOT AND SAVE TRAINING GRAPHS
# ============================================================
print("\n[5/5] Generating training graphs...")

epochs_range = range(1, len(history.history["accuracy"]) + 1)

# ── Accuracy Plot ───────────────────────────────────────────
plt.figure(figsize=(10, 6))
plt.plot(epochs_range, history.history["accuracy"],
         "b-o", label="Training Accuracy", linewidth=2, markersize=5)
plt.plot(epochs_range, history.history["val_accuracy"],
         "g-o", label="Validation Accuracy", linewidth=2, markersize=5)
plt.title("Model Accuracy Over Training Epochs", fontsize=16, fontweight="bold")
plt.xlabel("Epoch", fontsize=12)
plt.ylabel("Accuracy", fontsize=12)
plt.legend(fontsize=11)
plt.grid(True, linestyle="--", alpha=0.7)
plt.tight_layout()
plt.savefig(ACCURACY_PLOT, dpi=150, bbox_inches="tight")
plt.close()
print(f"    ✓ Accuracy plot saved: {ACCURACY_PLOT}")

# ── Loss Plot ───────────────────────────────────────────────
plt.figure(figsize=(10, 6))
plt.plot(epochs_range, history.history["loss"],
         "r-o", label="Training Loss", linewidth=2, markersize=5)
plt.plot(epochs_range, history.history["val_loss"],
         "m-o", label="Validation Loss", linewidth=2, markersize=5)
plt.title("Model Loss Over Training Epochs", fontsize=16, fontweight="bold")
plt.xlabel("Epoch", fontsize=12)
plt.ylabel("Loss", fontsize=12)
plt.legend(fontsize=11)
plt.grid(True, linestyle="--", alpha=0.7)
plt.tight_layout()
plt.savefig(LOSS_PLOT, dpi=150, bbox_inches="tight")
plt.close()
print(f"    ✓ Loss plot saved    : {LOSS_PLOT}")

print("\n" + "=" * 60)
print("   🌿 Training Complete! Model is ready.")
print("=" * 60)
print(f"\n   Next step: Run  python app.py  to start the web app.")
