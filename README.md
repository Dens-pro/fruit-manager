# Fruit Manager 

> Bienvenue sur **Fruit Manager**, un gestionnaire de plantation exotique pour gérer votre plantation de fruits!

Il permet à quelqu'un qui possède un champ ou qui stocke des fruits à vendre de pouvoir suivre la progression du stock et surtout d'avoir une vue globale sur l'historique complet des activités de vente et de récolte de fruits.

## Ses Fonctionnalités
- Ajouter un fruit à l'inventaire de fruits (avec prix optionel)
- Supprime un fruit de l'inventaire
- Modifier le prix d'un fruit
- Vendre une quantité d'un fruit
- Notification de confirmation après chaque action
- Suivi de la trésorerie et de la valeur du stock
- Historique complet des activités (ventes, ajouts, suppressions, modifications)
- Graphiques: répartition de l'inventaire, évolution de la trésorerie

## Pour l'installation
1. Cloner le repo
2. Créer un environnement virtuel: `python3 -m venv .venv`
3. Activer l'environnement: `source .venv/bin/activate`
4. Installer les dependances: `pip install -r requirements.txt`
5. Lancer l'application (frontend Streamlit) : `streamlit run app.py`

## Pour son utilisation 
Au premier lancement l'application demande un nom pour personnaliser le dashboard. Les données de démonstration (`data/*exemple.*`) sont automatiquement copiées pour permettre de tester l'application immédiatement après clone.

## Structure du projet 
-`fruits_manager.py` - backend 

-`app.py` - frontend

-`data/` - fichiers des données

-`requirements.txt` - dépendances python du projet

## Notes 
> Pour cette application mono-utilisateur, les données réelles restent locales et privées.
> Le projet est réalisé dans un but d'apprentissage.