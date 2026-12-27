import pandas as pd
import streamlit as st

st.set_page_config(page_title="Personel Planlama", page_icon="🚢", layout="wide")

st.title("Personel Planlama")
st.caption("İskelet sürüm. Veritabanı bağlantısı henüz kurulmadı.")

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
