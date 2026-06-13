import streamlit as st

st.title("Chai Taste Poll")

col1, col2 = st.columns(2);
with col1:
    
    st.header("Masala chai")
    st.image("https://i.pinimg.com/originals/fc/c8/00/fcc80030fa5fd37d93469e06b3380dd7.png", width=200)
    vote1 = st.button("Vote Masala Chai")

with col2:
    st.header("Adrak Chai")
    st.image("https://tse1.mm.bing.net/th/id/OIP.afxABroOr7sELns21y_uQgHaHa?pid=Api&P=0&h=180", width=200)
    vote2 = st.button("Vote Adrak Chai")

if vote1:
    st.success("Thanks for voting Masala Chai")
elif vote2:
    st.success("Thanks for voting Adrak Chai")

name = st.sidebar.text_input("Enter your name")
tea = st.sidebar.selectbox("Choose your Chai", ["Masala Chai", "Adrak Chai"])

st.write(f"{name} loves {tea}")

with st.expander("Show instructions for making Chai"):
    st.write("""
    1. Boil water in a pot.
    2. Add tea leaves and spices (like cardamom, cinnamon, ginger).
    3. Let it simmer for a few minutes.
    4. Add milk and sugar to taste.
    5. Strain the tea into cups and serve hot.
    """)

st.markdown("### Rate your experience")
st.markdown('> Blockquote ')