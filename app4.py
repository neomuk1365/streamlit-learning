import streamlit as st
import pandas as pd
st.title("Stock Market Dashboard 📈")
st.divider()

col1, col2, col3, col4 = st.columns(4)

col1.metric(label="TCS", value="₹3,850", delta="₹+45")
col2.metric(label="Infosys", value="₹1,450", delta="-₹30")
col3.metric(label="Wipro", value="₹520", delta="₹+12")
col4.metric(label="Nifty 50", value="21,500", delta="+200")
# now we will learn about data frame
#creating data using dictionary 
#data={"name":[v1,v2,v3...,vn],
# "name2":[v1,v2,v3,...,vn]
#}
#'''
data={
        "Company":["TCS","INFOSYS","WIPRO","HCL","Nifty 50"],
        "Price (₹)":[3850,1450,520,1680,21500],
        "Change (₹)":[+45,-30,+12,+8,+200],
        "Change (%)":[1.18,-2.03,2.36,0.48,0.94]

}
#pd.Dataframe(data) here Dataframe is from pandas 
df=pd.DataFrame(data)
# st.dataframe here is from streamlit
#st.dataframe(df)
#st.dataframe(df, hide_index=True)
# st.dataframe(
#     df,
#     hide_index=True, #index hatao
#     width=800, #table ki width
#     height=250, #table ki height
# )
# Bahut chota
st.dataframe(df, hide_index=True, width=800, height=230)