import streamlit as st


st.title("column maker")

col1, col2 = st.columns(2)

with col1:
    st.header("masala chai")
    st.image("https://images.pexels.com/photos/230483/pexels-photo-230483.jpeg",width=200,caption="masala chai")
    vote1=st.button("vote for masala chai")


with col2:
    st.header("adrak chai")
    st.image("https://images.pexels.com/photos/1493079/pexels-photo-1493079.jpeg",width=200,caption="adrak chai")
    vote2=st.button("voter for adrak chai")

if vote1:
    st.success("voted for masala chai")
elif vote2:
    st.success("voted for adrak chai")   


name=st.sidebar.text_input("enter name")
tea=st.sidebar.selectbox("choose your chai",["masala chai","adral chhai"])

butt=st.sidebar.button("submit")


with st.expander("See tea description"):
    st.write("""
             masala tea is made from infusing indain massalas with lovely lovely tea, 
             
             whereas the adrak chai is made by infusiung the natural aromas with just adrak keeping it simple and neat""")
    st.image("https://images.pexels.com/photos/846080/pexels-photo-846080.jpeg",width=200)

st.write(f"welcome {name} and your chai is getting ready{tea}")

if butt:
    st.success("submission successful")