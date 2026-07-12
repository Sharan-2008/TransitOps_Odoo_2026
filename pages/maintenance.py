import streamlit as st
from datetime import date

from services.vehicle_services import get_vehicles
from services.maintenance_services import (
    add_maintenance,
    get_maintenance_logs,
    complete_maintenance
)

st.title("Maintenance Management")

vehicles = get_vehicles()

available_vehicles = [
    vehicle for vehicle in vehicles
    if vehicle["status"] == "Available"
]

st.subheader("Schedule Maintenance")

if available_vehicles:
    vehicle_options = {
        f"{vehicle['reg_no']} - {vehicle['vname']}": vehicle
        for vehicle in available_vehicles
    }

    with st.form("maintenance_form"):
        selected_vehicle_label = st.selectbox(
            "Vehicle",
            vehicle_options.keys()
        )

        maintenance_type = st.selectbox(
            "Maintenance Type",
            ["Routine Service", "Repair", "Tyre Service", "Inspection", "Other"]
        )

        description = st.text_area("Description")

        maintenance_cost = st.number_input(
            "Maintenance Cost (₹)",
            min_value=0.0
        )

        start_date = st.date_input(
            "Start Date",
            value=date.today()
        )

        submitted = st.form_submit_button("Schedule Maintenance")

    if submitted:
        selected_vehicle = vehicle_options[selected_vehicle_label]

        try:
            add_maintenance(
                selected_vehicle["vehicle_id"],
                maintenance_type,
                description.strip(),
                maintenance_cost,
                start_date
            )

            st.success("Maintenance scheduled successfully.")
            st.rerun()

        except Exception as e:
            st.error(f"Unable to schedule maintenance: {e}")

else:
    st.info("No available vehicles for maintenance.")


st.subheader("Maintenance Logs")

logs = get_maintenance_logs()

if logs:
    st.dataframe(logs, use_container_width=True)
else:
    st.info("No maintenance records found.")


st.subheader("Complete Maintenance")

active_logs = [
    log for log in logs
    if log["status"] == "Active"
]

if active_logs:
    maintenance_options = {
        f"{log['reg_no']} - {log['maintenance_type']}": log
        for log in active_logs
    }

    selected_log_label = st.selectbox(
        "Select Active Maintenance",
        maintenance_options.keys()
    )

    selected_log = maintenance_options[selected_log_label]

    end_date = st.date_input(
        "Completion Date",
        value=date.today()
    )

    if st.button("Complete Maintenance"):
        if end_date < selected_log["start_date"]:
            st.error("Completion date cannot be before start date.")
        else:
            success = complete_maintenance(
                selected_log["maintenance_log_id"],
                end_date
            )

            if success:
                st.success("Maintenance completed successfully.")
                st.rerun()
            else:
                st.error("Unable to complete maintenance.")
else:
    st.info("No active maintenance records.")