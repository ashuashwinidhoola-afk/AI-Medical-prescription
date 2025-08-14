import streamlit as st
import requests

st.title("AI Medical Prescription Verification")

st.subheader("Enter Patient Details")
age = st.number_input("Age", min_value=0)
weight = st.number_input("Weight (kg)", min_value=0.0)

st.subheader("Enter Medications")
drug = st.text_input("Drug Name")
dose = st.number_input("Dose")
unit = st.selectbox("Unit", ["mg", "g", "ml"])
frequency = st.text_input("Frequency (e.g. BID)")

if st.button("Verify Prescription"):
    payload = {
        "patient": {"age": age, "weight": weight},
        "meds": [{"drug": drug, "dose": dose, "unit": unit, "frequency": frequency}]
    }
    res = requests.post("http://127.0.0.1:8000/verify", json=payload)
    st.write(res.json())
