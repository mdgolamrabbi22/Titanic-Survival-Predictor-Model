import streamlit as st
import joblib
import pandas as pd

model = joblib.load("titanic_model.pkl")

st.title("Titanic Survival Predictor")

pclass = st.selectbox("Passenger Class", [1, 2, 3])
sex = st.selectbox("Sex", ["female", "male"])
age = st.slider("Age", 0, 80, 30)
sibsp = st.number_input("Siblings/Spouse aboard", 0, 8, 0)
parch = st.number_input("Parents/Children aboard", 0, 6, 0)
fare = st.number_input("Fare", 0.0, 520.0, 32.0)
embarked = st.selectbox("Embarked", ["C", "Q", "S"])

if st.button("Predict"):
    row = pd.DataFrame([{
        "pclass": pclass,
        "sex": {"female": 0, "male": 1}[sex],
        "age": age,
        "sibsp": sibsp,
        "parch": parch,
        "fare": fare,
        "embarked": {"C": 0, "Q": 1, "S": 2}[embarked],
    }])
    pred = model.predict(row)[0]
    prob = model.predict_proba(row)[0][1]
    if pred == 1:
        st.success(f"Survive korbe ({prob:.0%} chance)")
    else:
        st.error(f"Survive korbe na ({prob:.0%} chance)")
