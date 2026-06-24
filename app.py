import streamlit as st
import pandas as pd
import numpy as np
import joblib
import json

# Load model
model = joblib.load('models/bangalore_house_price_model.pkl')

# Load columns
with open('models/columns.json', 'r') as f:
    data_columns = json.load(f)['data_columns']

st.set_page_config(
    page_title="Bangalore House Price Predictor",
    page_icon="🏠",
    layout="centered"
)

st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
    color: white;
}

h1 {
    color: #00E5FF;
    text-align: center;
}

.stNumberInput label,
.stSelectbox label {
    color: white !important;
    font-size: 18px !important;
    font-weight: bold !important;
}

div[data-baseweb="input"] > div {
    background-color: #262730 !important;
    border: 2px solid #00E5FF !important;
    border-radius: 10px !important;
}

div[data-baseweb="select"] > div {
    background-color: #262730 !important;
    border: 2px solid #00E5FF !important;
    border-radius: 10px !important;
}

.stButton > button {
    width: 100%;
    background-color: #00E5FF;
    color: black;
    font-size: 20px;
    font-weight: bold;
    border-radius: 12px;
    height: 55px;
}

.stButton > button:hover {
    background-color: #00B8D4;
    color: white;
}
            input {
    color: white !important;
}

textarea {
    color: white !important;
}

div[data-baseweb="select"] span {
    color: white !important;
}

.stNumberInput input {
    color: white !important;
    -webkit-text-fill-color: white !important;
    font-size: 18px !important;
}

.stSelectbox div {
    color: white !important;
}
input[type="number"] {
    color: white !important;
    -webkit-text-fill-color: white !important;
}

input[type="text"] {
    color: white !important;
    -webkit-text-fill-color: white !important;
}

</style>
""", unsafe_allow_html=True)

# App title
st.title("🏠 Bangalore House Price Prediction")


st.markdown(
    "<h4 style='text-align:center;color:white;'>Enter property details to estimate the house price</h4>",
    unsafe_allow_html=True
)
# User Inputs

total_sqft = st.number_input("Total Square Feet", min_value=300.0, value=1200.0)

bath = st.number_input("Number of Bathrooms", min_value=1, value=2)

balcony = st.number_input("Number of Balconies", min_value=0, value=1)

bhk = st.number_input("BHK", min_value=1, value=2)

locations = data_columns[4:]

location = st.selectbox("Select Location", locations)

# Prediction Button

if st.button("Predict Price"):

    x = np.zeros(len(data_columns))

    x[0] = total_sqft
    x[1] = bath
    x[2] = balcony
    x[3] = bhk

    if location in data_columns:
        loc_index = data_columns.index(location)
        x[loc_index] = 1

    predicted_price = model.predict([x])[0]

    st.markdown(f"""
    <div style="
    background-color:#1E293B;
    padding:20px;
    border-radius:15px;
    border:2px solid #00E5FF;
    text-align:center;
    margin-top:20px;">

    <h3 style="color:#00E5FF;">🏠 Estimated House Price</h3>

    <h1 style="color:white;">
        ₹ {round(predicted_price, 2)} Lakhs
    </h1>

    </div>
    """, unsafe_allow_html=True)
    st.subheader("📋 Property Summary")

    st.write(f"""
    - 📍 Location: {location}
    - 📐 Area: {total_sqft} sqft
    - 🏠 BHK: {bhk}
    - 🚿 Bathrooms: {bath}
    - 🌇 Balconies: {balcony}
    """)
    if predicted_price < 50:
       st.info("🏡 Budget Property")

    elif predicted_price < 100:
       st.info("🏠 Mid-Range Property")

    else:
       st.info("🏛️ Premium Property")

    
st.markdown("""
<hr>

<div style='text-align:center;color:white;'>

Developed with ❤️ by <b>Khushbu Kumari</b><br><br>

🌐 <b>Live Demo App:</b><br>
<a href="https://smart-bangalore-house-price-predictor-bgavmpdkaqblkpmo5xgbng.streamlit.app/" target="_blank">
Click Here to Open Live App
</a>
<br>
            
💻 <b>Source Code:</b><br>
<a href="https://github.com/khushbukumari-dev/smart-bangalore-house-price-predictor" target="_blank">
View Project on GitHub
</a>

</div>
""", unsafe_allow_html=True)