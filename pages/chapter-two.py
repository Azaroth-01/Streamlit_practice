import streamlit as st

st.title("Chai maker app")


masala=st.checkbox("masala")

if masala:
    st.success("masala added")

teaType=st.radio("pick your choice",["milk","water","honey"]) 


st.write(f"type has been selected {teaType}")


flavour=st.selectbox("choose flavour",["adrak","kesar","tulsi","none"])

st.write(f"flavour has been chose as {flavour}")

sugar=st.slider("sugar level",0,5)

st.number_input("how many cups",min_value=1,max_value=10,step=1)

name=st.text_input("enter your name")

if name:
    st.write(f"your chai is on the way {name}")

dob=st.date_input("select your dob")
st.write(f"dob is {dob}")


if st.button("make chai"):
    st.success("Good work")
