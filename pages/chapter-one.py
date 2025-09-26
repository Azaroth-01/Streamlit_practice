import streamlit as st


st.title("WELCOME")
st.subheader("Choose the programming language of yiour choice")

options=["C++","Java","C#","JS","Perl"]

st.text("Here are the options")

chosen=st.selectbox(f"Your otion language",options)

st.write(f"Your favourite language is {chosen}")


st.success("CHOSEN!!")