import streamlit as st

st.title("HR Automation Dashboard")

st.header("Candidate Information")

name = st.text_input("Candidate Name")
email = st.text_input("Candidate Email")
status = st.selectbox(
    "Candidate Status",
    ["Applied", "Shortlisted", "Completed"]
)

if st.button("Submit"):
    st.success(f"{name} details submitted successfully!")
    st.write("Email:", email)
    st.write("Status:", status)
