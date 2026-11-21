import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Home Price Estimator", page_icon="🏠")


@st.cache_resource
def load_artifact():
    return joblib.load("streamlitmodel.joblib")


artifact = load_artifact()
model = artifact["model"]
features = artifact["features"]
typical_error = artifact["mdape"]

st.title("Home Price Estimator")

living_area = st.number_input("Living area (sq ft)", min_value=300, max_value=20000, value=1800, step=50)
beds = st.number_input("Bedrooms", min_value=1, max_value=12, value=3, step=1)
lot_size = st.number_input("Lot size (sq ft)", min_value=500, max_value=2000000, value=8500, step=500)
baths = st.number_input("Bathrooms", min_value=1, max_value=12, value=3, step=1)

if st.button("Predict price", type="primary"):
    row = pd.DataFrame([{
        "logLivingArea": np.log(living_area),
        "logLotSizeSquareFeet": np.log(lot_size),
        "BedroomsTotal": beds,
        "BathroomsTotalInteger": baths,
    }])[features]                                  

    price = float(np.exp(model.predict(row))[0])   

    st.metric("Estimated price", f"${price:,.0f}")

    low = price * (1 - typical_error / 100)
    high = price * (1 + typical_error / 100)
    st.write(f"Typical error is about ±{typical_error:.0f}%, so a rough range is "f"${low:,.0f} to ${high:,.0f}.")
