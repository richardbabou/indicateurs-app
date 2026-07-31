import pandas as pd
import plotly.express as px
import streamlit as st

# Configuration de la page
st.set_page_config(
    page_title="BF Pulse - Narrative Dashboard", page_icon="📈", layout="wide"
)

# En-tête & Storytelling
st.title("💡 BF Pulse : Visualisation des Indicateurs Clés")
st.caption(
    "Plateforme d'aide à la décision basée sur des données qualifiées."
)

# Données simulées
data = [
    {
        "Annee": 2021,
        "Indicateur": "Accès Électricité (%)",
        "Valeur": 42.1,
        "Source": "Banque Mondiale",
        "Statut": "✅ Vérifié",
    },
    {
        "Annee": 2022,
        "Indicateur": "Accès Électricité (%)",
        "Valeur": 44.5,
        "Source": "Banque Mondiale",
        "Statut": "✅ Vérifié",
    },
    {
        "Annee": 2023,
        "Indicateur": "Accès Électricité (%)",
        "Valeur": 47.0,
        "Source": "Banque Mondiale",
        "Statut": "✅ Vérifié",
    },
    {
        "Annee": 2021,
        "Indicateur": "Couverture Réseau Mobile (%)",
        "Valeur": 58.0,
        "Source": "ARCEP",
        "Statut": "✅ Vérifié",
    },
    {
        "Annee": 2022,
        "Indicateur": "Couverture Réseau Mobile (%)",
        "Valeur": 62.3,
        "Source": "ARCEP",
        "Statut": "✅ Vérifié",
    },
    {
        "Annee": 2023,
        "Indicateur": "Couverture Réseau Mobile (%)",
        "Valeur": 68.1,
        "Source": "Rapport Interne",
        "Statut": "⚠️ Non vérifié",
    },
]
df = pd.DataFrame(data)

# Navigation par Onglets (Storytelling)
tab1, tab2, tab3 = st.tabs(
    [
        "📌 Vue Synthétique",
        "📊 Évolution & Graphiques",
        "🔍 Recherche & Fiabilité",
    ]
)

# --- ONGLET 1 : SYNTHÈSE ---
with tab1:
    st.subheader("Synthèse Exécutive")
    kpi1, kpi2, kpi3 = st.columns(3)
    kpi1.metric(
        "Taux Moyen Électricité", "47.0%", "+2.5% vs 2022"
    )
    kpi2.metric("Couverture Mobile", "68.1%", "+5.8% vs 2022")
    kpi3.metric("Indicateurs Qualifiés", "83.3%", "5/6 Vérifiés")

    st.info(
        "💡 **Constat clé :** La progression de la couverture réseau est deux fois plus rapide que celle de l'électricité sur la période 2021-2023."
    )

# --- ONGLET 2 : GRAPHIQUES INTERACTIFS ---
with tab2:
    st.subheader("Analyse des Tendances")
    indicateur_choisi = st.selectbox(
        "Sélectionnez un indicateur à analyser :",
        df["Indicateur"].unique(),
    )

    df_filtered = df[df["Indicateur"] == indicateur_choisi]

    fig = px.line(
        df_filtered,
        x="Annee",
        y="Valeur",
        markers=True,
        text="Valeur",
        title=f"Évolution : {indicateur_choisi}",
    )
    fig.update_traces(textposition="top center")
    st.plotly_chart(fig, use_container_width=True)

# --- ONGLET 3 : SEARCH & QUALITÉ DES DONNÉES ---
with tab3:
    st.subheader("Index des Données et Audit de Source")
    recherche = st.text_input("🔍 Recherche rapide (ex: ARCEP, Électricité)...")

    if recherche:
        df_result = df[
            df.apply(
                lambda row: row.astype(str)
                .str.contains(recherche, case=False)
                .any(),
                axis=1,
            )
        ]
    else:
        df_result = df

    st.dataframe(df_result, use_container_width=True)