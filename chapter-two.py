import streamlit as st

st.title("Chai Maker App")
if st.button("Make Chai"):
    st.success("Your chai is being brewed!")

add_masala = st.checkbox("Add Masala")

if(add_masala):
    st.write("Masala added to your chai!")

tea_type = st.radio("Pick your chai base:", ["Milk", "Water", "Green Tea", "Black Tea"])
st.text(f"You selected: {tea_type}")

flavour = st.selectbox("Choose a flavour:", ["Ginger", "Cardamom", "Clove", "Cinnamon"])
st.write(f"You selected: {flavour}")

sugar = st.slider("How many spoons of sugar?", 0, 5, 1)
st.write(f"You selected {sugar} spoons of sugar.")

cups = st.number_input("How many cups", min_value=1, max_value=10, step=1)
st.write(f"You want {cups} cups of chai.")

name = st.text_input("Enter your name:")
if name:
    st.write(f"Thanks {name} for ordering! your chai will be ready soon!")

dob = st.date_input("Enter your date of birth:")
st.write(f"Selected dob: {dob}")