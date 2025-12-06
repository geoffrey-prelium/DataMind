import streamlit as st
import os
from src.data_manager import DataManager
from src.ai_manager import AIManager

# --- CONFIGURATION DE LA PAGE ---
st.set_page_config(page_title="DataMind Assistant", layout="wide")

st.title("🤖 DataMind : Votre Analyste IA")

# --- INITIALISATION (SESSION STATE) ---
# Streamlit relance le script à chaque clic. 
# On utilise session_state pour "se souvenir" des variables entre deux clics.

if "messages" not in st.session_state:
    st.session_state["messages"] = [] # Historique du chat

if "ai_manager" not in st.session_state:
    st.session_state["ai_manager"] = AIManager()

if "data_manager" not in st.session_state:
    # On charge les données par défaut au démarrage
    dm = DataManager("data/ventes.csv")
    if dm.load_data():
        st.session_state["data_manager"] = dm
    else:
        st.error("Erreur critique : Impossible de charger data/ventes.csv")

# --- SIDEBAR (Barre latérale) ---
with st.sidebar:
    st.header("📂 Données")
    # Bonus : Permettre d'uploader un autre fichier
    uploaded_file = st.file_uploader("Charger un CSV", type=["csv"])
    
    if uploaded_file:
        # Sauvegarde temporaire du fichier uploadé
        with open("data/temp.csv", "wb") as f:
            f.write(uploaded_file.getbuffer())
        
        # Mise à jour du manager
        st.session_state["data_manager"] = DataManager("data/temp.csv")
        st.session_state["data_manager"].load_data()
        st.success("Fichier chargé !")

    # Affichage des stats en sidebar
    if "data_manager" in st.session_state:
        st.info(st.session_state["data_manager"].get_summary())

# --- ZONE DE CHAT ---
# 1. Afficher l'historique des messages précédents
for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        # Si le message contient une image (graphique)
        if "image_path" in msg:
            st.image(msg["image_path"])
        
        # Affichage du texte
        if "content" in msg:
            st.write(msg["content"])

# 2. Zone de saisie utilisateur
if user_input := st.chat_input("Posez une question sur vos données..."):
    
    # A. Afficher le message utilisateur tout de suite
    with st.chat_message("user"):
        st.write(user_input)
    
    # Ajout à l'historique
    st.session_state["messages"].append({"role": "user", "content": user_input})

    # B. Traitement IA
    with st.chat_message("assistant"):
        with st.spinner("L'IA analyse les données..."):
            
            # Récupération du résumé actuel
            summary = st.session_state["data_manager"].get_summary()
            
            # Appel au cerveau (AI Manager)
            decision = st.session_state["ai_manager"].analyze_query(user_input, summary)
            
            reponse_texte = decision.get("reponse_textuelle", "Je n'ai pas compris.")
            image_path = None

            # Si l'IA décide de faire un graphique
            if decision.get("action") == "plot":
                image_path = st.session_state["data_manager"].create_chart(
                    decision["x_col"], 
                    decision["y_col"], 
                    decision["chart_type"]
                )
                if image_path:
                    st.image(image_path)
            
            # Affichage de la réponse textuelle
            st.write(reponse_texte)

    # C. Sauvegarde de la réponse IA dans l'historique
    msg_ia = {"role": "assistant", "content": reponse_texte}
    if image_path:
        msg_ia["image_path"] = image_path
    
    st.session_state["messages"].append(msg_ia)