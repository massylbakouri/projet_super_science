from logique import *
from affichage_ascii import *

afficher_titre("Bienvenue dans Miniville")
n = demander_nombre_joueurs()
joueurs = demander_noms_joueurs(n)
jeu = Jeu(joueurs)
afficher_liste_joueurs(joueurs)
for i in joueurs:
    i.recevoir_piece(3, jeu._banque)
while not jeu._terminer:
    jeu._fin_tour = False
    afficher_joueur_actuel(jeu._joueur_actuel)
    if not jeu._fin_tour:
        jeu.lancer_des()
    if not jeu._fin_tour:
        res = jeu.activation_cartes()
    afficher_soldes(joueurs)
    
    if not jeu._fin_tour:
        afficher_etablissements_joueurs(joueurs)
        afficher_stock_etablissements(etablissements, jeu._reserve)
        e = "erreur"
        while e != "True":
            etab = demander_achat_etablissement()
            if etab in etablissements.keys() or etab == "non":
                e = jeu.achat_etablissement(etab)
                print(e)
            else:
                e = "ce n'est pas un etablissement"
                print(e)

    if not jeu._fin_tour:
        afficher_monuments_joueurs(joueurs)
        afficher_monuments_disponibles(monuments, jeu._joueur_actuel)
        e = "erreur"
        while e != "True":
            monu : str = demander_achat_monument()
            if monu in monuments.keys() or monu == "non":
                e = jeu.achat_monument(monu)
                print(e)
            else:
                e = "ce n'est pas un monument"
                print(e)
            


