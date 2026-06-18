import streamlit as st;
import pandas as pd;

st.title("Chai Sales Dashboard");
file = st.file_uploader("Upload you csv file", type=["csv"]);

if file:
    df = pd.read_csv(file)
    st.subheader("Data Preview")
    st.dataframe(df)   #shows the data in a table format

if file:
    st.subheader("Summary Stats")
    st.write(df.describe())  #summaises the data

if file:
    categories = df['main_category'].unique()    #return arr of unique values in marks column
    selected_cat = st.selectbox("Filter by categories", categories)
    filtered_data = df[df["main_category"] == selected_cat]
    st.dataframe(filtered_data)  
    
