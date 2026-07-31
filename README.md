# 🩺 Breast Cancer Prediction

A machine learning web app that predicts whether a breast tumor is **Malignant** or **Benign** based on cell nucleus measurements, built with **Logistic Regression** and deployed using **Streamlit**.

## 🔗 Live Demo
https://breastcancer-predictorr.streamlit.app/

## 📌 Overview
This project uses a Logistic Regression model trained on the **Breast Cancer Wisconsin (Diagnostic) Dataset** to classify tumors based on measurements taken from digitized images of a fine needle aspirate (FNA) of a breast mass.

## 🧠 Model
- **Algorithm:** Logistic Regression (`class_weight='balanced'`)
- **Library:** scikit-learn
- **Accuracy:** ~94%
- **Input features (10 "mean" measurements):**
  - `radius_mean`
  - `texture_mean`
  - `perimeter_mean`
  - `area_mean`
  - `smoothness_mean`
  - `compactness_mean`
  - `concavity_mean`
  - `concave points_mean`
  - `symmetry_mean`
  - `fractal_dimension_mean`
- **Output:** Malignant ⚠️ or Benign ✅, with prediction probability

## 🛠️ Tech Stack
- Python
- pandas, NumPy
- scikit-learn
- Streamlit

## 📁 Project Structure
```
LOGISTIC_REGRESSION/
├── app.py          # Streamlit app
├── model.pkl        # Trained Logistic Regression model
├── feature.pkl       # List of feature columns used by the model
└── requirements.txt   # Python dependencies
```

## 🚀 Running Locally

1. Clone this repository
   ```bash
   git clone https://github.com/gayatrijg05-JG/BREAST_CANCER-PRDICTOR.git
   cd BREAST_CANCER-PREDICTOR
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Run the app
   ```bash
   streamlit run app.py
   ```

4. Open `http://localhost:8501` in your browser

## ☁️ Deployment
This app is deployed on **Streamlit Community Cloud**. Any push to the `main` branch automatically redeploys the live app.

## 📊 Dataset
[Breast Cancer Wisconsin (Diagnostic) Data Set](https://www.kaggle.com/datasets/uciml/breast-cancer-wisconsin-data) — 569 samples, originally 30 features (mean, standard error, and worst values); this project uses the 10 "mean" features for a simplified, user-friendly input form.

## ⚠️ Disclaimer
This tool is built for educational purposes only and is **not intended for real medical diagnosis**. Always consult a qualified healthcare professional for medical advice.

## 👤 Author
[GAYATRI]
