print("BIENVENUE sur notre plateforme de gestion depenses.")
print("                     MENU                         ")


depense={}
listeDepense=[]

while True :
    print("Tapez:\n\n"
      "1- Pour Ajouter une depense\n"
      "2- Pour Afficher la liste de toutes les depenses\n"
      "3- Pour Calculer et Afficher le total des depenses\n"
      "4- Pour Afficher les depenses par categorie\n"
      "5- Pour Quitter"  
    )
    while True:
        entree=input()
        if entree.isdigit() :
            entree=int(entree)
            if entree > 0 and entree < 6:
                break
            else:
                print("choix entre 1 et 5")
        else:
            print("Entrez un nombre entier entre 1 et 5")
             

    if entree == 1:
        print("Ajouter une depense")
                
        depense={
                "montant": int(input ("donner le montant")),
                "categorie": input("quel est a categorie"),
                "description": input("decrire la depense")  
                }
        
                
        for cle , valeur in depense.items():
            print (f" Voici les DETAILS {cle}")
            print(f"{cle} : {valeur}")
        listeDepense.append (depense)
    
                    
                

    elif entree==2: 
        print("Affichage de la liste de toutes les depenses")
        print(listeDepense)

    elif entree== 3:
        print("Affichage et Calcul du total des depenses")
        TotalDepense=0
        # montant = i["montant"]
        # print(len(listeDepense))
        for i in listeDepense:
            TotalDepense = TotalDepense + i["montant"]
        print(f"la depense totale est de {TotalDepense}")
        

    elif entree == 4:
        print("Affichage des depenses par categorie")
        for j in listeDepense:
            affichagecategorie=j["categorie"]
            print(f"{affichagecategorie}:{j}")  
              

    elif entree == 5:
        print("Merci a la prochaine")
        break
    else:
        print("Appuyer pour annuler")