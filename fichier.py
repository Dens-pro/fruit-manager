inventaire ={
    "bananes" : 120,
    "mangues" : 85,
    "ananas" : 45, 
    "noix de coco" : 60,
    "papayes" : 30
}

def afficher_inventaire(inventaire):
    print("Inventaire actuel de la plantation")
    for fruit, quantite in inventaire.items():
        print(f"-{fruit.capitalize()} : {quantite} unites") 

afficher_inventaire(inventaire) 