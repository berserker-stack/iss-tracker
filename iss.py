import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Live ISS Tracker", layout="wide")
st.title("Real-Time ISS Tracker")
st.write("Fetching live coordinates from open space data APIs")

try: 
    response = requests.get("http://api.open-notify.org/iss-now.json")
    data = response.json()

    lat = float(data["iss_position"]["latitude"])
    lon = float(data["iss_position"]["longitude"])
    timestamp = data["timestamp"]

    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Latitude", value = lat)
    with col2:
        st.metric(label="Longitude", value = lon)

    map_data = pd.DataFrame({"latitude": [lat], "longitude": [lon]})

    st.subheader("Current Location on Earth")
    st.map(map_data, zoom = 2)

    if st.button("Refresh Location"):
        st.rerun()

except Exception as e:
    st.error(f"Error fetching data: {e}")