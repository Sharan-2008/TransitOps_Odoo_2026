import streamlit as st
from datetime import date

from services.trip_services import get_trips
from services.finance_services import (add_fuel_log,get_fuel_logs,add_expense,get_expenses)

st.title("Fuel & Expense Management")

trips = get_trips()

completed_trips = [trip for trip in trips if trip["status"] == "Completed"]
if not completed_trips:
    st.warning("No completed trips available for fuel or expense entry.")
else:
    trip_options = {f"Trip {trip['trip_id']} - {trip['source']} to {trip['destination']}": trip
        for trip in completed_trips
    }

    st.subheader("Add Fuel Log")
    with st.form("fuel_form"):
        selected_fuel_trip_label = st.selectbox("Trip",trip_options.keys())
        fuel_date = st.date_input("Fuel Date",value=date.today())
        fuel_quantity = st.number_input("Fuel Quantity (Litres)",min_value=0.0)
        fuel_cost = st.number_input("Fuel Cost (₹)",min_value=0.0)
        fuel_submitted = st.form_submit_button("Add Fuel Log")
        
    if fuel_submitted:
        selected_trip = trip_options[selected_fuel_trip_label]

        if fuel_quantity <= 0 or fuel_cost <= 0:
            st.error("Fuel Quantity and Fuel Cost must be greater than 0.")
        else:
            try:
                add_fuel_log(
                    selected_trip["vehicle_id"],
                    selected_trip["trip_id"],
                    fuel_date,
                    fuel_quantity,
                    fuel_cost
                )
                st.success("Fuel log added successfully.")
                st.rerun()

            except Exception as e:
                st.error(f"Unable to add fuel log: {e}")


    st.subheader("Add Expense")

    with st.form("expense_form"):
        selected_expense_trip_label = st.selectbox("Trip",trip_options.keys(),key="expense_trip")
        expense_type = st.selectbox("Expense Type",["Toll", "Parking", "Permit", "Other"])
        amount = st.number_input("Amount (₹)",min_value=0.0)
        expense_date = st.date_input("Expense Date",value=date.today())
        description = st.text_area("Description")
        expense_submitted = st.form_submit_button("Add Expense")

    if expense_submitted:
        selected_trip = trip_options[selected_expense_trip_label]

        if amount <= 0:
            st.error("Expense amount must be greater than 0.")
        else:
            try:
                add_expense(
                    selected_trip["trip_id"],
                    selected_trip["vehicle_id"],
                    expense_type,
                    amount,
                    expense_date,
                    description.strip()
                )
                st.success("Expense added successfully.")
                st.rerun()

            except Exception as e:
                st.error(f"Unable to add expense: {e}")


st.subheader("Fuel Logs")

fuel_logs = get_fuel_logs()

if fuel_logs:
    st.dataframe(fuel_logs, use_container_width=True)
else:
    st.info("No fuel logs recorded.")


st.subheader("Expenses")

expenses = get_expenses()

if expenses:
    st.dataframe(expenses, use_container_width=True)
else:
    st.info("No expenses recorded.")