import pandas as pd
import streamlit as st
from supabase import create_client

st.set_page_config(page_title="Personel Planlama", page_icon="🚢", layout="wide")


@st.cache_resource
def get_client():
    return create_client(st.secrets["supabase"]["url"], st.secrets["supabase"]["key"])


def login_screen():
    st.title("Personel Planlama")
    st.caption("Devam etmek için giriş yapın.")
    with st.form("login"):
        email = st.text_input("E-posta")
        password = st.text_input("Şifre", type="password")
        submitted = st.form_submit_button("Giriş yap", type="primary")
    if submitted:
        try:
            res = get_client().auth.sign_in_with_password({"email": email, "password": password})
            st.session_state["session"] = res.session
            st.session_state["user_email"] = res.user.email
            st.rerun()
        except Exception:
            st.error("E-posta veya şifre hatalı.")


def sign_out():
    try:
        get_client().auth.sign_out()
    except Exception:
        pass
    st.session_state.clear()
    st.rerun()


if "session" not in st.session_state:
    login_screen()
    st.stop()

client = get_client()
client.auth.set_session(st.session_state["session"].access_token, st.session_state["session"].refresh_token)

with st.sidebar:
    st.write(f"Giriş: {st.session_state.get('user_email', '')}")
    if st.button("Çıkış yap"):
        sign_out()

st.title("Personel Planlama")
tabs = st.tabs(["Personel", "İzin", "Atama", "Haftalık plan", "8-5"])
with tabs[0]:
    st.info("Personel ekranı sonraki adımda eklenecek.")
with tabs[1]:
    st.info("İzin ekranı sonraki adımda eklenecek.")
with tabs[2]:
    st.info("Atama ekranı sonraki adımda eklenecek.")
with tabs[3]:
    st.info("Haftalık plan sonraki adımda eklenecek.")
with tabs[4]:
    st.info("8-5 listesi sonraki adımda eklenecek.")
