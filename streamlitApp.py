import streamlit as st
import pandas as pd

st.title("What's on your mind today?")
input_text = st.text_input("Ask anything")

name = st.text_input("Enter your name:")
if st.button("Greet"):
   st.success(f"Hello,{name}")

upload_file = st.file_uploader("upload a csv", type='csv')
if upload_file:
   df = pd.read_csv(upload_file)
   st.dataframe(df)

st.header("This is header")
st.subheader("This is subheader")
st.markdown("**Bold**,*Italic*,'code',[Link](https://streamlit.io)")

st.text_input("What's your name?")
st.text_area("Write something...")
st.number_input("Pick a number", min_value=0, max_value=100)
st.slider("Choose a range", 0, 100)
st.selectbox("Select a fruit", ["Apple", "Banana", "Mango"]) 
st.multiselect("Choose toppings", ["Cheese", "Tomato", "Olives"])
st.radio("Pick one", ["Option A", "Option B"])
st.checkbox("I agree to the terms")

option = st.radio("Choose view",["Show Chart", "Show Table"])
if option == "Show Chart":
   st.write("Chart would appear here")

with st.form("login_form"):
   username = st.text_input("Username")
   password = st.text_input("Password", type="password")
   submitted = st.form_submit_button("Logic")

st.image("https://share.google/kyxMrQsBEd0zwoYTr" ,caption="Myimage")
st.video("https://youtu.be/x2juH8lbtgM?si=shhv4QJDKYx-Qf5S")

