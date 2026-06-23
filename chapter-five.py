import streamlit as st
import requests

st.title("Live Currency Converter")
amount = st.number_input("Enter the amount in INR", min_value=1)

target = st.selectbox("Covert to currency:", ["USD", "EUR", "GBP", "JPY"])

if st.button("Convert"):
    url = "https://api.frankfurter.app/latest?from=INR"

    response = requests.get(url)
    print(response.status_code)
    print(response.text)

    if response.status_code == 200:
        data = response.json()
        rate = data["rates"][target]
        converted = rate * amount
        st.success(f"{amount} INR is equal to {converted:.2f} {target}")
    else:
        st.error("Failed to fetch exchange rates. Please try again later.")