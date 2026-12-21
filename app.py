import streamlit as st
import joblib
from pathlib import Path


@st.cache_resource
def load_model():
    model_path = Path(__file__).resolve().with_name("phishing_model.pkl")
    return joblib.load(model_path)


model = load_model()

st.title("AI-Based Phishing Email Detection System")

st.write("Enter an email message to check if it is suspicious.")

email = st.text_area("Enter Email Message")

if st.button("Check Email"):
    if email.strip():
        prediction = model.predict([email])

        if prediction[0] == 1:
            st.error("Suspicious Email Detected!")
        else:
            st.success("Legitimate Email Detected!")
    else:
        st.warning("Please enter an email message.")