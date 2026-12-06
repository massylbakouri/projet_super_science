from logique import *
from unittest.mock import patch


def verifier_erreur(fonction):
    try:
        fonction()
        assert False, "Une exception ValueError était attendue"
    except ValueError:
        pass


def tester_jeu():
    a = Joueur("Alice")
    b = Joueur("Bob")
    verifier_erreur(lambda: Jeu([a]))
    jeu = Jeu([a, b])
    assert jeu.joueur_actuel == a
    assert len(a._etablissements) == 2
    assert jeu.verifier_victoire(a) == False
    jeu.joueur_suivant()
    assert jeu.joueur_actuel == b
    jeu.joueur_suivant()
    assert jeu.joueur_actuel == a

    verifier_erreur(lambda: Etablissement("Carte inconnue"))
    verifier_erreur(lambda: Monument("Monument inconnu"))
    verifier_erreur(lambda: jeu._reserve.est_disponible("Inconnu"))
    verifier_erreur(lambda: a.lancer_de(3))
    a.lancer_de(0)
    assert 1 <= a.de1 <= 6 and a.de2 == 0
    a.lancer_de(1)
    assert 1 <= a.de1 <= 6 and 1 <= a.de2 <= 6

    a.recevoir_piece(10, jeu._banque)
    assert a.solde == 10
    assert jeu.achat_etablissement("Ferme") == "True"
    assert a.solde == 8
    assert "Ferme" in [e.nom for e in a.etablissements]
    assert jeu.reserve.etablissement_dispo.get("Ferme") == 5
    a.acheter_etablissement(Etablissement("Chaine de television"), jeu)
    verifier_erreur(lambda: a.acheter_etablissement(Etablissement("Chaine de television"), jeu))
    a._solde = 0
    verifier_erreur(lambda: a.acheter_etablissement(Etablissement("Stade"), jeu))

    # Nouveau jeu pour vérifier la construction des monuments et la victoire.
    jeu2 = Jeu([Joueur("Alice"), Joueur("Bob")])
    c = jeu2._joueur_actuel
    c.recevoir_piece(60, jeu2._banque)
    for nom in monuments:
        assert c.acheter_monument(Monument(nom), jeu2) == "True"
        jeu2._joueur_actuel = c  # On prépare le tour suivant pour le test.
    assert len(c.monuments) == 4
    assert jeu2.verifier_victoire(c) == True
    assert jeu2.terminer is True
    verifier_erreur(lambda: c.acheter_monument(Monument("Gare"), jeu2))
    tester_fin_tour_avec_parc()
    tester_tour_radio_apres_premier_lancer()
    tester_lancer_deux_des_sans_gare_refuse()
    print("Tous les tests assert sont réussis !")


def tester_fin_tour_avec_parc():
    """Le tour est toujours marqué terminé, avec ou sans tour supplémentaire."""
    a = Joueur("Alice")
    b = Joueur("Bob")
    jeu = Jeu([a, b])
    a._monuments.append(Monument("Parc d'attractions"))

    # Pas de double : le joueur suivant prend la main et le tour est fini.
    a._de1, a._de2 = 2, 3
    jeu.fin_tour()
    assert jeu.joueur_actuel is b
    assert jeu.tour_fini is True

    # Double : le joueur garde la main pour un tour supplémentaire.
    jeu.debuter_tour()
    b._monuments.append(Monument("Parc d'attractions"))
    b._de1, b._de2 = 4, 4
    jeu.fin_tour()
    assert jeu.joueur_actuel is b
    assert jeu.tour_fini is True

    # À la fin du tour supplémentaire, même un double ne donne pas un 3e tour.
    jeu.debuter_tour()
    b._de1, b._de2 = 5, 5
    jeu.fin_tour()
    assert jeu.joueur_actuel is a
    assert jeu.tour_fini is True


def tester_tour_radio_apres_premier_lancer():
    """La relance se fait après le premier lancer et remplace son résultat."""
    a = Joueur("Alice")
    b = Joueur("Bob")
    jeu = Jeu([a, b])
    a._monuments.extend([
        Monument("Gare"),
        Monument("Tour radio")
    ])

    # Premier lancer de deux dés : 2 et 5.
    with patch("logique.npr.randint", side_effect=[2, 5]):
        jeu.lancer_des(1)
    assert (a.de1, a.de2) == (2, 5)

    # Relance de deux dés : les nouvelles valeurs remplacent les anciennes.
    with patch("logique.npr.randint", side_effect=[3, 6]):
        jeu.relancer_des(1)
    assert (a.de1, a.de2) == (3, 6)

    # Sans Tour radio, la relance est refusée.
    c = Joueur("Charlie")
    jeu_sans_radio = Jeu([c, b])
    verifier_erreur(lambda: jeu_sans_radio.relancer_des(0))


def tester_lancer_deux_des_sans_gare_refuse():
    a = Joueur("Alice")
    b = Joueur("Bob")
    jeu = Jeu([a, b])
    verifier_erreur(lambda: jeu.lancer_des(1))



if __name__ == "__main__":
    tester_jeu()
