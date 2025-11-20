# app.py
import pandas as pd
import streamlit as st

from backend.ai_client import ask_dashboard_ai


# ---------- Config de la page ----------
st.set_page_config(
    page_title="Dashboard augmenté",
    layout="wide",
)

st.title("📊 Dashboard augmenté par l’IA")


# ---------- Chargement des données ----------
@st.cache_data
def load_data():
    df = pd.read_csv("data/ventes.csv", parse_dates=["date"])
    return df


df = load_data()


# ---------- Sidebar : filtres ----------
st.sidebar.header("Filtres")
produits = ["Tous"] + sorted(df["produit"].unique().tolist())
regions = ["Toutes"] + sorted(df["region"].unique().tolist())

produit_sel = st.sidebar.selectbox("Produit", produits)
region_sel = st.sidebar.selectbox("Région", regions)

df_filtered = df.copy()
if produit_sel != "Tous":
    df_filtered = df_filtered[df_filtered["produit"] == produit_sel]
if region_sel != "Toutes":
    df_filtered = df_filtered[df_filtered["region"] == region_sel]


# ---------- KPIs & graphique ----------
col1, col2 = st.columns([2, 3])

with col1:
    st.subheader("KPIs")

    ca_total = df_filtered["ca"].sum()
    qte_total = df_filtered["quantite"].sum()
    ca_moyen = df_filtered["ca"].mean()

    st.metric("Chiffre d'affaires total", f"{ca_total:,.0f} €".replace(",", " "))
    st.metric("Quantité totale vendue", f"{qte_total:,.0f}".replace(",", " "))
    st.metric("CA moyen par ligne", f"{ca_moyen:,.0f} €".replace(",", " "))

with col2:
    st.subheader("Évolution du CA")
    df_chart = (
        df_filtered.groupby("date")["ca"]
        .sum()
        .reset_index()
        .sort_values("date")
    )
    st.line_chart(df_chart, x="date", y="ca")


st.markdown("---")


# ---------- Préparation du contexte pour l'IA ----------
# On convertit un résumé des données filtrées en texte
resume_contexte = (
    f"Données filtrées - Produit : {produit_sel}, Région : {region_sel}. "
    f"Nombre de lignes : {len(df_filtered)}. "
    f"CA total : {ca_total:.0f} €, Quantité totale : {qte_total:.0f}."
)


# ---------- Gestion de l'historique de chat ----------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []  # liste de dicts {"role": ..., "content": ...}


# ---------- Interface de chat ----------
st.subheader("💬 Assistant IA du dashboard")

# Affichage de l'historique
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Zone de saisie utilisateur
user_input = st.chat_input("Pose une question sur le dashboard ou les chiffres...")

if user_input:
    # On ajoute la question dans l'historique
    st.session_state.chat_history.append({"role": "user", "content": user_input})

    # Appel à l'API interne (fonction Python)
    ai_response = ask_dashboard_ai(
        question=user_input,
        context=resume_contexte,
        history=st.session_state.chat_history[:-1],  # historique sans la dernière question
    )

    # On ajoute la réponse
    st.session_state.chat_history.append({"role": "assistant", "content": ai_response})

    # On ré-affiche le dernier échange immédiatement
    with st.chat_message("assistant"):
        st.markdown(ai_response)
