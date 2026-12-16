import streamlit as st

from src.ui.base_layout import style_background_dashboard, style_base_layout

from src.components.header import header_dashboard


def teacher_screen_login():
    c1, c2 = st.columns(2, vertical_alignment="center", gap="xxlarge")
    with c1:
        header_dashboard()
    with c2:
        st.button("Go back to home", type="secondary", key="loginbackbtn", shortcut="control+backspace")
        st.session_state['login_type'] = None
    st.header("Login using password", text_alignment="center")
    st.space()
    st.space()

    st.text_input("Enter username", placeholder="gunjan")
    st.text_input("Enter password", type="password", placeholder="Enter password")


def teacher_screen_register():
        c1, c2 = st.columns(2, vertical_alignment="center", gap="xxlarge")
    with c1:
        header_dashboard()
    with c2:
        st.button("Go back to home", type="secondary", key="loginbackbtn", shortcut="control+backspace")
        st.session_state['login_type'] = None
    with st.form("teacher_register_form"):
        name = st.text_input("Full name")
        email = st.text_input("Email")
        subject = st.text_input("Subject")
        submitted = st.form_submit_button("Register")

    if submitted:
        if name and email and subject:
            st.success("Teacher profile registered successfully.")
        else:
            st.error("Please fill in all fields.")


def teacher_screen():
    style_background_dashboard()
    style_base_layout()

    login_type = st.session_state.get("teacher_login_type", "login")
    if login_type == "login":
        teacher_screen_login()
    else:
        teacher_screen_register()


    