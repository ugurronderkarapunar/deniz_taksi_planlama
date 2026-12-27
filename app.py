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


def load(table, order=None):
    q = client.table(table).select("*")
    if order:
        q = q.order(order)
    return pd.DataFrame(q.execute().data or [])


with tabs[0]:
    st.subheader("Personel listesi")
    people = load("people", "ad_soyad")
    st.dataframe(people, use_container_width=True, hide_index=True) if not people.empty else st.info("Henüz personel yok.")
    with st.expander("Yeni personel ekle"):
        with st.form("add_person", clear_on_submit=True):
            c1, c2, c3 = st.columns(3)
            sicil = c1.text_input("Sicil No")
            ad = c2.text_input("Ad Soyad *")
            unvan = c3.text_input("Ünvan")
            c4, c5, c6 = st.columns(3)
            telefon = c4.text_input("Telefon")
            gemi = c5.text_input("Gemi")
            statu = c6.selectbox("Statü", ["", "SABİT", "GÜNLÜK PLANLAMA"])
            adres = st.text_input("Adres")
            if st.form_submit_button("Kaydet", type="primary"):
                if not ad.strip():
                    st.error("Ad Soyad zorunlu.")
                else:
                    client.table("people").insert({
                        "sicil": sicil, "ad_soyad": ad.strip(), "unvan": unvan, "telefon": telefon,
                        "adres": adres, "gemi": gemi, "statu": statu or None,
                    }).execute()
                    st.success("Kaydedildi.")
                    st.rerun()

with tabs[1]:
    st.subheader("İzin kaydı")
    people = load("people", "ad_soyad")
    leaves = load("leaves", "baslangic")
    st.dataframe(leaves, use_container_width=True, hide_index=True) if not leaves.empty else st.info("Henüz izin kaydı yok.")
    with st.expander("Yeni izin ekle"):
        if people.empty:
            st.info("Önce personel ekleyin.")
        else:
            with st.form("add_leave", clear_on_submit=True):
                kisi = st.selectbox("Personel", people["ad_soyad"].tolist())
                c1, c2, c3 = st.columns(3)
                bas = c1.date_input("Başlangıç")
                bit = c2.date_input("Bitiş")
                tur = c3.selectbox("İzin türü", ["Yıllık", "Mazeret", "Rapor", "Diğer", "Ücretsiz"])
                if st.form_submit_button("Kaydet", type="primary"):
                    if bit < bas:
                        st.error("Bitiş tarihi başlangıçtan önce olamaz.")
                    else:
                        client.table("leaves").insert({
                            "ad_soyad": kisi, "baslangic": str(bas), "bitis": str(bit), "izin_turu": tur,
                        }).execute()
                        st.success("İzin kaydedildi.")
                        st.rerun()

with tabs[2]:
    st.info("Atama ekranı bir sonraki adımda eklenecek.")
with tabs[3]:
    st.info("Haftalık plan bir sonraki adımda eklenecek.")
with tabs[4]:
    st.info("8-5 listesi bir sonraki adımda eklenecek.")
