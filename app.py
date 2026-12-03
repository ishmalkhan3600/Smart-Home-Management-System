
import streamlit as st

st.set_page_config(
    page_title="Smart Home Management System",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 Smart Home Management System")
st.write("Welcome to your Smart Home Dashboard!")

st.subheader("Home Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Rooms", "4")
col2.metric("Connected Devices", "8")
col3.metric("Energy Usage", "0 kWh")

st.divider()

st.subheader("Room Management")

room = st.selectbox(
    "Select Room",
    ["Living Room", "Bedroom", "Kitchen", "Bathroom"]
)

st.write("Selected Room:", room)

st.subheader("Device Controls")

light = st.toggle("Light ON/OFF")
fan = st.toggle("Fan ON/OFF")
ac = st.toggle("Air Conditioner ON/OFF")

st.write("Light:", "ON" if light else "OFF")
st.write("Fan:", "ON" if fan else "OFF")
st.write("AC:", "ON" if ac else "OFF")

st.success("Smart Home System is Running!")
