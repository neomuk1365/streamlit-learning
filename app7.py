import streamlit as st
import pandas as pd

st.title("Stock Market Dashboard 📈")
st.markdown("*Real time India Stock Data*")
st.divider()

# Row 1 — Top Metrics
col1, col2, col3, col4 = st.columns(4)
col1.metric(label="TCS", value="₹3,850", delta="₹+45")
col2.metric(label="Infosys", value="₹1,450", delta="-₹30")
col3.metric(label="Wipro", value="₹520", delta="₹+12")
col4.metric(label="Nifty 50", value="21,500", delta="+200")

st.divider()

# Row 2 — Market Summary
col5, col6 = st.columns(2)
col5.metric(label="Market Cap", value="₹2.5T", delta="+1.2%")
col6.metric(label="Volume", value="45.2M", delta="-3.1%", delta_color="inverse")

st.divider()

# Table — Full Stock Data
st.subheader("📊 All Stocks")

data = {
    "Company": ["TCS", "Infosys", "Wipro", "HCL", "Reliance", "HDFC"],
    "Price (₹)": [3850, 1450, 520, 1680, 2750, 1620],
    "Change (₹)": [45, -30, 12, 8, -15, 22],
    "Change (%)": [1.18, -2.03, 2.36, 0.48, -0.54, 1.37],
    "Volume": ["12.5M", "8.2M", "5.1M", "3.8M", "15.2M", "6.4M"]
}

df = pd.DataFrame(data)
st.dataframe(df, hide_index=True, width=800)