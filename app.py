
import streamlit as st
import numpy as np
import joblib

# Load the trained model
model = joblib.load("models/best_iris_model.pkl")

# Page settings
st.set_page_config(
    page_title="Iris Flower Prediction",
    page_icon="🌸"
)

# App title
st.title("🌸 Iris Flower Species Prediction")

st.write(
    "Enter the flower measurements below "
    "to predict its species."
)

# User inputs
sepal_length = st.number_input(
    "Sepal Length (cm)", min_value=0.0, value=5.1
)

sepal_width = st.number_input(
    "Sepal Width (cm)", min_value=0.0, value=3.5
)

petal_length = st.number_input(
    "Petal Length (cm)", min_value=0.0, value=1.4
)

petal_width = st.number_input(
    "Petal Width (cm)", min_value=0.0, value=0.2
)

# Prediction button
if st.button("Predict Flower Species"):

    input_data = np.array([[
        sepal_length,
        sepal_width,
        petal_length,
        petal_width
    ]])

    prediction = model.predict(input_data)

    species_names = [
        "Setosa",
        "Versicolor",
        "Virginica"
    ]

    predicted_species = species_names[int(prediction[0])]

    st.success(
        f"Predicted Flower Species: {predicted_species}"
    )

    st.balloons()
