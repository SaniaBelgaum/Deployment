import streamlit as st
import pickle

# Load model
model = pickle.load(open("model.pkl", "rb"))

st.title("ML Model Deployment App")

# User input
value = st.number_input("Enter a number")

# Prediction
if st.button("Predict"):
    result = model.predict([[value]])
    st.success(f"Prediction: {result[0]}")