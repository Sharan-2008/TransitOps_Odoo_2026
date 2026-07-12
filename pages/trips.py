import streamlit as st

from services.trip_services import (create_trip,get_trips,get_available_vehicles,get_available_drivers,dispatch_trip,complete_trip)


st.title("Trip Management")

vehicles = get_available_vehicles()
drivers = get_available_drivers()

st.subheader("Create Trip")

if not vehicles:
    st.warning("No available vehicles.")

elif not drivers:
    st.warning("No available drivers.")

else:
    vehicle_options = {f"{vehicle['reg_no']} - {vehicle['vname']}": vehicle for vehicle in vehicles}
    driver_options = {f"{driver['dname']} - {driver['lic_no']}": driver for driver in drivers}
    with st.form("create_trip_form"):
        source = st.text_input("Source")
        destination = st.text_input("Destination")
        selected_vehicle_label = st.selectbox("Vehicle",vehicle_options.keys())
        selected_driver_label = st.selectbox("Driver",driver_options.keys())
        cargo_weight = st.number_input("Cargo Weight (kg)",min_value=0.0)
        distance = st.number_input("Planned Distance (km)",min_value=0.0)
        revenue = st.number_input("Expected Revenue (₹)",min_value=0.0)
        submitted = st.form_submit_button("Create Trip")

    if submitted:
        selected_vehicle = vehicle_options[selected_vehicle_label]
        selected_driver = driver_options[selected_driver_label]

        if not source.strip() or not destination.strip():
            st.error("Source and Destination are required.")

        elif cargo_weight <= 0 or distance <= 0:
            st.error("Cargo Weight and Distance must be greater than 0.")

        elif cargo_weight > float(selected_vehicle["max_cap"]):
            st.error("Cargo weight exceeds vehicle maximum capacity.")

        else:
            try:
                create_trip(
                    source.strip(),
                    destination.strip(),
                    selected_vehicle["vehicle_id"],
                    selected_driver["driver_id"],
                    cargo_weight,
                    distance,
                    revenue
                )

                st.success("Trip created successfully.")

            except Exception as e:
                st.error(f"Unable to create trip: {e}")


st.subheader("Trips")

trips = get_trips()

if trips:
    st.dataframe(trips, use_container_width=True)
else:
    st.info("No trips created yet.")

st.subheader("Dispatch Trip")

draft_trips = [
    trip for trip in trips
    if trip["status"] == "Draft"
]

if draft_trips:
    trip_options = {f"Trip {trip['trip_id']} - {trip['source']} to {trip['destination']}": trip["trip_id"]
        for trip in draft_trips
    }
    selected_trip = st.selectbox("Select Draft Trip",trip_options.keys())

    if st.button("Dispatch Trip"):
        success = dispatch_trip(trip_options[selected_trip])
        if success:
            st.success("Trip dispatched successfully.")
            st.rerun()
        else:
            st.error("Unable to dispatch trip.")

else:
    st.info("No draft trips available for dispatch.")

st.subheader("Complete Trip")

dispatched_trips = [
    trip for trip in trips
    if trip["status"] == "Dispatched"
]

if dispatched_trips:
    complete_options = {f"Trip {trip['trip_id']} - {trip['source']} to {trip['destination']}": trip
        for trip in dispatched_trips
    }
    selected_complete_label = st.selectbox("Select Dispatched Trip",complete_options.keys())
    selected_complete_trip = complete_options[selected_complete_label]
    end_odometer = st.number_input(
        "Final Odometer (km)",
        min_value=float(selected_complete_trip["start_odometer"]),
        value=float(selected_complete_trip["start_odometer"])
    )

    if st.button("Complete Trip"):
        success = complete_trip(selected_complete_trip["trip_id"],end_odometer)
        if success:
            st.success("Trip completed successfully.")
            st.rerun()
        else:
            st.error("Unable to complete trip.")
else:
    st.info("No dispatched trips available for completion.")