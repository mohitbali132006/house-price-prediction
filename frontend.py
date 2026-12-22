import requests
import streamlit as st

API_URL = "http://localhost:8000/predict"

st.title("House Price Predictor")
st.markdown("Enter the block details below to predict the median house value:")

# Input fields matching input.csv
longitude = st.number_input(
    "Longitude",
    min_value=-180.0,
    max_value=180.0,
    value=-118.46,
    format="%.4f",
)
latitude = st.number_input(
    "Latitude",
    min_value=-90.0,
    max_value=90.0,
    value=34.22,
    format="%.4f",
)
housing_median_age = st.number_input(
    "Housing Median Age (years)",
    min_value=1,
    max_value=100,
    value=28,
    step=1,
)
total_rooms = st.number_input(
    "Total Rooms",
    min_value=1,
    value=2160,
    step=1,
)
total_bedrooms = st.number_input(
    "Total Bedrooms",
    min_value=1.0,
    value=442.0,
    step=1.0,
)
population = st.number_input(
    "Population",
    min_value=1,
    value=1173,
    step=1,
)
households = st.number_input(
    "Households",
    min_value=1,
    value=416,
    step=1,
)
median_income = st.number_input(
    "Median Income (in $10,000s)",
    min_value=0.1,
    value=3.5132,
    format="%.4f",
)
ocean_proximity = st.selectbox(
    "Ocean Proximity",
    options=["<1H OCEAN", "NEAR OCEAN", "NEAR BAY", "INLAND", "ISLAND"],
)

if st.button("Predict House Price"):
    input_data = {
        "longitude": longitude,
        "latitude": latitude,
        "housing_median_age": housing_median_age,
        "total_rooms": total_rooms,
        "total_bedrooms": total_bedrooms,
        "population": population,
        "households": households,
        "median_income": median_income,
        "ocean_proximity": ocean_proximity,
    }

    try:
        response = requests.post(API_URL, json=input_data)
        result = response.json()

        if response.status_code == 200:
            predicted_price = result["predicted_median_house_value"]
            st.success(f"Predicted House Price: **${predicted_price:,.2f}**")
        else:
            st.error(f"API Error ({response.status_code}): {result}")
    except requests.exceptions.ConnectionError:
        st.error("Could not connect to the FastAPI server. Make sure it is running on port 8000.")