# ============================================================
# app.py
# ============================================================
# Purpose: Flask web server for the Plant Disease Detection app.
#
# Routes:
#   GET  /         → Serves the main HTML page
#   POST /predict  → Accepts image, returns prediction as JSON
#
# Usage:
#   python app.py
#   Then open: http://127.0.0.1:5000
# ============================================================

import os
import io
from flask import Flask, request, jsonify, render_template
from werkzeug.utils import secure_filename
from PIL import Image

# Import our custom prediction and disease info modules
from predict import predict_disease
from disease_info import get_disease_info

# ============================================================
# FLASK APP SETUP
# ============================================================
app = Flask(__name__)

# Secret key for Flask session security (good practice)
app.config["SECRET_KEY"] = "plant-disease-detector-secret-key"

# Maximum upload file size: 16 MB
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024

# Allowed image file extensions
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp", "bmp"}


def allowed_file(filename):
    """
    Check if the uploaded file has an allowed extension.

    Args:
        filename (str): The original filename from the upload

    Returns:
        bool: True if extension is allowed, False otherwise
    """
    return (
        "." in filename and
        filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


# ============================================================
# ROUTES
# ============================================================

@app.route("/")
def index():
    """
    GET /
    Serves the main HTML page (templates/index.html).
    """
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    """
    POST /predict
    Accepts an uploaded image file, runs the plant disease
    prediction model, and returns results as JSON.

    Request:
        multipart/form-data with field 'image'

    Response (JSON):
        {
            "success": true,
            "plant_name": "Tomato",
            "disease_name": "Early Blight",
            "confidence": 94.72,
            "is_healthy": false,
            "description": "...",
            "symptoms": ["...", "..."],
            "treatment": ["...", "..."],
            "prevention": ["...", "..."]
        }

    Error Response (JSON):
        {
            "success": false,
            "error": "Error message here"
        }
    """

    # ── Step 1: Check that an image was included in the request ──
    if "image" not in request.files:
        return jsonify({
            "success": False,
            "error": "No image file was uploaded. Please select an image."
        }), 400

    file = request.files["image"]

    # ── Step 2: Check that a file was actually selected ──────────
    if file.filename == "":
        return jsonify({
            "success": False,
            "error": "No file selected. Please choose a leaf image."
        }), 400

    # ── Step 3: Validate the file extension ──────────────────────
    if not allowed_file(file.filename):
        return jsonify({
            "success": False,
            "error": (
                f"Invalid file type. "
                f"Allowed types: {', '.join(ALLOWED_EXTENSIONS).upper()}"
            )
        }), 400

    # ── Step 4: Read and validate the image ──────────────────────
    try:
        # Read image data into memory (no need to save to disk)
        image_bytes = file.read()
        image = Image.open(io.BytesIO(image_bytes))

        # Verify it's actually a valid image
        image.verify()

        # Re-open after verify (verify() closes the image)
        image = Image.open(io.BytesIO(image_bytes))

    except Exception as e:
        return jsonify({
            "success": False,
            "error": "The uploaded file is not a valid image. Please upload a clear leaf photo."
        }), 400

    # ── Step 5: Run the disease prediction ───────────────────────
    try:
        prediction = predict_disease(image)
    except FileNotFoundError as e:
        # Model not trained yet
        return jsonify({
            "success": False,
            "error": (
                "The AI model has not been trained yet. "
                "Please run  python train.py  first."
            )
        }), 500
    except Exception as e:
        return jsonify({
            "success": False,
            "error": f"Prediction failed: {str(e)}"
        }), 500

    # ── Step 6: Get detailed disease information ──────────────────
    class_name = prediction["class_name"]
    disease_data = get_disease_info(class_name)

    # ── Step 7: Build the final response ─────────────────────────
    response = {
        "success":     True,
        "class_name":  class_name,
        "plant_name":  disease_data.get("plant", prediction["plant_name"]),
        "disease_name": disease_data.get("disease", prediction["disease_name"]),
        "confidence":  prediction["confidence"],
        "is_healthy":  disease_data.get("is_healthy", False),
        "description": disease_data.get("description", ""),
        "symptoms":    disease_data.get("symptoms", []),
        "treatment":   disease_data.get("treatment", []),
        "prevention":  disease_data.get("prevention", [])
    }

    return jsonify(response), 200


# ============================================================
# ERROR HANDLERS
# ============================================================

@app.errorhandler(413)
def too_large(e):
    """Handle file too large error (>16MB)."""
    return jsonify({
        "success": False,
        "error": "File is too large. Maximum allowed size is 16 MB."
    }), 413


@app.errorhandler(404)
def not_found(e):
    """Handle 404 not found."""
    return jsonify({
        "success": False,
        "error": "Page not found."
    }), 404


@app.errorhandler(500)
def server_error(e):
    """Handle 500 internal server errors."""
    return jsonify({
        "success": False,
        "error": "An internal server error occurred. Please try again."
    }), 500


# ============================================================
# RUN THE APP
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("   🌿 Plant Disease Detection Web App")
    print("=" * 60)
    print("   Starting Flask server...")
    print("   Open your browser and go to: http://127.0.0.1:5000")
    print("   Press CTRL+C to stop the server.")
    print("=" * 60)

    # debug=True gives helpful error messages during development
    # Set debug=False for production use
    app.run(debug=True, host="0.0.0.0", port=5000)
