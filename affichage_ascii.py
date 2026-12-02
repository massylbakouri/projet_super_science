# ============================================================
# Fonctions d'affichage ASCII pour le jeu Miniville
# Ce fichier ne contient que l'affichage et les saisies liées
# à l'interface dans le terminal. La logique du jeu reste dans
# logique.py.
# ============================================================
from logique import *

def afficher_titre(titre):
    """
    Affiche un titre encadré en ASCII.
    Utilité : présenter le jeu ou une nouvelle étape de la partie.
    Exemple : afficher_titre("Bienvenue dans Miniville")
    """
    largeur = max(len(titre) + 4, 42)
    print("+" + "-" * (largeur - 2) + "+")
    print("|" + titre.center(largeur - 2) + "|")
    print("+" + "-" * (largeur - 2) + "+")


def demander_nombre_joueurs():
    """
    Demande le nombre de joueurs et vérifie qu'il est compris entre 2 et 4.
    Utilité : récupérer un nombre de joueurs valide avant de créer la partie.
    """
    while True:
        saisie = input("Entrez le nombre de joueurs humains (2 à 4) : ")
        try:
            nombre = int(saisie)
            if 0 <= nombre <= 4:
                return nombre
        except ValueError:
            pass
        print("Saisie invalide : entrez un nombre entier entre 2 et 4.")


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
        print(f"| {numero}. {joueur._nom}")
    print("+" + "-" * 30 + "+")


def afficher_joueur_actuel(joueur):
    """
    Affiche le nom du joueur dont c'est le tour.
    Utilité : annoncer à qui revient la main avant le lancer des dés.
    """
    print()
    print("+" + "-" * 42 + "+")
    print(f"| Tour de {joueur._nom}".ljust(43) + "|")
    print("+" + "-" * 42 + "+")


def afficher_soldes(joueurs):
    """
    Affiche le solde de chaque joueur.
    Utilité : montrer l'argent possédé par tous les joueurs pendant la partie.
    """
    print("\n========== SOLDES DES JOUEURS ==========")
    for joueur in joueurs:
        print(f"{joueur._nom:<20} : {joueur._solde:>4} pièce(s)")
    print("========================================")


def afficher_etablissements_joueurs(joueurs):
    """
    Affiche les établissements possédés par chaque joueur en regroupant
    les établissements identiques et en indiquant leur nombre.
    """
    print("\n========== ÉTABLISSEMENTS POSSÉDÉS ==========")

    for joueur in joueurs:
        print(f"\n{joueur._nom} :")

        noms = [e._nom for e in joueur._etablissements]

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
        stock = reserve._etablissement_dispo[nom]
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
        print(f"\n{joueur._nom} :")
        if joueur._monuments:
            for monument in joueur._monuments:
                print(f"  - {monument._nom}")
        else:
            print("  Aucun monument construit")
    print("\n====================================================")


def afficher_monuments_disponibles(monuments, joueur):
    """
    Affiche les monuments, leur coût et leur statut pour le joueur actuel.
    Utilité : distinguer les monuments déjà construits de ceux qu'il peut acheter.
    """
    monuments_joueur = [monument._nom for monument in joueur._monuments]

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
    """
    Demande si l'utilisateur veut ajouter des bots, puis leur difficulté.
    Utilité : configurer les bots avant le début de la partie.
    """
    reponse = input("Voulez-vous ajouter des bots ? (o/n) : ")

    difficultes = []
    if reponse.lower() == "o":
        nombre_bots = int(input(
            f"Combien de bots voulez-vous ajouter (maximum {4 - nombre_joueurs}) ? "
        ))

        for i in range(nombre_bots):
            print("1 - Facile")
            print("2 - Moyen")
            print("3 - Difficile")
            choix = input(f"Difficulté du bot {i + 1} : ")

            if choix == "1":
                difficultes.append(Joueur("bot"+ str(i+1) +"(facile)"))
            elif choix == "2":
                difficultes.append(Joueur("bot"+ str(i+1) +"(moyen)"))
            else:
                difficultes.append(Joueur("bot"+ str(i+1) +"(difficile)"))

    return difficultes
