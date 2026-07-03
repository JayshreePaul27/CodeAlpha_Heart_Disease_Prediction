import streamlit as st
import joblib
import numpy as np

# Load the model
model = joblib.load("model/heart_disease_model.pkl")

st.title("❤️ Heart Disease Prediction System")
st.write("Enter patient details below")

age = st.number_input("Age", min_value=1, max_value=120, value=50)
sex = st.selectbox("Sex", ["Female", "Male"])
cp = st.number_input("Chest Pain Type (0-3)", min_value=0, max_value=3)
trestbps = st.number_input("Resting Blood Pressure", value=120)
chol = st.number_input("Cholesterol", value=200)
fbs = st.selectbox("Fasting Blood Sugar >120", ["No", "Yes"])
restecg = st.number_input("Rest ECG (0-2)", min_value=0, max_value=2)
thalach = st.number_input("Maximum Heart Rate", value=150)
exang = st.selectbox("Exercise Induced Angina", ["No", "Yes"])
oldpeak = st.number_input("Oldpeak", value=1.0)
slope = st.number_input("Slope (0-2)", min_value=0, max_value=2)
ca = st.number_input("Major Vessels (0-3)", min_value=0, max_value=3)
thal = st.number_input("Thal (0-3)", min_value=0, max_value=3)

sex = 1 if sex == "Male" else 0
fbs = 1 if fbs == "Yes" else 0
exang = 1 if exang == "Yes" else 0

if st.button("Predict"):
    features = np.array([[age, sex, cp, trestbps, chol, fbs,
                          restecg, thalach, exang,
                          oldpeak, slope, ca, thal]])

    prediction = model.predict(features)

    if prediction[0] == 1:
        st.error("❤️ The person is likely to have Heart Disease.")
    else:
        st.success("💚 The person is not likely to have Heart Disease.")