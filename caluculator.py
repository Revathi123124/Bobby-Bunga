import streamlit as st

st.title("Calculator")

st.write("Enter two numbers to add:")

num1 = st.number_input("First number", value=0.0)
num2 = st.number_input("Second number", value=0.0)

if st.button("Add"):
    result = num1 + num2
    st.markdown(f"<h3 style='color:red'>Result: {result}</h3>", unsafe_allow_html=True)
