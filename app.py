import pandas as pd
import streamlit as st


# 1. Configuration de la page 

st.set_page_config(
page_title = "Indicateurs de Développement",page_icon = "", layout= "wide"
)


# 2. Data Storyteling : Titre et accroche explicative

st.title("Vue d'ensemble des indicateurs clés")
st.markdown("""
> **Note d'information :** Cet outil permet d'explorer les indicateurs de développement 
> et de vérifier la fiabilité de leurs sources en temps réel.
""")

# 3. Métrique clés (Affichage synthétique)

col1, col2, col3 = st.columns(3)

col1.metric(label = "Total Indicateurs", value="3" )
col2.metric(label = "Sources vérifiées", value = "66%", delta="Confirme")
col3.metric(label = "Dernière révision", value="juillet 2026")

st.divider()

# 4 . Données de démonstration (avec colonne de vérification)

data = [
   {
    "Indicateur":"Taux d'accès à l'électricité",
    "Valeur": "45%",
    "Source": "Banque Mondiale",
    "Statut": "Vérifié",
   },
   {
        "Indicateur": "Taux d'alphabétisation",
        "Valeur": "38%",
        "Source": "UNESCO",
        "Statut": "✅ Vérifié",
    },
    {
        "Indicateur": "Taux de couverture réseau",
        "Valeur": "62%",
        "Source": "Rapport Interne",
        "Statut": "⚠️ Non vérifié",
    },
]

df = pd.DataFrame(data)

# 5. Module de recherche textuelle (Full-Text Search simple)

recherche = st.text_input(
             " Recherche un indicateur ou une source ...",
             placeholder = "Ex: Electricité , UNESCO, Vérité ...",
            )

# Filtrage dynamique du tableau selon la recherche

if recherche:
    df_filtre = df[df.apply(lambda row: row.astype(str).str.contains(recherche,case= False).any(),axis=1,)] 
    
else:df_filtre = df

# 6. Affichage des résultats 
st.subheader("Résultats")
st.dataframe(df_filtre, use_container_width=True)






