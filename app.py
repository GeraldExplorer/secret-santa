
import streamlit as st

# Récupération des données confidentielles
tirage = st.secrets["tirage"]
codes = st.secrets["codes"]

participants = list(tirage.keys())

# Interface graphique
st.title("🎄 Secret Santa 🎄")

st.write("Découvre à qui tu vas offrir un cadeau !")

nom = st.selectbox("Qui es-tu ?", participants)

code = st.text_input("Ton code personnel", type="password")

if st.button("Découvrir mon tirage"):
    if code == codes[nom]:
        st.success("🎁 Tu offres un cadeau à : " + tirage[nom])
        st.write("🤫 Garde le secret !")
    else:
        st.error("Code incorrect")