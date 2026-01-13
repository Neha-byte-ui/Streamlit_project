import streamlit as st
st.title ("some basic command like slider button ect")
age = st.slider("Enter your age", 1, 100)
city = st.selectbox("choose your city",["delhi", "mumbai", "pune", "bangalore"])
if st.button("show details"):
    st.write("age", age)
    st.write("city", city)

