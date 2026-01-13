import streamlit as st
import google.generativeai as genai

st.title("welcome to my streamlit app")

user_input=st.text_input("ASK ME ANYTHING")

genai.configure(api_key="AIzaSyCo3mmuA7VrG53cf5ydsjG6ExND9rCaie8")

model=genai.GenerativeModel("models/gemini-2.5-flash")

if user_input:
    response=model.generate_content(user_input)
    st.write("response:",response.text)
