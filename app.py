import streamlit as st
import joblib
import pandas as pd

# Load model
model = joblib.load("california_rf_model.pkl")

st.title("California House Price Prediction App")
st.write("Enter values to predict house price.")

# Collect inputs
MedInc = st.number_input("Median Income")
HouseAge = st.number_input("House Age")
AveRooms = st.number_input("Average Rooms")
AveBedrms = st.number_input("Average Bedrooms")
Population = st.number_input("Population")
AveOccup = st.number_input("Average Occupancy")
Latitude = st.number_input("Latitude")
Longitude = st.number_input("Longitude")

# When predict button is clicked
if st.button("Predict"):
    input_data = {
        "MedInc": MedInc,
        "HouseAge": HouseAge,
        "AveRooms": AveRooms,
        "AveBedrms": AveBedrms,
        "Population": Population,
        "AveOccup": AveOccup,
        "Latitude": Latitude,
        "Longitude": Longitude
    }
    df = pd.DataFrame([input_data])
    prediction = model.predict(df)[0]
    st.success(f"Predicted House Value: ${prediction * 100000:.2f}")