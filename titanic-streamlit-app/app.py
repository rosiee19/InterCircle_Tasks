from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

FEATURES = ["pclass", "sex", "age", "fare"]  # same order as training
MODEL_PATH = Path(__file__).parent / "model.joblib"
CLASS_NAMES = {1: "1st class", 2: "2nd class", 3: "3rd class"}

st.set_page_config(page_title="Titanic Survival Predictor", page_icon="🚢")


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


st.title("🚢 Titanic Survival Predictor")
st.write("Enter passenger details and see what the model estimates.")

try:
    model = load_model()
except FileNotFoundError:
    st.error("Model file not found. Run train_model.py to create model.joblib.")
    st.stop()
except Exception:
    st.error("The model could not be loaded. Check the package versions in requirements.txt.")
    st.stop()

left, right = st.columns(2)
with left:
    pclass = st.selectbox("Ticket class", [1, 2, 3], index=2, format_func=CLASS_NAMES.get)
    sex = st.radio("Sex", ["female", "male"], horizontal=True)
with right:
    age = st.slider("Age (years)", 1, 80, 30)
    fare = st.slider("Fare paid (£)", 0, 512, 30)

if st.button("Predict", type="primary", use_container_width=True):
    row = pd.DataFrame([[pclass, int(sex == "female"), age, fare]], columns=FEATURES)
    try:
        chance = float(model.predict_proba(row)[0][1])
    except ValueError:
        st.error("These inputs could not be processed. Please check them and try again.")
        st.stop()

    st.metric("Estimated chance of survival", f"{chance:.0%}")
    st.progress(chance)
    if chance >= 0.5:
        st.success("Model prediction: Survived")
    else:
        st.warning("Model prediction: Did not survive")

st.divider()
st.caption(
    "Decision Tree (max depth 4) trained on the Titanic passenger data from seaborn. "
    "Test accuracy 79.7%. An educational example, not advice."
)
