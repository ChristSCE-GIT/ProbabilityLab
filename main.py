# Les différentes bibliothèques
import numpy as np

import matplotlib.pyplot as plt

import random


# Lancer le dé un certain nombre de fois

Resultats= [ 0, 0, 0, 0, 0, 0]#Un compteur qui stocke les resultats des lancers

ls_nb= [10, 100, 1000, 10000, 100000, 1000000]# les différents nombres de fois que le dé sera lancer

Ecrts= []

for nb in ls_nb:

    Expérience= []

    for  experience in range(3):
        Resultats= [ 0, 0, 0, 0, 0, 0]# Pour remettre le compteur à 0 à chaque nouvelle valeur


        for i in range(nb):
            lancer = random.randint(1, 6)

            Resultats[lancer-1]+=1#On stocke le resultat des lancers dans la liste créer précédemment. (-1 pour revenir à l'index). Exemple si lancer=4, Resultat sera 4 or 4 correspond à la 5e place de la liste. Donc on fait -1 pour revenir à 3 la 4e place de la liste. et le +1 pour additionner les valeurs qui se répète

        Expérience.append(Resultats) #On stocke les expériences dans la liste

    #Retourner le résultat// #Calculer et retourner la fréquence

    # La probabilité de chaque face est 1/6 


    Pb_th= (1/6)*100

    #Calculer l'écart des expériences

    Ecrt_Expérience= []

    # On veut voir à quelle point la théorie s'éloigne de la réalité on va faire la valeur absolue de la différence entre la fréquence réelle et la fréquence théorique
    for n in Expérience:
        EcrtS=0

        #otal= sum(n)# on fait la sommes éléments par élement des expérience afin de nous aider pour le calcule d'écart et d'écart moyen

        for i in range (1, 7):  
        
            fq= (n[i-1] /nb ) * 100  #Fréquence = Nombre d'apparition/Nombre total NB: on multiplie par 100 pour l'exprimer en pourcentage
        
            Ecrt= abs(fq - Pb_th) # Pour l'écart on fait la valeur absolue (abs) de la diff entre fréquence(fq) et proba théorique (Pb_th)
            EcrtS+= Ecrt #La somme de tous les écarts 
        
        EcrtMy= EcrtS/6 #l'écart moyen

        Ecrt_Expérience.append(EcrtMy)                                      

    Ecrt_ExpérienceM= sum(Ecrt_Expérience)/3  # faire la moyenne des écart des 3 expériences

    Ecrts.append(Ecrt_ExpérienceM) #stocker  My:.2f}")

    print(f"Pour {nb} lancer | Écart = {Ecrt_ExpérienceM:.2f}")


print( "-----------------------------------")
    
#rint(f"{str(Ecrts)}")
    #print(f"Nombre de lancer {nb} |  Écart= {EcrtMy:.2f}% ")

#Créer une nouvelle liste qui stocke l'inverse des racines carrés

#SqV= [1/np.sqrt(ls_nb[0]), 1/np.sqrt(ls_nb[1]), 1/np.sqrt(ls_nb[2]), 1/np.sqrt(ls_nb[3]), 1/np.sqrt(ls_nb[4]), 1/np.sqrt(ls_nb[5])]

SqV= [1/np.sqrt(n) for n in ls_nb]
#rint(SqV)



#Rapport=[ Ecrts[i]/SqV[i] for i in range (0, 6)]

#rint(Rapport)


#n veut savoir si :Ecrts≈C×1/n​


#On défini une constante c=18

C=18

#   On fait un modèle pour comparer la courbe théorique à la courbe illustrant la réalité


Modele= [C*x for x in SqV]

#


#un graphique pour visualisé tout ça
plt.plot( ls_nb, Ecrts, label="Expérience")
plt.plot(ls_nb, Modele, label="Modele 1/sqrt(n)")

plt.legend()
plt.show()

    ##On constate que de plus en plus le nombre de répétition est élevé plus l'écart en la théorie et la réalité est petite



    
### CONCLUSION

#On observe que l'écart moyen entre la fréquence de l'expérience et la probabilité théorique diminue lorsque le nombre de lancers augmente
#La courbe de l'expérience suit quasiment la même évolution que 1/n , ce qui montre que l'écart est approximativement proportionnel à 1/n .