import streamlit as st
import pandas as pd

data = {
    "Company": ["TCS", "Infosys", "Wipro", "HCL"],
    "Price (₹)": [3850, 1450, 520, 1680],
    "Change (%)": [1.18, -2.03, 2.36, 0.48]
}

df = pd.DataFrame(data)

st.subheader("st.dataframe() 👇")
st.dataframe(df, hide_index=True)

st.subheader("st.table() 👇")
st.table(df)