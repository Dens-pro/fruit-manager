import os 
from fruits_manager import * 
import streamlit as st 
from datetime import date

st.set_page_config(layout="wide")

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

    col1, col2, col3, col4 = st.columns(4) 

    with col1:
        with st.popover("Vendre des fruits"):
            with st.form("form_vendre"): 
                fruit_choisi = st.selectbox("Fruits disponibles", options=list(inventaire.keys()))
                quantite_choisie = st.number_input("Choisi la quantité à vendre", min_value=1, step=1)
                valider_vente = st.form_submit_button("Vendre")

                if valider_vente: 
                    inventaire, tresorerie, succes = vendre(inventaire, fruit_choisi, quantite_choisie, tresorerie, prix)
                    if succes:
                        ecrire_inventaire(inventaire)
                        ecrire_tresorerie(tresorerie)
                        st.session_state.message = f"Vente enregistrée: {quantite_choisie} {fruit_choisi}"
                    else:
                        st.session_state.message = f"Stock insuffisant pour vendre {quantite_choisie} {fruit_choisi}"
                        st.session_state.message_type = "error"
                    st.rerun() 
        
    with col2:
        with st.popover("Ajouter des fruits"):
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

    with col3:
        with st.popover("Supprimer un fruit"):
            with st.form("form_supprimer"): 
                fruit_supprimer = st.selectbox("Fruit", options=list(inventaire.keys()), key="fruit_supprimer")
                valider_suppression = st.form_submit_button("Supprimer")

                if valider_suppression: 
                    inventaire, succes = supprimer_fruit(inventaire, fruit_supprimer)
                    if succes:
                        ecrire_inventaire(inventaire)
                        st.session_state.message = f"{fruit_supprimer} est supprimé de l'inventaire"
                        st.session_state.message_type = "success"
                    else:
                        st.session_state.message = f"{fruit_supprimer} est introuvable"
                        st.session_state.message_type = "error"
                    st.rerun() 

    with col4:
        with st.popover("Modifier un prix"):
            with st.form("form_modifier"):
                fruit_modifier = st.selectbox("Fruit", options=list(prix.keys()), key="fruit_modifier")
                nouveau_prix = st.number_input("Nouveau prix", min_value=0.0, step=0.5, key="nouveau_prix")
                valider_modification = st.form_submit_button("Modifier")

            if valider_modification: 
                prix = modifier_prix(prix, fruit_modifier, nouveau_prix)
                ecrire_prix(prix)
                st.session_state.message = f"Prix de {fruit_modifier} mis à jour. Nouveau prix: {nouveau_prix}"
                st.session_state.message_type = "success"
                st.rerun()
        
    if st.session_state.message:
            if st.session_state.message_type == "success":
                st.success(st.session_state.message)
    
            else: 
                st.error(st.session_state.message)
            st.session_state.message = None     

        
    