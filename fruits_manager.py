# Fruit manager 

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

def recolter(inventaire, fruit, quantite):
    inventaire[fruit] = inventaire.get(fruit, 0) + quantite 
    print(f"\n recolte {quantite} {fruit} supplémentaires !")

def vendre(inventaire, fruit, quantite):
    if inventaire.get(fruit, 0) >= quantite:
        inventaire[fruit] -= quantite
        print(f"On a vendu {quantite} {fruit}!")
    else:
        print("Il n'y en a pas assez pour vendre")
        

afficher_inventaire(inventaire) 

vendre(inventaire, "bananes", 5) 
