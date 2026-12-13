
import streamlit as st
import joblib
import pandas as pd

# Load the trained model
model = joblib.load("random_forest.pkl")

# Page settings
st.set_page_config(
    page_title="YES Bank Stock Price Prediction",
    page_icon="📈"
)

st.title("YES Bank Stock Price Prediction")

st.write(
    "Machine Learning Based Closing Price Estimation"
)

st.info("Enter the Open, High and Low stock prices.")

# User inputs
open_price = st.number_input(
    "Opening Price", min_value=0.01, value=100.0
)

high_price = st.number_input(
    "Highest Price", min_value=0.01, value=105.0
)

low_price = st.number_input(
    "Lowest Price", min_value=0.01, value=95.0
)

# Prediction
if st.button("Predict Closing Price"):

    if low_price > high_price:
        st.error("Low price cannot be greater than High price.")

    elif not (low_price <= open_price <= high_price):
        st.error("Opening price should be between Low and High.")

    else:
        input_data = pd.DataFrame(
            [[open_price, high_price, low_price]],
            columns=["Open", "High", "Low"]
        )

        prediction = model.predict(input_data)

        st.success(
            f"Estimated Closing Price: ₹{prediction[0]:.2f}"
        )

st.caption(
    "Educational demonstration using historical YES Bank data. "
    "This is not a guarantee of future stock prices."
)
