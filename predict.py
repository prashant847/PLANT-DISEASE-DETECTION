# ============================================================
# predict.py
# ============================================================
# Purpose: Load the trained model and predict the plant disease
#          from a given image.
#
# Usage (standalone test):
#   python predict.py path/to/leaf_image.jpg
#
# Used by: app.py (Flask backend calls predict_disease())
# ============================================================

import os
import sys
import json
import numpy as np
from PIL import Image
import tensorflow as tf

# ── Paths to model files ────────────────────────────────────
MODEL_PATH       = os.path.join("models", "plant_disease_model.keras")
CLASS_NAMES_PATH = os.path.join("models", "class_names.json")

# ── Image input size expected by MobileNetV2 ────────────────
IMAGE_SIZE = (224, 224)

# ── Global variables (loaded once, reused for all predictions)
_model       = None
_class_names = None


def load_model():
    """
    Load the trained model and class names from disk.
    Models are loaded once and cached in global variables
    to avoid reloading on every prediction (much faster).
    """
    global _model, _class_names

    # Only load if not already loaded
    if _model is None:
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(
                f"Model file not found: {MODEL_PATH}\n"
                "Please run  python train.py  first to train the model."
            )
        print("[predict] Loading trained model...")
        _model = tf.keras.models.load_model(MODEL_PATH)
        print("[predict] Model loaded successfully.")

    if _class_names is None:
        if not os.path.exists(CLASS_NAMES_PATH):
            raise FileNotFoundError(
                f"Class names file not found: {CLASS_NAMES_PATH}\n"
                "Please run  python train.py  first."
            )
        with open(CLASS_NAMES_PATH, "r") as f:
            _class_names = json.load(f)
        print(f"[predict] Loaded {len(_class_names)} class names.")

    return _model, _class_names


def preprocess_image(image_path_or_pil):
    """
    Preprocess an image for MobileNetV2 prediction.

    Args:
        image_path_or_pil: Either a file path (str) or a PIL Image object

    Returns:
        numpy array of shape (1, 224, 224, 3) ready for model.predict()
    """
    # Accept both a file path and a PIL Image object
    if isinstance(image_path_or_pil, str):
        img = Image.open(image_path_or_pil)
    else:
        img = image_path_or_pil

    # Convert to RGB (handles RGBA, grayscale, etc.)
    img = img.convert("RGB")

    # Resize to MobileNetV2 input size
    img = img.resize(IMAGE_SIZE, Image.LANCZOS)

    # Convert PIL Image to numpy array
    img_array = np.array(img, dtype=np.float32)

    # Normalize pixel values from [0, 255] to [0.0, 1.0]
    img_array = img_array / 255.0

    # Add batch dimension: (224, 224, 3) → (1, 224, 224, 3)
    img_array = np.expand_dims(img_array, axis=0)

    return img_array


def predict_disease(image_path_or_pil):
    """
    Predict the plant disease from a given image.

    Args:
        image_path_or_pil: Either a file path (str) or a PIL Image object

    Returns:
        dict with keys:
            - class_name   (str): Raw class label, e.g. 'Tomato_Early_blight_leaf'
            - plant_name   (str): e.g. 'Tomato'
            - disease_name (str): e.g. 'Early Blight'
            - confidence   (float): Confidence percentage, e.g. 94.7
            - all_probs    (dict): All class probabilities (for debugging)
    """
    # Load model and class names (cached after first call)
    model, class_names = load_model()

    # Preprocess the image
    img_array = preprocess_image(image_path_or_pil)

    # Run prediction — returns array of shape (1, NUM_CLASSES)
    predictions = model.predict(img_array, verbose=0)

    # Get the index of the highest confidence class
    predicted_index = int(np.argmax(predictions[0]))

    # Get the confidence score (0.0 to 1.0)
    confidence_raw = float(predictions[0][predicted_index])

    # Convert to percentage (0.0 to 100.0)
    confidence_pct = round(confidence_raw * 100, 2)

    # Get the class name from our class names list
    class_name = class_names[predicted_index]

    # ── Parse Plant Name and Disease Name from class_name ───
    # Class name format: "Plant_Disease_words" or "Plant_leaf" for healthy
    parts = class_name.split("_")

    # The first word is always the plant name
    plant_name = parts[0].capitalize()

    # Build the disease name from remaining parts
    remaining = parts[1:]
    if "leaf" in remaining and len(remaining) == 1:
        # e.g., "Apple_leaf" → Healthy Apple
        disease_name = "Healthy"
    elif remaining and remaining[-1] == "leaf":
        # e.g., "Tomato_Early_blight_leaf" → Early Blight
        disease_name = " ".join(remaining[:-1]).replace("_", " ").title()
    else:
        # e.g., "Apple_Scab_Leaf" → Apple Scab
        disease_name = " ".join(remaining).replace("_", " ").title()

    # Build probability dict for all classes (for debugging)
    all_probs = {
        class_names[i]: round(float(predictions[0][i]) * 100, 2)
        for i in range(len(class_names))
    }

    return {
        "class_name":   class_name,
        "plant_name":   plant_name,
        "disease_name": disease_name,
        "confidence":   confidence_pct,
        "all_probs":    all_probs
    }


# ── Standalone test ─────────────────────────────────────────
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python predict.py <path_to_image>")
        print("Example: python predict.py test_leaf.jpg")
        sys.exit(1)

    image_path = sys.argv[1]

    if not os.path.exists(image_path):
        print(f"Error: Image file not found: {image_path}")
        sys.exit(1)

    print(f"\nPredicting disease for: {image_path}")
    print("-" * 40)

    result = predict_disease(image_path)

    print(f"Plant Name  : {result['plant_name']}")
    print(f"Disease     : {result['disease_name']}")
    print(f"Confidence  : {result['confidence']}%")
    print(f"Class Label : {result['class_name']}")
