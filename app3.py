import streamlit as st
st.title("make a simple calculator app")
num1 = st.number_input("Enter first number")
num2 = st.number_input("Enter second number")
operation = st.selectbox("choose operation", ["add", "substract", "multiply", "division"])
if st.button("calculator"):
    if operation == "add":
        result = num1 + num2
    elif operation == "substract":
        result = num1 - num2
    elif operation == "multiply":
        result = num1 * num2
    elif operation == "division":
        result = num1 / num2
    else:
        result = "error:division by zero "
    st.write(f"the result is:{result}")
