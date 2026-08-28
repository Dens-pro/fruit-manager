from fruits_manager import * 
import streamlit as st 
from datetime import date
import os 

if not os.path.exists("data/config.json"):
    st.title("Bienvenue !")
    nom = st.text_input("Quel est ton nom ?")
    if st.button("Valider"):
        if nom: 
            ecrire_config({"nom": nom})
            st.rerun()
        else: 
            st.warning("Merci d'entrer un nom.")
            
else:
    config = ouvrir_config()

    st.title(f"DASHBOARD DE {config['nom']}")
    st.write(f"Bienvenue {config['nom']}. Tu es en ligne")
    st.write(f"Aujourd'hui on est le: {date.today().strftime('%d/%m/%Y')}")
    
    inventaire = ouvrir_inventaire() 
    prix = ouvrir_prix()
    tresorerie = ouvrir_tresorerie()
    
    col_gauche, col_droite = st.columns(2)
    
    with col_gauche:
        st.subheader("Trésorerie & Inventaire")
        st.metric(label="Montant disponible", value=f"{tresorerie:.2f} $")
        st.write("L'inventaire des fruits")
        st.table(inventaire)
    
    with col_droite: 
        st.subheader("Activité récente")
        st.write("Aucune activité récente")
        
    
    
