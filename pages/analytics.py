import streamlit as st
import pandas as pd

from services.analytics_services import (get_dashboard_metrics,get_vehicle_analytics)
from services.analytics_services import get_dashboard_metrics


st.title("TransitOps Dashboard")

metrics = get_dashboard_metrics()

col1, col2, col3 = st.columns(3)

col1.metric("Total Vehicles", metrics["total_vehicles"])
col2.metric("Available Vehicles", metrics["available_vehicles"])
col3.metric("Vehicles On Trip", metrics["on_trip_vehicles"])

col4, col5, col6 = st.columns(3)

col4.metric("Vehicles In Shop", metrics["in_shop_vehicles"])
col5.metric("Active Trips", metrics["active_trips"])
col6.metric("Completed Trips", metrics["completed_trips"])

st.divider()
st.subheader("Fleet Analytics")

analytics = get_vehicle_analytics()

analytics = get_vehicle_analytics()

if analytics:
    df = pd.DataFrame(analytics)

    display_df = df[
        [
            "reg_no",
            "vname",
            "total_revenue",
            "fuel_efficiency",
            "operational_cost",
            "roi"
        ]
    ].copy()

    display_df.columns = [
        "Registration Number",
        "Vehicle",
        "Total Revenue (₹)",
        "Fuel Efficiency (km/L)",
        "Operational Cost (₹)",
        "ROI (%)"
    ]

    st.dataframe(display_df, use_container_width=True)

    st.subheader("Operational Cost by Vehicle")

    chart_data = display_df.set_index("Registration Number")["Operational Cost (₹)"]
    st.bar_chart(chart_data)

    csv = display_df.to_csv(index=False)

    st.download_button("Download Analytics Report (CSV)",data=csv,file_name="transitops_analytics_report.csv",mime="text/csv")

else:
    st.info("No vehicle analytics data available.")

