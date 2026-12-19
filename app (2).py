
import streamlit as st
import pandas as pd
import joblib

st.title("House Price Prediction")
st.write("Enter house details to predict an example price.")

model = joblib.load("house_price_model.pkl")

area = st.number_input("Area (square feet)", 300, 10000, 1200)
bedrooms = st.selectbox("Bedrooms", [1, 2, 3, 4, 5])
bathrooms = st.selectbox("Bathrooms", [1, 2, 3, 4, 5])
age = st.number_input("House age (years)", 0, 100, 5)
parking_text = st.selectbox("Parking available?", ["Yes", "No"])
locality = st.selectbox(
    "Locality",
    ["Miyapur", "Kukatpally", "Madhura Nagar", "Gachibowli", "LB Nagar"]
)

if st.button("Predict House Price"):
    new_house = pd.DataFrame([{
        "area_sqft": area,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "age_years": age,
        "parking": 1 if parking_text == "Yes" else 0,
        "locality": locality
    }])

    price = model.predict(new_house)[0]
    st.success(f"Estimated price: Rs. {price:.2f} lakhs")

    st.caption("Learning demo only: trained on synthetic sample data.")
