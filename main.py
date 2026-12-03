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
        lancer_2_des = 0
        relance = 0
        if "Gare" in [m._nom for m in jeu._joueur_actuel._monuments]:
            if jeu._joueur_actuel in joueurs:
                lancer_2_des = int(input("voulez_vous lancer 2 dés ? (0 pour non ,1 pour oui)"))
            elif jeu._joueur_actuel in bots:
                lancer_2_des = jeu._joueur_actuel.choix_de_des()
        if "Tour radio" in [m._nom for m in jeu._joueur_actuel._monuments]:
            if jeu._joueur_actuel in joueurs:
                relance = int(input("voulez_vous relancer le dés ? (0 pour non ,1 pour oui)"))
            elif jeu._joueur_actuel in bots:
                relance = jeu._joueur_actuel.choix_de_des()
        jeu.lancer_des(lancer_2_des,relance)

        
    if not jeu._fin_tour:
        j=""
        j2 = ""
        etab1 = ""
        etab2 = ""
        if "Chaine de television" in [e._nom for e in jeu._joueur_actuel._etablissements]:
            if jeu._joueur_actuel in joueurs:
                j : str = input(f"nom du joueur que vous voulez taxer {[l._nom for l in jeu._joueurs].remove(jeu._joueur_actuel._nom)}")#########affiche une liste d'objet et non pas de noms
            elif jeu._joueur_actuel in bots:
                j = jeu._joueur_actuel.choisir_taxe(jeu)._nom
        if "Centre d'affaires" in [e._nom for e in jeu._joueur_actuel._etablissements]:
            if jeu._joueur_actuel in joueurs:
                j2 : str = input(f"nom du joueur que vous voulez echanger {[l._nom for l in jeu._joueurs].remove(jeu._joueur_actuel._nom)}")
                etab1 : str = input(f"nom de l'etablissement que vous voulez donner {[l._nom for l in jeu._joueur_actuel._etablissements]}") 
                for i in jeu._joueurs:
                    if i._nom == j2:
                        joueur_a_taxer : Joueur = i
                etab2 : str = input(f"nom de l'etablissement que vous voulez recevoir {[l._nom for l in joueur_a_taxer._etablissements]}") 
            elif jeu._joueur_actuel in bots:
                j2,etab1,etab2 = jeu._joueur_actuel.bot_echanger_etablissement(jeu)

        res = jeu.activation_cartes(j,j2,etab1,etab2)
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
