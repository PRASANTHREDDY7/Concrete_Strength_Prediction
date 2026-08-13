import streamlit as st
import pandas as pd
import numpy as np 
import pickle
with open("Concrete_model.pkl", "rb") as file:
    model = pickle.load(file)
st.set_page_config(
    page_title="Concrete Strength Predictor",
    page_icon="🏗️",
    layout="centered"
)
st.title("🏗️ Concrete Strength Predictor")
st.write(
    "Enter the concrete mixture information below to predict "
    "the compressive strength."
)

st.divider()
cement = st.number_input(
    "Cement",
    min_value=0.0,
    value=250.0,
    step=1.0
)
slag = st.number_input(
    "Slag",
    min_value=0.0,
    value=100.0,
    step=1.0
)
ash = st.number_input(
    "Ash",
    min_value=0.0,
    value=50.0,
    step=1.0
)
water = st.number_input(
    "Water",
    min_value=0.0,
    value=180.0,
    step=1.0
)
superplastic = st.number_input(
    "Superplastic",
    min_value=0.0,
    value=5.0,
    step=0.1
)
coarseagg = st.number_input(
    "Coarse Aggregate",
    min_value=0.0,
    value=1000.0,
    step=1.0
)
fineagg = st.number_input(
    "Fine Aggregate",
    min_value=0.0,
    value=700.0,
    step=1.0
)
age = st.number_input(
    "Age (days)",
    min_value=1,
    value=28,
    step=1
)
if st.button("Predict Strength", type="primary"):
    input_data = pd.DataFrame({
        "cement": [cement],
        "slag": [slag],
        "ash": [ash],
        "water": [water],
        "superplastic": [superplastic],
        "coarseagg": [coarseagg],
        "fineagg": [fineagg],
        "age":[np.log1p(age)]
    })
    prediction = model.predict(input_data)
    st.success(
        f"Predicted Concrete Strength: {prediction[0]:.2f} MPa"
    )