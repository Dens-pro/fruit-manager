import json 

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



if __name__=="__main__":
    inventaire = ouvrir_inventaire()
    tresorerie = ouvrir_tresorerie()
    prix = ouvrir_prix()
    afficher_tresorerie(tresorerie)
    afficher_inventaire(inventaire)

    ajouter_fruits(inventaire, "bananas", 10)
    inventaire, tresorerie = vendre(inventaire, "bananes", 5, tresorerie, prix)

    ecrire_inventaire(inventaire)
    ecrire_tresorerie(tresorerie)
