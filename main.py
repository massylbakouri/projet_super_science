from logique import *
from affichage_ascii import *

afficher_titre("Bienvenue dans Miniville")

n = demander_nombre_joueurs()
joueurs = demander_noms_joueurs(n)
if n<4:
    bots = demander_bots(n)
jeu = Jeu(joueurs + bots)
afficher_liste_joueurs(joueurs + bots)
for i in joueurs + bots:
    i.recevoir_piece(3, jeu._banque)
while not jeu._terminer:
    jeu._fin_tour = False
    afficher_joueur_actuel(jeu._joueur_actuel)
    
    if not jeu._fin_tour:
        jeu.lancer_des()
    if not jeu._fin_tour:
        res = jeu.activation_cartes()
        afficher_soldes(joueurs + bots)
        
    if jeu._joueur_actuel in joueurs:
        if not jeu._fin_tour:
            afficher_etablissements_joueurs(joueurs + bots)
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
            afficher_monuments_joueurs(joueurs + bots)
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
    elif jeu._joueur_actuel in bots:
        if not jeu._fin_tour:
            afficher_etablissements_joueurs(joueurs + bots)
            afficher_stock_etablissements(etablissements, jeu._reserve)
            etab = jeu._joueur_actuel.choisir_etablissement(jeu)
            e = jeu.achat_etablissement(etab)
            print(e)
        if not jeu._fin_tour:
            afficher_monuments_joueurs(joueurs + bots)
            afficher_monuments_disponibles(monuments, jeu._joueur_actuel)
            monu = jeu._joueur_actuel.choisir_monument()
            e = jeu.achat_monument(monu)
            print(e)
