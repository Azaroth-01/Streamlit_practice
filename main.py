import streamlit as st

from auth import signup,login


if"user" not in st.session_state:
    st.session_state.user=None


menu = st.sidebar.radio("Menu", ["Home", "Sign Up", "Login", "Logout"])
if menu=="Home":
    st.title("Home")

    if st.session_state.user:
        st.success(f"Welcome {st.session_state.user['name']} 👋")
    else:
        st.info("Please login or sign up.")


elif menu == "Sign Up":
    with st.form("signup_form"):
        st.subheader("Create an account")
        name = st.text_input("Name")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Sign Up")
        if submit:
            ok, msg = signup(name, email, password)
            if ok:
                st.success(msg)
            else:
                st.error(msg)

elif menu == "Login":
    with st.form("login_form"):
        st.subheader("Login")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login")
        if submit:
            ok, result = login(email, password)
            if ok:
                st.session_state.user = result
                st.success(f"Welcome back {result['name']}")
            else:
                st.error(result)

elif menu == "Logout":
    st.session_state.user = None
    st.info("You have logged out.")
             