from logique import *

def afficher_titre(titre):
    """
    Affiche un titre encadré en ASCII.
    Utilité : présenter le jeu ou une nouvelle étape de la partie.
    Exemple : afficher_titre("Bienvenue dans Minivilles")
    """
    largeur = max(len(titre) + 4, 42)
    print("+" + "-" * (largeur - 2) + "+")
    print("|" + titre.center(largeur - 2) + "|")
    print("+" + "-" * (largeur - 2) + "+")


def demander_nombre_joueurs():
    """
    Demande le nombre de joueurs et vérifie qu'il est compris entre 0 et 4.
    Utilité : récupérer un nombre de joueurs valide avant de créer la partie.
    """
    while True:
        saisie = input("Entrez le nombre de joueurs humains (0 à 4) : ")
        try:
            nombre = int(saisie)
            if 0 <= nombre <= 4:
                return nombre
        except ValueError:
            pass
        print("Saisie invalide : entrez un nombre entier entre 0 et 4.")


def demander_noms_joueurs(nombre):
    """
    Demande le nom de chaque joueur.
    Utilité : récupérer les noms avant de créer les objets Joueur dans main.py.
    Retourne une liste de chaînes de caractères.
    """
    noms = []
    for i in range(nombre):
        while True:
            nom = input(f"Nom du joueur {i + 1} : ").strip()
            if nom:
                noms.append(Joueur(nom))
                break
            print("Le nom ne peut pas être vide.")
    return noms


def afficher_liste_joueurs(joueurs):
    """
    Affiche la liste des joueurs inscrits.
    Utilité : confirmer les participants au début de la partie.
    """
    afficher_titre("Liste des joueurs")
    for numero, joueur in enumerate(joueurs, start=1):
        print(f"| {numero}. {joueur.nom}")
    print("+" + "-" * 30 + "+")


def afficher_joueur_actuel(joueur):
    """
    Affiche le nom du joueur dont c'est le tour.
    Utilité : annoncer à qui revient la main avant le lancer des dés.
    """
    print()
    print("+" + "-" * 42 + "+")
    print(f"| Tour de {joueur.nom}".ljust(43) + "|")
    print("+" + "-" * 42 + "+")


def afficher_soldes(joueurs):
    """
    Affiche le solde de chaque joueur.
    Utilité : montrer l'argent possédé par tous les joueurs pendant la partie.
    """
    print("\n========== SOLDES DES JOUEURS ==========")
    for joueur in joueurs:
        print(f"{joueur.nom:<20} : {joueur.solde:>4} pièce(s)")
    print("========================================")


def afficher_etablissements_joueurs(joueurs):
    """
    Affiche les établissements possédés par chaque joueur en regroupant
    les établissements identiques et en indiquant leur nombre.
    """
    print("\n========== ÉTABLISSEMENTS POSSÉDÉS ==========")

    for joueur in joueurs:
        print(f"\n{joueur.nom} :")

        noms = [e.nom for e in joueur.etablissements]

        for nom in set(noms):
            nombre = noms.count(nom)
            print(f"  - {nom} x{nombre}")

        if noms == []:
            print("  Aucun établissement")

    print("\n============================================")


def afficher_stock_etablissements(etablissements, reserve):
    """
    Affiche les établissements disponibles, leur coût et le stock restant.
    Utilité : présenter les choix possibles avant un achat.
    Paramètres :
      - etablissements : dictionnaire des établissements défini dans logique.py
      - reserve : objet Reserve de la partie
    """
    print("\n============== ÉTABLISSEMENTS À ACHETER ==============")
    print(f"{'Établissement':<32} | {'Coût':>8} | {'Stock':>6}")
    print("-" * 55)
    for nom, infos in etablissements.items():
        cout = infos[1]
        stock = reserve.etablissement_dispo[nom]
        statut = "Disponible" if stock > 0 else "Épuisé"
        print(f"{nom:<32} | {cout:>5} pièces | {stock:>2} ({statut})")
    print("=" * 55)


def demander_achat_etablissement():
    """
    Demande quel établissement le joueur souhaite acheter.
    Utilité : récupérer le nom de la carte choisie ; saisir 'non' pour passer.
    """
    return input(
        "\nQuel établissement voulez-vous acheter ? "
        "(entrez son nom ou 'non' pour passer) : "
    ).strip()


def afficher_monuments_joueurs(joueurs):
    """
    Affiche les monuments déjà construits par chaque joueur.
    Utilité : visualiser les monuments possédés avant un nouvel achat.
    """
    print("\n=============== MONUMENTS CONSTRUITS ===============")
    for joueur in joueurs:
        print(f"\n{joueur.nom} :")
        if joueur.monuments:
            for monument in joueur.monuments:
                print(f"  - {monument.nom}")
        else:
            print("  Aucun monument construit")
    print("\n====================================================")


def afficher_monuments_disponibles(monuments, joueur):
    """
    Affiche les monuments, leur coût et leur statut pour le joueur actuel.
    Utilité : distinguer les monuments déjà construits de ceux qu'il peut acheter.
    """
    monuments_joueur = [monument.nom for monument in joueur.monuments]

    print("\n================ MONUMENTS À CONSTRUIRE ================")
    print(f"{'Monument':<28} | {'Coût':>8} | Statut")
    print("-" * 58)
    for nom, cout in monuments.items():
        statut = "Déjà construit" if nom in monuments_joueur else "Disponible"
        print(f"{nom:<28} | {cout:>5} pièces | {statut}")
    print("=" * 58)


def demander_achat_monument():
    """
    Demande quel monument le joueur souhaite construire.
    Utilité : récupérer le nom du monument choisi ; saisir 'non' pour terminer
    la phase d'achat et passer son tour.
    """
    return input(
        "\nQuel monument voulez-vous construire ? "
        "(entrez son nom ou 'non' pour terminer) : "
    ).strip()


def afficher_message(message):
    """
    Affiche un message encadré.
    Utilité : afficher clairement une information, une erreur ou un résultat.
    """
    print(f"\n>>> {message}")

def demander_bots(nombre_joueurs):
    bots = []
    if nombre_joueurs == 4:
        return bots
    reponse = input("Voulez-vous ajouter des bots ? (o/n) : ").strip().lower()
    if reponse != "o":
        return bots

    while True:
        try:
            nombre_bots = int(input(f"Combien de bots (maximum {4 - nombre_joueurs}) ? "))
            if nombre_bots < 0 or nombre_bots > 4 - nombre_joueurs:
                raise ValueError("nombre de bots invalide")
            if nombre_bots + nombre_joueurs < 2:
                raise ValueError("il faut au moins 2 joueurs au total")
            break
        except ValueError as e:
            afficher_message(f"Erreur : {e}")

    for i in range(nombre_bots):
        while True:
            try:
                
                bots.append(Joueur("bot" + str(i + 1)))
                break
            except ValueError as e:
                afficher_message(f"Erreur : {e}")
    return bots


def demander_choix_binaire(message):
    while True:
        try:
            choix = int(input(message))
            if choix not in [0, 1]:
                raise ValueError("entrez 0 ou 1")
            return choix
        except ValueError:
            afficher_message("Erreur : entrez 0 ou 1.")


def afficher_achat(joueur, carte, cout, type_carte):
    afficher_titre("ACHAT RÉUSSI")
    print(f"{joueur.nom} a acheté {type_carte} : {carte}")
    print(f"Prix : {cout} pièce(s) | Solde restant : {joueur.solde} pièce(s)")


def afficher_victoire(joueur):
    print("\n" + "*" * 50)
    afficher_titre("FIN DE PARTIE - VICTOIRE !")
    print(f"Bravo {joueur.nom} ! Tu as construit les 4 monuments !")
    print("*" * 50)


def afficher_variation_soldes(joueurs, anciens_soldes):
    for joueur in joueurs:
        difference = joueur.solde - anciens_soldes[joueur]
        if difference > 0:
            afficher_message(f"{joueur.nom} a gagné {difference} pièce(s).")
        elif difference < 0:
            afficher_message(f"{joueur.nom} a perdu {-difference} pièce(s).")
