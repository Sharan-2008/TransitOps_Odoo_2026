import streamlit as st

from database.db import create_database, create_tables

create_database()
create_tables()

st.title("TransitOps")
st.write("Smart Transport Operations Platform")