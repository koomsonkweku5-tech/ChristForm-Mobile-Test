import streamlit as st

st.set_page_config(
    page_title="Mobile Test",
    layout="centered"
)

st.title("Mobile Connectivity Test")
st.success("Connection successful!")

if st.button("Test interaction"):
    st.success("Your phone is working correctly.")
