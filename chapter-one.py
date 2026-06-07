import streamlit as st

st.title("Hello Jyoti")
st.subheader("Welcome to Streamlit")
st.text("This is a simple Streamlit app.")
st.write("Choose your favorite programming language:")

favLang = st.selectbox("Programming Language", ["Python", "JavaScript", "Java", "C++", "Go"])

st.write(f"You selected: {favLang}")
st.success("Thank you for using the app!")