from logique import *
from affichage_ascii import *


def main():
    afficher_titre("Bienvenue dans Minivilles")

    while True:
        n = demander_nombre_joueurs()
        joueurs = demander_noms_joueurs(n)
        bots = demander_bots(n) if n < 4 else []
        try:
            jeu = Jeu(joueurs + bots)
            break
        except ValueError as e:
            afficher_message(f"Erreur : {e}. Recommencez.")

    afficher_liste_joueurs(joueurs + bots)
    for i in joueurs + bots:
        i.recevoir_piece(3, jeu.banque)

    while not jeu.terminer:
        jeu.debuter_tour()
        joueur_actuel = jeu.joueur_actuel
        afficher_joueur_actuel(joueur_actuel)

        if not jeu.tour_fini:
            lancer_2_des = 0
            if "Gare" in [m.nom for m in joueur_actuel.monuments]:
                if joueur_actuel in joueurs:
                    lancer_2_des = demander_choix_binaire(
                        "Voulez-vous lancer 2 dés ? (0 non, 1 oui) : "
                    )
                elif joueur_actuel in bots:
                    lancer_2_des = joueur_actuel.choix_de_des()

            try:
                # Premier lancer : la décision de relance vient seulement après.
                jeu.lancer_des(lancer_2_des)
            except ValueError as e:
                afficher_message(f"Erreur : {e}")
                continue

            if "Tour radio" in [m.nom for m in joueur_actuel.monuments]:
                if joueur_actuel in joueurs:
                    relance = demander_choix_binaire(
                        "Voulez-vous relancer les dés ? (0 non, 1 oui) : "
                    )
                else:
                    relance = joueur_actuel.choix_de_des()

                if relance == 1:
                    try:
                        # La relance utilise le même nombre de dés que le premier lancer.
                        jeu.relancer_des(lancer_2_des)
                    except ValueError as e:
                        afficher_message(f"Erreur : {e}")
                        continue

        if not jeu.tour_fini:
            j = ""
            j2 = ""
            etab1 = ""
            etab2 = ""
            if "Chaine de television" in [e.nom for e in joueur_actuel.etablissements]:
                if joueur_actuel in joueurs:
                    noms = [l.nom for l in jeu.joueurs if l != joueur_actuel]
                    j = input(f"Nom du joueur à taxer {noms} : ").strip()
                elif joueur_actuel in bots:
                    j = joueur_actuel.choisir_taxe(jeu).nom
            if "Centre d'affaires" in [e.nom for e in joueur_actuel.etablissements]:
                if joueur_actuel in joueurs:
                    noms = [l.nom for l in jeu.joueurs if l != joueur_actuel]
                    j2 = input(f"Nom du joueur avec qui échanger {noms} : ").strip()
                    etab1 = input(f"Établissement à donner {[l.nom for l in joueur_actuel.etablissements]} : ").strip()
                    joueur_a_taxer = next((i for i in jeu.joueurs if i.nom == j2 and i != joueur_actuel), None)
                    if joueur_a_taxer is not None:
                        etab2 = input(f"Établissement à recevoir {[l.nom for l in joueur_a_taxer.etablissements]} : ").strip()
                elif joueur_actuel in bots:
                    j2, etab1, etab2 = joueur_actuel.bot_echanger_etablissement(jeu)

            anciens_soldes = {i: i.solde for i in jeu.joueurs}
            try:
                jeu.activation_cartes(j, j2, etab1, etab2)
            except ValueError as e:
                afficher_message(f"Erreur pendant l'activation : {e}")
            afficher_variation_soldes(jeu.joueurs, anciens_soldes)
            afficher_soldes(joueurs + bots)

        if joueur_actuel in joueurs:
            if not jeu.tour_fini:
                afficher_etablissements_joueurs(joueurs + bots)
                afficher_stock_etablissements(etablissements, jeu.reserve)
                e = "erreur"
                while e != "True":
                    etab = demander_achat_etablissement()
                    try:
                        if etab not in etablissements and etab != "non":
                            raise ValueError("ce n'est pas un établissement")
                        e = jeu.achat_etablissement(etab)
                        if etab != "non":
                            afficher_achat(joueur_actuel, etab, etablissements[etab][1], "l'établissement")
                    except ValueError as erreur:
                        afficher_message(f"Erreur : {erreur}")

            if not jeu.tour_fini:
                afficher_monuments_joueurs(joueurs + bots)
                afficher_monuments_disponibles(monuments, joueur_actuel)
                e = "erreur"
                while e != "True":
                    monu = demander_achat_monument()
                    try:
                        if monu not in monuments and monu != "non":
                            raise ValueError("ce n'est pas un monument")
                        e = jeu.achat_monument(monu)
                        if monu != "non":
                            afficher_achat(joueur_actuel, monu, monuments[monu], "le monument")
                    except ValueError as erreur:
                        afficher_message(f"Erreur : {erreur}")

        elif joueur_actuel in bots:
            if not jeu.tour_fini:
                afficher_etablissements_joueurs(joueurs + bots)
                afficher_stock_etablissements(etablissements, jeu.reserve)
                etab = joueur_actuel.choisir_etablissement(jeu)
                try:
                    jeu.achat_etablissement(etab)
                    if etab != "non":
                        afficher_achat(joueur_actuel, etab, etablissements[etab][1], "l'établissement")
                except ValueError as e:
                    afficher_message(f"Erreur du bot : {e}")
            if not jeu.tour_fini:
                afficher_monuments_joueurs(joueurs + bots)
                afficher_monuments_disponibles(monuments, joueur_actuel)
                monu = joueur_actuel.choisir_monument()
                try:
                    jeu.achat_monument(monu)
                    if monu != "non":
                        afficher_achat(joueur_actuel, monu, monuments[monu], "le monument")
                except ValueError as e:
                    afficher_message(f"Erreur du bot : {e}")

        if jeu.terminer:
            afficher_victoire(joueur_actuel)
        elif jeu.joueur_actuel != joueur_actuel:
            afficher_message(f"Fin du tour de {joueur_actuel.nom}. Au tour de {jeu.joueur_actuel.nom} !")


if __name__ == "__main__":
    main()
