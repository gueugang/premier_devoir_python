liste = [ {"name": "loic", "prenom":"lo", "age": 22}, {"name": "loic", "prenom":"lo", "age": 22}]

def creer_personne(nom, preno, ag):
    personne = {"name": nom, "prenom": preno, "age": ag}
    file1_path = 'input/donnees.txt'
    file1 = open(file1_path, 'a')
    file1.write('\n{"name": ${nom, "prenom": preno, "age": ag}\n')
    file1.close
    return personne

def ajout_personne(personne, liste):
    liste.append(personne)
    return liste


def recherche(nom, liste):
    temoin = 0
    tab = []
    for person in liste :
        
        if (person["name"]==nom):
            tab.append(temoin)
        
        temoin += 1
        
    if(tab == []):
        print(nom ,"n'existe  pas dans notre liste") 
    else :
        if(len(tab) == 1):
            print("entrez les nouvelles information")
            name = str(input("Nouveau nom : "))
            prenom =str(input("Nouveau prenom : "))
            age = int(input("Nouveau age : "))
            print("\n")
            nouvel_personn =creer_personne(name, prenom, age)
            liste[tab[0]].update(nouvel_personn)
        else :
            print(nom, "se trouve a plusieur position vous voullez modifier quelle position des positions suivante ", tab, "\n dans la liste suivante: ",liste )
            position = int(input("votre reponse"))
            print("entrez les nouvelles information")
            name = str(input("Nouveau nom : "))
            prenom =str(input("Nouveau prenom : "))
            age = int(input("Nouveau age : "))
            print("\n")
            nouvel_personn =creer_personne(name, prenom, age)
            liste[tab[position]].update(nouvel_personn)
            
              
            

def recherche_personne(nom, liste):
    temoin = 0
    idt = []
    
    for person in liste :
        temoin += 1
        if (person["name"]==nom or nom in person["name"]):
            idt.append(temoin)
    
    
    
    if(temoin == len(liste)+1):
        print(nom ,"n'existe  pas dans notre liste")   
        return []
    return idt



def main():
    index=0
    while index != 6:
        print("\n1. Ajouter une personne ")
        print("2. Modifier une personne")
        print("3. Supprimmer une personne")
        print("4. Rechercher une personne")
        print("5. Afficher personne")
        print("6. Quitter \n")
        index = input("Reponse : ")
        if(index not in [1, 2, 3, 4, 5, 6] ):
            main()
        index = int(index)   
        if(index == 1):
            print("entrez les informations sur la personne")
            name = str(input(" Nom : "))
            prenom =str(input(" Prenom : "))
            age = int(input(" Age : "))
            personne = creer_personne(name, prenom, age)
            liste = ajout_personne(personne, liste)
        if(index == 2):
            nom =str(input("entrez le nom de la personne : "))
            recherche(nom, liste)
        if(index == 3):
            nom = str(input("Entrez le nom de la personne a supprimer : "))
            positions = recherche_personne(nom, liste)
            if(len(positions) == 1):
                position = positions[0]
                liste.pop(position)
            if(len(positions) !=1 ):
                print(nom, "se trouve a plusieur position vous voullez supprimer quelle position des positions suivante ", positions, "\n dans la liste suivante: ",liste )
                position = int(input("votre reponse"))
                liste.pop(position-1)
        if(index == 4):
            nom = str(input("Entrez le nom de la personne a Afficher : "))
            position = recherche_personne(nom, liste)
            if(len(position) == 1):
                print(liste[position])
            else:
                for i in range(len(position)):
                    print(liste[i])
        if(index == 5):
            print("------------info---------------------------------------------------\n")
            print(liste)
            print("------------info---------------------------------------------------\n6")
main()            
   