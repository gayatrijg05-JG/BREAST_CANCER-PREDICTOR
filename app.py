import streamlit as st
import pickle 
import pandas as pd

model = pickle.load(open('model.pkl', 'rb'))
feature_list = pickle.load(open('feature.pkl', 'rb'))

st.title("🩺 Breast Cancer Prediction")
st.write("Enter the cell nucleus measurements below to predict the diagnosis.")

radius_mean = st.number_input("Radius Mean", 0.0, 30.0, 14.0)
texture_mean = st.number_input("Texture Mean", 0.0, 40.0, 19.0)
perimeter_mean = st.number_input("Perimeter Mean", 0.0, 200.0, 92.0)
area_mean = st.number_input("Area Mean", 0.0, 2500.0, 655.0)
smoothness_mean = st.number_input("Smoothness Mean", 0.0, 0.2, 0.096)
compactness_mean = st.number_input("Compactness Mean", 0.0, 0.5, 0.104)
concavity_mean = st.number_input("Concavity Mean", 0.0, 0.5, 0.088)
concave_points_mean = st.number_input("Concave Points Mean", 0.0, 0.3, 0.048)
symmetry_mean = st.number_input("Symmetry Mean", 0.0, 0.5, 0.181)
fractal_dimension_mean = st.number_input("Fractal Dimension Mean", 0.0, 0.2, 0.063)


if st.button("Predict"):
    data = {
        'radius_mean': radius_mean,
        'texture_mean': texture_mean,
        'perimeter_mean': perimeter_mean,
        'area_mean': area_mean,
        'smoothness_mean': smoothness_mean,
        'compactness_mean': compactness_mean,
        'concavity_mean': concavity_mean,
        'concave points_mean': concave_points_mean,
        'symmetry_mean': symmetry_mean,
        'fractal_dimension_mean': fractal_dimension_mean
    }

    input_df = pd.DataFrame([data])[feature_list]
    prediction = model.predict(input_df)[0]
    prob = model.predict_proba(input_df)[0]

    if prediction == 1:
        st.error(f"Prediction: Malignant ⚠️ (probability: {prob[1]*100:.1f}%)")
    else:
        st.success(f"Prediction: Benign ✅ (probability: {prob[0]*100:.1f}%)")