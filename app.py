import os 
from fruits_manager import * 
import streamlit as st 
from datetime import date

if "message" not in st.session_state:
    st.session_state.message = None 
    st.session_state.message_type = None 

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

    

    initialiser_donnees()        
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

    col_gauche_btn, col_droite_btn = st.columns(2) 

    with col_gauche_btn:
        st.subheader("Vendre")
        with st.form("form_vendre"): 
            fruit_choisi = st.selectbox("Fruits disponibles", options=list(inventaire.keys()))
            quantite_choisie = st.number_input("Choisi la quantité à vendre", min_value=1, step=1)
            valider = st.form_submit_button("Vendre")

    with col_droite_btn:
        st.subheader("Ajouter des fruits")
        with st.form("form_ajouter"):
            fruit_recolte = st.text_input("Nouveau fruit")
            quantite_recolte = st.number_input("Quantité récoltée", min_value=1, step=1, key="qte_recolte")
            valider_recolte = st.form_submit_button("Ajouter")

            if valider_recolte: 
                ajouter_fruits(inventaire, fruit_recolte, quantite_recolte)
                ecrire_inventaire(inventaire)
                st.session_state.message = f"Ajouté: {quantite_recolte} {fruit_recolte}"
                st.session_state.message_type = "success"
                st.rerun()

        
    if st.session_state.message:
            if st.session_state.message_type == "success":
                st.success(st.session_state.message)
    
            else: 
                st.error(st.session_state.message)
            st.session_state.message = None     

        
    if valider: 
            inventaire, tresorerie, succes = vendre(inventaire, fruit_choisi, quantite_choisie, tresorerie, prix)
            if succes:
                ecrire_inventaire(inventaire)
                ecrire_tresorerie(tresorerie)
                st.session_state.message = f"Vente enregistrée: {quantite_choisie} {fruit_choisi}"
            else:
                st.session_state.message = f"Stock insuffisant pour vendre {quantite_choisie} {fruit_choisi}"
                st.session_state.message_type = "error"
            st.rerun() 
        