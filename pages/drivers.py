import streamlit as st
from services.driver_services import add_driver, get_drivers


st.title("Driver Management")
st.write("Register and manage fleet drivers.")

st.subheader("Register Driver")

with st.form("add_driver_form"):
    dname = st.text_input("Driver Name")
    lic_no = st.text_input("License Number")
    lic_category = st.selectbox(
        "License Category",
        ["LMV", "HMV", "Transport", "Other"]
    )
    lic_exp = st.date_input("License Expiry Date")
    mob_no = st.text_input("Mobile Number")
    safety_score = st.number_input(
        "Safety Score",
        min_value=0.0,
        max_value=100.0,
        value=100.0
    )

    submitted = st.form_submit_button("Register Driver")


if submitted:
    if not dname.strip() or not lic_no.strip() or not mob_no.strip():
        st.error("Name, License Number and Mobile Number are required.")

    elif len(mob_no.strip()) != 10 or not mob_no.strip().isdigit():
        st.error("Enter a valid 10-digit mobile number.")

    else:
        try:
            add_driver(
                dname.strip(),
                lic_no.strip().upper(),
                lic_category,
                lic_exp,
                mob_no.strip(),
                safety_score
            )

            st.success("Driver registered successfully.")

        except Exception as e:
            if "Duplicate entry" in str(e):
                st.error("A driver with this license number already exists.")
            else:
                st.error(f"Unable to register driver.")


st.subheader("Fleet Drivers")

drivers = get_drivers()

if drivers:
    st.dataframe(drivers, use_container_width=True)
else:
    st.info("No drivers registered yet.")