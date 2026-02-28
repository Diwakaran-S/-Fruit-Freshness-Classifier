# 🍎 Fruit Freshness Classifier

A deep learning-based web application that classifies fruits as **Fresh** or **Rotten** using a Convolutional Neural Network (CNN) built with TensorFlow and deployed via Streamlit.

---

## 📌 Overview

This project uses a CNN model trained on images of fresh and rotten fruits (apples, bananas, and oranges) to predict the freshness of a given fruit image. Users can upload an image through an interactive web interface and get an instant prediction.

---

## 🗂️ Project Structure

```
Fruit Freshness Classifier/
│
├── app.py                  # Streamlit web application
├── train.py                # Model training script
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
│
├── model/
│   └── fruit_model.h5      # Trained CNN model
│
└── dataset/
    ├── train/
    │   ├── freshapples/
    │   ├── freshbanana/
    │   ├── freshoranges/
    │   ├── rottenapples/
    │   ├── rottenbanana/
    │   └── rottenoranges/
    │
    └── test/
        ├── freshapples/
        ├── freshbanana/
        ├── freshoranges/
        ├── rottenapples/
        ├── rottenbanana/
        └── rottenoranges/
```

---

## 🧠 Model Architecture

The CNN model consists of the following layers:

| Layer             | Details                          |
|-------------------|----------------------------------|
| Conv2D            | 32 filters, 3×3, ReLU            |
| MaxPooling2D      | 2×2                              |
| Conv2D            | 64 filters, 3×3, ReLU            |
| MaxPooling2D      | 2×2                              |
| Conv2D            | 128 filters, 3×3, ReLU           |
| MaxPooling2D      | 2×2                              |
| Flatten           | —                                |
| Dense             | 128 units, ReLU                  |
| Dropout           | 0.5                              |
| Dense (Output)    | 1 unit, Sigmoid (Binary)         |

- **Optimizer:** Adam
- **Loss Function:** Binary Crossentropy
- **Input Size:** 128 × 128 × 3
- **Epochs:** 10
- **Batch Size:** 32
- **Validation Split:** 20%

**Data Augmentation** is applied during training:
- Rotation (±20°)
- Zoom (±20%)
- Horizontal Flip

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- pip

### Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd "7 - Fruit Freshness Classifier"
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Run the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

### Retrain the Model (Optional)

If you want to retrain the model with your own dataset:

```bash
python train.py
```

The trained model will be saved to `model/fruit_model.h5`.

---

## 📦 Dependencies

| Package      | Purpose                        |
|--------------|--------------------------------|
| TensorFlow   | Deep learning framework        |
| Streamlit    | Web application interface      |
| NumPy        | Numerical operations           |
| Pillow       | Image processing               |
| Matplotlib   | Plotting and visualization     |

---

## 🎯 How It Works

1. User uploads a fruit image (JPG, PNG, or JPEG) through the Streamlit interface.
2. The image is resized to **128 × 128** pixels and normalized.
3. The pre-trained CNN model predicts the class.
4. The result is displayed as:
   - ✅ **Fresh Fruit** — if the prediction score is ≤ 0.5
   - ❌ **Rotten Fruit** — if the prediction score is > 0.5

---

## 🍇 Supported Fruits

- 🍏 Apples
- 🍌 Bananas
- 🍊 Oranges

---

## 📜 License

This project is for educational purposes.
