import streamlit as st

# Page config
st.set_page_config(
    page_title="Delivery Delay Calculator",
    layout="centered"
)

st.title("Delivery Delay Calculator")

st.markdown(
    "This application calculates **delivery delay (in days)** "
    "based on planned and actual lead time."
)

# ---------------- Inputs (Middle, Dropdown) ----------------
st.subheader("Input Parameters")

# Dropdown values (days)
day_options = list(range(0, 31))  # 0 to 30 days

planned_lead_time = st.selectbox(
    "Planned Lead Time (Days)",
    day_options,
    index=0
)

actual_lead_time = st.selectbox(
    "Actual Lead Time (Days)",
    day_options,
    index=0
)

# ---------------- Button ----------------
calculate = st.button("Calculate Delay Status")

# ---------------- Output ----------------
if calculate:
    delivery_delay = actual_lead_time - planned_lead_time

    st.subheader("Result")
    st.metric(
        label="Delivery Delay (Days)",
        value=delivery_delay
    )