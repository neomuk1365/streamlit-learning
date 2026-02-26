import streamlit as st
# learning column
st.title("Column Experimenmt 🚀")
col1,col2=st.columns(2)
col1.write("left mein hu")
col2.write("right mein hu")
col3,col4,col5,col6=st.columns(4)
col3.write("Hissa 1")
col4.write("Hissa 2")
col5.write("Hissa 3")
col6.write("Hissa 4")

col7,col8=st.columns([3,1])
col7.write("main 3 guna hu")
col8.write("main chota hu")