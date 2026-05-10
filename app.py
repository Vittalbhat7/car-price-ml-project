import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("car_price_model.pkl")

# Title
st.title("🚗 Car Price Prediction")

st.write("Enter car details below")

# Inputs
brand = st.selectbox(
    "Brand",
    ["Hyundai", "Maruti", "Honda", "Toyota", "Others"]
)

model_name = st.selectbox(
    "Model",
    ["Others"]
)

seller_type = st.selectbox(
    "Seller Type",
    ["Dealer", "Individual"]
)

fuel_type = st.selectbox(
    "Fuel Type",
    ["Petrol", "Diesel", "CNG", "LPG"]
)

transmission_type = st.selectbox(
    "Transmission",
    ["Manual", "Automatic"]
)

vehicle_age = st.number_input(
    "Vehicle Age",
    min_value=0,
    max_value=30,
    value=5
)

km_driven = st.number_input(
    "KM Driven",
    min_value=0,
    value=40000
)

mileage = st.number_input(
    "Mileage",
    min_value=0.0,
    value=18.0
)

engine = st.number_input(
    "Engine CC",
    min_value=500,
    value=1200
)

max_power = st.number_input(
    "Max Power",
    min_value=20.0,
    value=80.0
)

seats = st.number_input(
    "Seats",
    min_value=2,
    max_value=10,
    value=5
)

# Predict button
if st.button("Predict Price"):

    input_data = pd.DataFrame({
        'brand': [brand],
        'model': [model_name],
        'seller_type': [seller_type],
        'fuel_type': [fuel_type],
        'transmission_type': [transmission_type],
        'vehicle_age': [vehicle_age],
        'km_driven': [km_driven],
        'mileage': [mileage],
        'engine': [engine],
        'max_power': [max_power],
        'seats': [seats]
    })

    prediction = model.predict(input_data)

    st.success(f"Estimated Car Price: ₹ {prediction[0]:,.2f}")