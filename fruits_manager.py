import json 
import os  
import shutil
from datetime import datetime 

def initialiser_donnees() -> None:
    """ Création des fichiers de données réelles à partir des exemples s'ils sont absents.
    """
    fichiers = {
        "data/inventaire.json": "data/inventaire.exemple.json",
        "data/prix.json": "data/prix.exemple.json",
        "data/tresorerie.txt": "data/tresorerie.exemple.txt"
    }
    for reel, exemple in fichiers.items(): 
        if not os.path.exists(reel):
            shutil.copy(exemple, reel)


def ouvrir_prix(path: str = "data/prix.json") -> dict:
    """ Ouvre le fichier à partir d'un format JSON.
    Args: 
    path (str): Le chemin qui mène vers le fichier JSON prix.
    Returns: 
    dict: Dictionnaire {nom_fruit: prix}.
    """
    with open(path, 'r', encoding='utf-8') as fichier: 
        prix = json.load(fichier)
    return prix 


def ecrire_prix(prix: dict, path: str = "data/prix.json") -> None:
    """ Sauvegarde les prix des fruits dans un fichier JSON.
    Args:
    prix (dict): Prix à sauvegarder
    path (str): Chemin vers le fichier JSON des prix.

    Returns:
    None: Ne retourne rien mais écrit les prix mis à jour dabs le fichier JSON.
    """
    with open(path, 'w', encoding='utf-8') as fichier:
        json.dump(prix, fichier, ensure_ascii=False, indent=4)


def modifier_prix(prix: dict, fruit: str, nouveau_prix: float) -> dict:
    """ Modifie le prix d'un fruit.
    Args:
    prix (dict): Dictionnaire des prix à mettre à jour.
    fruit (str): Nom du fruit dont le prix change.
    nouveau_prix (float): nouveau prix assigné au fruit.

    Returns: 
    dict: Dictionnaire des prix mis à jour.
    """
    prix[fruit] = nouveau_prix
    return prix 

    
def ouvrir_descriptions(path: str = "data/descriptions.json") -> dict:
    """ Charge les descriptions des fichiers depuis un fichier JSON.
    Args:
    path (str): Chemin vers le fichierJSON des descriptions.

    Returns:
    dict: Descriptions sous forme {"nom_fruit": description}.
    Un dictionnaire vide est retourné si le fichier est vide.
    """
    if not os.path.exists(path):
        return {}
    with open(path, 'r', encoding='utf-8') as fichier: 
        descriptions = json.load(fichier)
    return descriptions 


def ecrire_descriptions(descriptions: dict, path: str = "data/descriptions.json") -> None:
    """ Sauvegarde les descriptions des fruits dans un fichier JSON.
    Args:
    descriptions (dict): Descriptions à sauvegarder
    path (str): Chemin vers le fichier JSON des descriptions.

    Returns:
    None: Ne retourne rien mais écrit les descriptions mises à jour  dans le fichier JSON.
    """
    with open(path, 'w', encoding='utf-8') as fichier: 
        json.dump(descriptions, fichier, ensure_ascii=False, indent=4)

    
def ouvrir_inventaire(path: str = "data/inventaire.json") -> dict:
    """ Charge l'inventaire depuis un fichier JSON.
    Args: 
    path (str) : chemin vers le fichier JSON de l'inventaire.
    Returns:
    dict: Inventaire sous forme de {nom_fruit: quantite}.
    """
    with open(path, 'r', encoding='utf-8') as fichier:
        inventaire = json.load(fichier)
    return inventaire 

    
def ecrire_inventaire(inventaire: dict, path: str ="data/inventaire.json") -> None: 
    """ Cette fonction permet de mettre à jour l'inventaire dans le dossier data/. 
    Args: 
    inventaire (dict): Le fichier à mettre à jour.
    path (str): Le chemin qui mène vers le fichier JSON inventaire.
    
    Returns: 
    None: Ne retourne rien mais écrit l'inventaire mis à jour dans le fichier JSON.
    """
    with open(path, 'w', encoding='utf-8') as fichier: 
        json.dump(inventaire, fichier, ensure_ascii=False, indent=4) 


def ouvrir_tresorerie(path: str = "data/tresorerie.txt") -> float:
    """ Cette fonction charge le fichier tresorerie qui est en format texte.
    Args: 
    path (str): Le chemin qui mène vers le fichier localisé dans data/. 
    Returns: 
    float: Retourne un chiffre sous le format float.
    """
    with open(path, 'r', encoding='utf-8') as fichier: 
        tresorerie = json.load(fichier)
    return tresorerie 


def ecrire_tresorerie(tresorerie: float, path: str = "data/tresorerie.txt") -> None:
    """ Une fonction qui met à jour le fichier tresorerie.txt localisé en data/. 
    Args: 
    tresorerie (float): Le montant de trésorerie à sauvegarder 
    path (str): Le chemin qui conduit vers le fichier tresorerie.txt 

    Returns: 
    None: cette fonction ne retourne rien mais écrit dans le fichier les mises à jour.
    """
    with open(path, 'w', encoding='utf-8') as fichier:
        json.dump(tresorerie, fichier, ensure_ascii=False, indent=4)

    
def afficher_tresorerie(tresorerie: float) -> None:
    """ Cela affiche un message formaté dans un print() lié à tresorerie.
    Args: 
    tresorerie (float): Le montant à passer dans le print formaté.

    Returns:
    None
    """
    print(f"Trésorerie actuelle: {tresorerie:.2f} $")

    
def afficher_inventaire(inventaire: dict) -> None:
    """ Affiche un message formaté dans un print lié à inventaire.
    Args: 
    inventaire (dict): le dictionnaire d'inventaire à passer en argument pour être formaté dans le print.

    Returns:
    None
    """
    print("Inventaire actuel de la plantation")
    for fruit, quantite in inventaire.items():
        print(f"-{fruit.capitalize()} : {quantite} unités") 


def ajouter_fruits(inventaire: dict, fruit: str, quantite: int) -> dict:
    """ Ajoute une quantité récoltée au fruit dans l'inventaire(modifié sur place) et affiche une confirmation.
    Args: 
    inventaire (dict): Dictionnaire des fruits qui sera mise à jour.
    fruit (str): Le nom du fruit à ajouter dans le dictionnaire.
    quantité (int): Le nombre de fruits qui a été récolté et ajouté dans l'inventaire.

    Returns:
    dict: l'inventaire 
    """
    inventaire[fruit] = inventaire.get(fruit, 0) + quantite 
   # print(f"\n✓récolte {quantite} {fruit} supplémentaires !")
    return inventaire


def supprimer_fruit(inventaire: dict, fruit: str) -> tuple:
    """ Suppression complète d'un fruit dans l'inventaire.
    Args:
    inventaire (dict): Dictionnaire des fruits d'où on retire le fruit en question.
    fruit (str): Nom du fruit à supprimer.

    Returns:
    tuple: Inventaire mis à jour. 
    """
    if fruit in inventaire:
        del inventaire[fruit]
        return inventaire, True
    return inventaire, False 

    
def vendre(inventaire: dict, fruit: str, quantite: int, tresorerie: float, prix: dict) -> tuple:
    """ Vend une quantité d'un fruit si le stock est suffisant. Affiche un message lorsque la quantité demandée dépasse le stock.
    Args: 
    inventaire (dict) : Stock actuel dans lequel les fruits sont retirés, {nom_fruit: quantite}.
    fruit (str): Nom du fruit à vendre.
    quantite (int): Quantité du fruit à vendre 
    tresorerie (float) : Montant actuel en caisse.
    prix (dict): Prix unitaires, {nom_fruit: prix}
    
    Returns: 
    tuple: (inventaire mise à jour, tresorerie mise à jour)
    """
    if inventaire.get(fruit, 0) >= quantite:
        inventaire[fruit] -= quantite
        tresorerie += prix.get(fruit, 0) * quantite 
       # print(f"On a vendu {quantite} {fruit}!")
        return inventaire, tresorerie, True
    else:
       # print(f"Il n'y en a pas assez de {fruit} pour vendre {quantite} unités.")
        return inventaire, tresorerie, False 
        
def ouvrir_config(path: str = "data/config.json") -> dict: 
    """ Charge la configuration du dashboard depuis un fichier JSON.
    Args:
    path(str): Chemin vers le fichier JSON de configuration.

    Returns:
    dict: configuration, ex {"nom": "..."}.
    """
    with open(path, 'r', encoding='utf-8') as fichier: 
        config = json.load(fichier)
    return config 

def ecrire_config(config: dict, path: str = "data/config.json") -> None: 
    """ Sauvegarde la configuration du dashboard dans un fichier JSON.
    Args: 
    config (dict): configuration à sauvegarder.
    path (str): Chemin vers le fichier JSON de configuration. 

    Returns: 
    None: Ne retourne rien mais écrit la configuration dans le fichier JSON.
    """
    with open(path, 'w', encoding='utf-8') as fichier: 
        json.dump(config, fichier, ensure_ascii=False, indent=4)

def valeur_stock(inventaire: dict, prix: dict) -> float: 
    """ Calcule la valeur totale du stock actuel.
    Args:
    inventaire(dict): Stock actuel, {"nom_fruit": quantite}.
    prix (dict): Prix unitaires, {"nom_fruit": prix}
    """
    total = 0
    for fruit, quantite in inventaire.items():
        total += quantite * prix.get(fruit, 0)
    return total 

def enregistrer_tresorerie_historique(tresorerie: float, path: str = "data/tresorerie_historique.json") -> None: 
    """ Ajoute un point horodaté à l'historique.
    Args:
    tresorerie(float): Montant de la trésorerie à enregistrer.
    path (str): Chemin vers le fichier JSON historique.

    Returns: 
    None: Ne retourne rien mais écrit le point ajouté dabs le fichier JSON.
    """
    historique = lire_tresorerie_historique(path)
    historique.append({
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), 
        "montant": tresorerie
    })
    with open(path, 'w', encoding='utf-8') as fichier: 
        json.dump(historique, fichier, ensure_ascii=False, indent=4)


def lire_tresorerie_historique(path: str = "data/tresorerie_historique.json") -> list:
    """ Charge l'historique de tresorerie depuis un fichier JSON.
    Args:
    path (str): Chemin vers le fichier JSON historique. 

    Returns:
    list: Liste de points {"date": str, "montant": float}
    Ca retourne aussi une liste vide si le fichier n'existe pas. 
    """
    if not os.path.exists(path):
        return []
    with open(path, 'r', encoding='utf-8') as fichier: 
        historique = json.load(fichier)
    return historique
    

def ouvrir_historique(path: str = "data/historique.json") -> list:
    """ Charge l'historique des actions (vente, ajout) depuis un fichier JSON.

    Args: 
    path (str) : Chemin vers le fichier JSON de l'historique.

    Returns:
    list: Liste des actions. Elle est vude si le fichier n'existe pas.
    """
    if not os.path.exists(path):
        return []
    with open(path, 'r', encoding='utf-8') as fichier: 
        historique = json.load(fichier)
        return historique 

def ecrire_historique(historique: list, path: str = "data/historique.json") -> None:
    """ Sauvegarde l'historiquedes actions dans un fichier JSON.

    Args: 
    historique (list): Liste des actions à sauvegarder.
    path (str) : Chemin vers le fichier JSON de l'historique.

    Returns: 
    None: ne retourne rien mais écrit l'historique mis à jour dans le fichier JSON. 
    """
    with open(path, 'w', encoding='utf-8') as fichier: 
        json.dump(historique, fichier, ensure_ascii=False, indent=4)


def enregistrer_action(type_action: str, fruit: str, quantite: int, montant: float = 0) -> None: 
    """ Ajoute une action (vente ou ajout) à l'historique avec un horodatage.
    Args:
    type_action (str): Vente ou ajout
    fruit (str): Nom du fruit en question.
    quantite (int): Quantité en question 
    montant (float): Montant de la transaction (0 pour ajout)
    Returns:
    None: Ne retourne rien mais écrit la nouvelle action dans l'historique.
    """
    historique = ouvrir_historique()
    historique.append({
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "type": type_action,
        "fruit": fruit,
        "quantite": quantite,
        "montant": montant
    })
    ecrire_historique(historique)



if __name__=="__main__":
    inventaire = ouvrir_inventaire()
    tresorerie = ouvrir_tresorerie()
    prix = ouvrir_prix()
    print("Valeur du stock:", valeur_stock(inventaire, prix))
    
    #afficher_tresorerie(tresorerie)
    #afficher_inventaire(inventaire)

    #ajouter_fruits(inventaire, "bananas", 10)
    #inventaire, tresorerie = vendre(inventaire, "bananes", 5, tresorerie, prix)

    #ecrire_inventaire(inventaire)
    #ecrire_tresorerie(tresorerie)

    enregistrer_action("Vente", "bananes", 5, 12.5)
    print("historique", ouvrir_historique())

    print("Descriptions", ouvrir_descriptions())

    prix = modifier_prix(prix, "bananes", 3.0)
    print("Prix modifié:", prix)

    enregistrer_tresorerie_historique(250)
    print("Historique tresorerie:", lire_tresorerie_historique())
    