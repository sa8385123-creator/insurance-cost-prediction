import streamlit as st
import requests

st.set_page_config(page_title="Insurance Cost Predictor", layout="centered")

st.title("🏥 Insurance Cost Predictor")
st.write("Enter patient details below to estimate medical insurance charges.")

st.divider()

col1, col2 = st.columns(2)

with col1:
    age = st.slider("Age", min_value=18, max_value=64, value=30)
    bmi = st.slider("BMI", min_value=10.0, max_value=60.0, value=25.0)
    children = st.slider("Number of Children", min_value=0, max_value=10, value=0)

with col2:
    sex = st.selectbox("Sex", ["male", "female"])
    smoker = st.selectbox("Smoker", ["yes", "no"])
    region = st.selectbox("Region", ["southwest", "southeast", "northwest", "northeast"])

st.divider()

if st.button("Predict", use_container_width=True):
    input_data = {
        "age": age,
        "sex": sex,
        "bmi": bmi,
        "children": children,
        "smoker": smoker,
        "region": region
    }

    with st.spinner("Calculating estimate..."):
        response = requests.post("http://127.0.0.1:8000/predict", json=input_data)

    if response.status_code == 200:
        result = response.json()
        st.metric(label="Estimated Insurance Charges", value=f"${result['predicted_charges']:.2f}")
    else:
        st.error("Something went wrong with the prediction.")