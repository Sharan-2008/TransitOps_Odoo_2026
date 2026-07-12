import streamlit as st

from database.db import create_database, create_tables
from services.auth_services import authenticate_user

create_database()
create_tables()

st.set_page_config(page_title="TransitOps",page_icon="🚚",layout="wide")

if "user" not in st.session_state:
    st.session_state.user = None
if st.session_state.user is None:
    st.markdown(
        """
        <style>
        [data-testid="stSidebar"] {
            display: none;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    left, center, right = st.columns([1, 1.5, 1])

    with center:
        st.title("🚚 TransitOps")
        st.caption("Smart Transport Operations Platform")
        st.subheader("Login")

        with st.form("login_form"):
            email = st.text_input("Email")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button(
                "Login",
                use_container_width=True
            )

        if submitted:
            user = authenticate_user(email.strip(), password)

            if user:
                st.session_state.user = user
                st.rerun()
            else:
                st.error("Invalid email or password.")

    st.stop()

# LOGGED-IN AREA

user = st.session_state.user

with st.sidebar:
    st.write(f"Logged in as **{user['username']}**")
    st.caption(user["role"])

    if st.button("Logout"):
        st.session_state.clear()
        st.rerun()


role = user["role"]

if role == "Fleet Manager":
    pages = {
        "Operations": [
            st.Page("pages/vehicles.py", title="Vehicles"),
            st.Page("pages/drivers.py", title="Drivers"),
            st.Page("pages/trips.py", title="Trips"),
            st.Page("pages/maintenance.py", title="Maintenance"),
        ],
        "Reports": [
            st.Page("pages/analytics.py", title="Analytics"),
        ],
    }

elif role == "Financial Analyst":
    pages = {
        "Finance & Reports": [
            st.Page("pages/finance.py", title="Fuel & Expenses"),
            st.Page("pages/analytics.py", title="Analytics"),
        ],
    }

elif role == "Driver":
    pages = {
        "Driver Portal": [
            st.Page("pages/trips.py", title="Trips"),
        ],
    }

pg = st.navigation(pages)
pg.run()
