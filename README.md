# 🌿 AI Plant Disease Detection System

A complete AI-powered web application that detects plant diseases from leaf images using **MobileNetV2 Transfer Learning** and **Flask**.

---

## 📁 Project Structure

```
PLANT DISEASE DETECTION/
│
├── app.py               ← Flask web server (backend)
├── train.py             ← Model training script
├── predict.py           ← Prediction logic
├── disease_info.py      ← Disease information database
├── requirements.txt     ← Python dependencies
│
├── plantdoc_dataset/    ← Dataset (already present)
│   ├── train/           ← Training images (28 folders)
│   └── test/            ← Validation images (28 folders)
│
├── models/              ← Created after training
│   ├── plant_disease_model.keras
│   ├── class_names.json
│   ├── accuracy_plot.png
│   └── loss_plot.png
│
├── static/
│   ├── style.css        ← Stylesheet
│   └── script.js        ← Frontend JavaScript
│
└── templates/
    └── index.html       ← Single-page HTML frontend
```

---

## 🦠 Supported Plant Diseases (28 Classes)

| Plant       | Conditions Detected                                          |
|-------------|--------------------------------------------------------------|
| Apple       | Healthy, Apple Scab, Rust                                    |
| Bell Pepper | Healthy, Bacterial Leaf Spot                                 |
| Blueberry   | Healthy                                                      |
| Cherry      | Healthy                                                      |
| Corn        | Gray Leaf Spot, Northern Leaf Blight, Common Rust            |
| Grape       | Healthy, Black Rot                                           |
| Peach       | Healthy                                                      |
| Potato      | Early Blight, Late Blight                                    |
| Raspberry   | Healthy                                                      |
| Soybean     | Healthy                                                      |
| Squash      | Powdery Mildew                                               |
| Strawberry  | Healthy                                                      |
| Tomato      | Healthy, Early Blight, Septoria Leaf Spot, Bacterial Spot,  |
|             | Late Blight, Mosaic Virus, Yellow Leaf Curl Virus,           |
|             | Leaf Mold, Spider Mites                                      |

---

## 🤖 Model Architecture

- **Base Model:** MobileNetV2 (pre-trained on ImageNet, frozen)
- **Custom Head:**
  - GlobalAveragePooling2D
  - BatchNormalization
  - Dense(256, relu) + Dropout(0.4)
  - Dense(128, relu) + Dropout(0.2)
  - Dense(28, softmax) ← output layer
- **Optimizer:** Adam (lr=0.001)
- **Loss:** Categorical Crossentropy
- **Input Size:** 224 × 224 × 3

---

## ⚙️ Setup & Installation

### Step 1 — Install Python Dependencies

Open a terminal (Command Prompt or PowerShell) in the project folder and run:

```bash
pip install -r requirements.txt
```

> **Note:** This installs TensorFlow, Flask, Pillow, NumPy, Matplotlib, and Scikit-learn.
> Requires Python 3.9 or higher. TensorFlow installation may take a few minutes.

---

### Step 2 — Train the Model

Run the training script. This will:
- Load images from `plantdoc_dataset/train/` and `plantdoc_dataset/test/`
- Train a MobileNetV2 model for up to 20 epochs
- Save the best model to `models/plant_disease_model.keras`
- Save class names to `models/class_names.json`
- Generate accuracy and loss graphs in `models/`

```bash
python train.py
```

> **Training time:** Approximately 10–30 minutes depending on your hardware.
> A GPU will be much faster than CPU-only training.
> Training will stop early if the validation accuracy stops improving.

You will see output like:

```
============================================================
   Plant Disease Detection — Model Training
============================================================

[1/5] Setting up data generators with augmentation...
    ✓ Found 28 disease classes
    ✓ Training samples   : 2569
    ✓ Validation samples : 824

[2/5] Building MobileNetV2 transfer learning model...
    ✓ MobileNetV2 loaded (all frozen)

[3/5] Setting up training callbacks...

[4/5] Training model for up to 20 epochs...
Epoch 1/20 — loss: 2.45 — accuracy: 0.31 — val_accuracy: 0.48
...
[5/5] Generating training graphs...
    ✓ Accuracy plot saved: models/accuracy_plot.png
    ✓ Loss plot saved    : models/loss_plot.png

   🌿 Training Complete! Model is ready.
============================================================
```

---

### Step 3 — Start the Flask Web Server

```bash
python app.py
```

You will see:

```
============================================================
   🌿 Plant Disease Detection Web App
============================================================
   Starting Flask server...
   Open your browser and go to: http://127.0.0.1:5000
   Press CTRL+C to stop the server.
============================================================
```

---

### Step 4 — Test the Application

1. Open your browser and go to: **http://127.0.0.1:5000**
2. Click on the upload area or drag and drop a leaf image
3. Click **"Predict Disease"**
4. View the results:
   - ✅ **Green banner** = Healthy plant
   - ⚠️ **Red banner** = Disease detected
   - Plant Name, Disease Name, Confidence %
   - Description, Symptoms, Treatment, Prevention Tips

---

## 🖼️ Testing with Sample Images

You can test using any of the images from the dataset:

```bash
# Test the prediction module directly from command line
python predict.py plantdoc_dataset/test/Tomato_Early_blight_leaf/image.jpg
```

Or use any clear photograph of a plant leaf you find online.

**Tips for best results:**
- Use clear, well-lit photos of individual leaves
- Make sure the leaf fills most of the image
- Avoid very dark, blurry, or low-resolution images
- Supported formats: JPG, JPEG, PNG, WEBP, BMP (max 16 MB)

---

## 🛠️ Troubleshooting

| Problem | Solution |
|---------|----------|
| `FileNotFoundError: plant_disease_model.keras` | Run `python train.py` first |
| `ModuleNotFoundError: tensorflow` | Run `pip install -r requirements.txt` |
| Browser shows "Cannot connect to server" | Make sure `python app.py` is running |
| Training is very slow | Use a machine with a GPU, or reduce `BATCH_SIZE` in `train.py` |
| Low accuracy | Train for more epochs by increasing `EPOCHS` in `train.py` |
| Upload error "Invalid file type" | Use JPG, PNG, or WEBP images only |

---

## 📚 Technologies Used

| Component | Technology |
|-----------|-----------|
| Machine Learning | TensorFlow 2.x, Keras |
| Model | MobileNetV2 (Transfer Learning) |
| Backend | Python, Flask |
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| Image Processing | Pillow (PIL), NumPy |
| Visualization | Matplotlib |
| Dataset | PlantDoc (28 disease classes) |

---

*Built for vocational training — AI Plant Disease Detection Project* 🌿
