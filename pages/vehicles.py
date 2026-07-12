import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st 
from services.vehicle_services import add_vehicle, get_vehicles

st.title("Vehicle Registry")
st.write("Register and manage fleet vehicles.")

st.subheader("Register a New vehicle")

with st.form("add_vehicle_form"):
    reg_no = st.text_input("Registration Number")
    vname = st.text_input("Vehicle Name")
    v_type = st.selectbox("Vehicle Type", ["Truck", "Van", "Car", "Bus", "Other"])
    max_cap = st.number_input("Maximum Load Capacity (kg)", min_value=0.0)
    odometer = st.number_input("Odometer Reading (km)", min_value=0.0)
    acq_cost = st.number_input("Acquisition Cost (₹)", min_value=0.0)
    
    submitted = st.form_submit_button("Register Vehicle")

if submitted:
    if not reg_no.strip() or not vname.strip():
        st.error("Registration Number and Vehicle Name are required.")
    elif max_cap <= 0:
        st.error("Maximum Load Capacity must be greater than 0.")
    elif acq_cost <= 0:
        st.error("Acquisition Cost must be greater than 0.")
    else:
        try:
            add_vehicle(
                reg_no.strip().upper(),
                vname.strip(),
                v_type,
                max_cap,
                odometer,
                acq_cost
            )
            st.success("Vehicle registered successfully.")
        except Exception as e:
            if "Duplicate entry" in str(e):
                st.error("A vehicle with this registration number already exists.")
            else:
                st.error(f"Error registering vehicle: {e}")
                
st.subheader("Fleet Vehicles")

vehicles = get_vehicles()

if vehicles:
    st.dataframe(vehicles, use_container_width=True)
else:
    st.info("No vehicles registered yet.")
  