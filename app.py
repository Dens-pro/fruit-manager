import os
import time 
import pandas as pd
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
    st.markdown(f"<h1 style='text-align: center; color: green'> DASHBOARD DE {config['nom']}</h1>", unsafe_allow_html=True)
    st.markdown(f"<p style='text-align: center;'> Bienvenue {config['nom']} sur ton Dashboard </p>", unsafe_allow_html=True)
    st.markdown(f"<p style='text-align: center;'> Aujourd'hui on est le: {date.today().strftime('%d/%m/%Y')}</p>", unsafe_allow_html=True)


    initialiser_donnees()        
    inventaire = ouvrir_inventaire() 
    prix = ouvrir_prix()
    tresorerie = ouvrir_tresorerie()

    
    col_gauche, col_droite = st.columns(2)
    
    with col_gauche:
        st.subheader("Trésorerie et Inventaire")
        st.metric(label="Montant disponible", value=f"{tresorerie:.2f} $")
        st.write("L'inventaire des fruits")

        with st.expander(f" Voir l'inventaire complet des fruits({len(inventaire)} fruits)"):
            df_inventaire = pd.DataFrame({
            "Quantité": inventaire,
            "Prix unitaire": prix
        })
            st.table(df_inventaire)

    
    with col_droite: 
        st.subheader("Activité récente")
        historique = ouvrir_historique()
        if not historique:
            st.write("Aucune activité récente")
        else:
            dernieres = historique[-5:][::-1]
            for action in dernieres: 
                if action["type"] == "vente":
                    st.write(f"• {action['date']} - Vendu {action['quantite']} {action['fruit']} ({action['montant']:.2f} $)")
                elif action["type"] == "ajout":
                    st.write(f"• {action['date']} - Ajouté {action['quantite']} {action['fruit']}")
                elif action["type"] == "suppression":
                    st.write(f"• {action['date']} - Supprimé {action['fruit']}")
                elif action["type"] == "modification":
                    st.write(f"• {action['date']} - Prix de {action['fruit']} modifié: {action['montant']:.2f} $")
        
            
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
                        enregistrer_tresorerie_historique(tresorerie)
                        enregistrer_action("vente", fruit_choisi, quantite_choisie, prix.get(fruit_choisi, 0) * quantite_choisie)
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
                prix_recolte = st.number_input("Prix unitaire (optionel)", min_value=0.0, step=0.5, key="prix_ajouter")
                valider_recolte = st.form_submit_button("Ajouter")

            if valider_recolte: 
                inventaire = ajouter_fruits(inventaire, fruit_recolte, quantite_recolte)
                ecrire_inventaire(inventaire)
                if prix_recolte > 0:
                    prix = modifier_prix(prix, fruit_recolte, prix_recolte)
                    ecrire_prix(prix)
                enregistrer_action("ajout", fruit_recolte, quantite_recolte)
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
                        enregistrer_action("suppression", fruit_supprimer, 0)
                        st.session_state.message = f"{fruit_supprimer} est supprimé de l'inventaire"
                        st.session_state.message_type = "success"
                    else:
                        st.session_state.message = f"{fruit_supprimer} est introuvable"
                        st.session_state.message_type = "error"
                    st.rerun() 

    with col4:
        with st.popover("Modifier un prix"):
            with st.form("form_modifier"):
                fruit_modifier = st.selectbox("Fruit", options=list(inventaire.keys()), key="fruit_modifier")
                nouveau_prix = st.number_input("Nouveau prix", min_value=0.0, step=0.5, key="nouveau_prix")
                valider_modification = st.form_submit_button("Modifier")

            if valider_modification: 
                prix = modifier_prix(prix, fruit_modifier, nouveau_prix)
                ecrire_prix(prix)
                enregistrer_action("modification", fruit_modifier, 0, nouveau_prix)
                st.session_state.message = f"Prix de {fruit_modifier} mis à jour. Nouveau prix: {nouveau_prix}"
                st.session_state.message_type = "success"
                st.rerun()
        
    if st.session_state.message:
        placeholder = st.empty()
        if st.session_state.message_type == "success":
            placeholder.success(st.session_state.message)
    
        else: 
            placeholder.error(st.session_state.message)
        st.session_state.message = None     
        time.sleep(3)
        placeholder.empty()
    
    st.subheader("Graphique")
    graph1, graph2 = st.columns(2)

    with graph1:
        st.markdown("*Inventaire actuel*")
        st.bar_chart(inventaire)

    with graph2:
        st.markdown("*Évolution de la trésorerie*")
        historique_tresorerie = lire_tresorerie_historique()
        if historique_tresorerie: 
            df = pd.DataFrame(historique_tresorerie)
            df = df.set_index("date")
            st.line_chart(df["montant"], color = "#00C853")
        else: 
            st.write("Pas encore de données de trésorerie historique")


            
    st.subheader("Historique complet")
    if "page_historique" not in st.session_state:
        st.session_state.page_historique = 0

    par_page = 10 
    historique_inverse = historique[::-1]
    debut = st.session_state.page_historique * par_page 
    fin = debut + par_page 
    page_actuelle = historique_inverse[debut:fin]

    st.table(page_actuelle)

    col_prev, col_info, col_next = st.columns([1, 2, 1])
    
    with col_prev: 
        if st.button("<= Précédent") and st.session_state.page_historique > 0: 
            st.session_state.page_historique -= 1
            st.rerun()
            
    with col_info:
        total_pages = (len(historique) -1) // par_page + 1
        st.write(f"Page {st.session_state.page_historique + 1}/{total_pages}")
        
    with col_next: 
        if st.button("Suivant =>") and fin < len(historique):
            st.session_state.page_historique += 1
            st.rerun()

    
    st.subheader("Historique de la trésorerie")
    if not historique_tresorerie:
        st.write("Aucune donnée de trésorerie historique")
    else: 
        with st.expander(f"Voir l'historique détaillée de la trésorerie"):
            st.table(historique_tresorerie[::-1])
            
        