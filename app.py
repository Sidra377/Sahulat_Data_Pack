import streamlit as st
import pandas as pd

st.set_page_config(page_title="Sahulat Dashboard")

st.title("🚀 Sahulat - Dashboard")
st.write("Data Cleaning Project")

# Data Load Karna
customers = pd.read_csv("customers_clean.csv")
bookings = pd.read_csv("bookings_clean.csv")
payments = pd.read_csv("payments_clean.csv")

# Upar 3 Dabbe - Total Numbers
col1, col2, col3 = st.columns(3)
col1.metric("Total Customers", len(customers))
col2.metric("Total Bookings", len(bookings))
col3.metric("Total Payments", len(payments))

st.divider()

# Chart 1
st.subheader("1. Area Wise Bookings")
st.image("chart1_area_bookings.png")

# Chart 2
st.subheader("2. Payment Method")
st.image("chart2_payments.png")

# Chart 3
st.subheader("3. Bookings Over Time")
st.image("chart3_bookings_time.png")

# Neeche Table
st.divider()
st.subheader("Clean Customers Data")
st.dataframe(customers)

st.success("Dashboard Ready!")