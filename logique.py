import numpy.random as npr
import copy
from abc import ABC, abstractmethod

monuments={"Gare":4,
           "Centre Commercial":10,
           "Parc d'attractions":16,
           "Tour radio":22}

#"nom etablissement" : [ [numero1, numero2], cout, couleur, type ]
etablissements={"Champ de blé":[[1],1,"b","blé"],
                "Ferme":[[2],2,"b","vache"],
                "Boulangerie":[[2,3],2,"v","magasin"],
                "Cafe":[[3],2,"r","café"],
                "Superette":[[4],2,"v","magasin"],
                "Foret":[[5],3,"b","gear"],
                "Fromagerie":[[7],5,"v","usine"],
                "Fabrique de meubles":[[8],3,"v","usine"],
                "Mine":[[9],6,"b","gear"],
                "Restaurant":[[9,10],3,"r","café"],
                "Verger":[[10],3,"b","blé"],
                "Marché de fruits et legumes":[[11,12],2,"v","fruit"],
                "Centre d'affaires":[[6],8,"p","croix"],
                "Stade":[[6],6,"p","croix"],
                "Chaine de television":[[6],7,"p","croix"]
                }

#################################################################

class Jeu:
    
    def __init__(self, joueurs):
        if len(joueurs) < 2 or len(joueurs) > 4:
            raise ValueError("le nombre de joueurs doit etre compris entre 2 et 4")
        self._joueurs : list[Joueur] = joueurs
        self._joueur_actuel : Joueur = self._joueurs[0]
        self._reserve : Reserve = Reserve()
        self._banque : Banque = Banque()
        self._terminer = False
        self._num_tour = 0
        self._fin_tour = False

    def joueur_suivant(self):
        if self._joueur_actuel == self._joueurs[-1]:
            self._joueur_actuel = self._joueurs[0]
        else :
            index = self._joueurs.index(self._joueur_actuel)
            self._joueur_actuel = self._joueurs[(index + 1) % len(self._joueurs)]

    def verifier_victoire(self,joueur):
        if len(joueur._monuments) >= 4:
            return True
        return False

    # def passer_tour(self):
    #     passer : str = input("voulez vous passer votre tour(o/n)")
    #     return passer == "o"

    def activer_etablissements(self,j="",j2 ="",eta1="",eta2 =""):
        resultat = self._joueur_actuel._de1 + self._joueur_actuel._de2
        for proprietaire in self._joueurs:
            for etab in proprietaire._etablissements:
                if resultat in etab._numero:
                    if etab._couleur == "b":
                        etab.declencher_effet(self, proprietaire,j,j2,eta1,eta2)
                    elif etab._couleur == "r":
                        if proprietaire != self._joueur_actuel:
                            etab.declencher_effet(self, proprietaire,j,j2,eta1,eta2)
                    elif etab._couleur in ["v", "p"]:
                        if proprietaire == self._joueur_actuel:
                            etab.declencher_effet(self, proprietaire,j,j2,eta1,eta2)

    def lancer_des(self,lancer_2_des=0,relance=0):
        if "Gare" in [m._nom for m in self._joueur_actuel._monuments]:
            Monument("Gare").effet(self,self._joueur_actuel,lancer_2_des,relance)
        else :
            self._joueur_actuel.lancer_de(0)

        if "Tour radio" in [m._nom for m in self._joueur_actuel._monuments]:
            Monument("Tour radio").effet(self,self._joueur_actuel,lancer_2_des,relance)

    def activation_cartes(self,j="",j2="",eta1="",eta2 =""):

        self.activer_etablissements(j,j2,eta1,eta2)

        if "Centre Commercial" in [m._nom for m in self._joueur_actuel._monuments]:
            Monument("Centre Commercial").effet(self,self._joueur_actuel)        

    def achat_etablissement(self,etab : str):
        if etab != "non":
            return self._joueur_actuel.acheter_etablissement(Etablissement(etab), self)
        else:
            return "True"

        
    def achat_monument(self, monu : str):
        if monu != "non":
            return self._joueur_actuel.acheter_monument(Monument(monu), self)
        else:
            self.fin_tour()
            return "True"

    def fin_tour(self):
        if self.verifier_victoire(self._joueur_actuel) == True :
            self._terminer = True
        elif "Parc d'attractions" in [m._nom for m in self._joueur_actuel._monuments]:
            Monument("Parc d'attractions").effet(self,self._joueur_actuel)
        else:
            self._fin_tour = True
            self.joueur_suivant()

##############################################################

class Joueur:
    def __init__(self, nom):
        self._nom : str = nom
        self._etablissements : list[Etablissement] = [Etablissement("Champ de blé"), Etablissement("Boulangerie")]
        self._monuments : list[Monument] = []
        self._solde : int = 0
        self._de1 : int = 0
        self._de2 : int = 0

    def lancer_de(self,combien = 0):
        if combien == 0:
            self._de1 = npr.randint(1,7)
            self._de2 = 0
            print(f"vous avez lancer le dé et vous avez obtenu {self._de1}")
        elif combien == 1:
            self._de1 = npr.randint(1,7)
            self._de2 = npr.randint(1,7)
            print(f"vous avez lancer les dés et vous avez obtenu {self._de1} et {self._de2}")

    def recevoir_piece(self, montant, banque : Banque):
        banque.payer(montant)
        self._solde += montant

    def payer(self, montant, banque : Banque):
        paiement = min(self._solde, montant)
        self._solde -= paiement
        banque.recevoir(paiement)
        return paiement

    def acheter_etablissement(self, etablissement, jeu : Jeu):
        if self._solde >= etablissement._cout and jeu._reserve.est_disponible(etablissement._nom):
            if etablissement._type == "croix":
                if etablissement._nom not in [e._nom for e in self._etablissements]:
                    self.payer(etablissement._cout, jeu._banque)
                    self._etablissements.append(etablissement)
                    jeu._reserve.retirer(etablissement._nom)
                    jeu.fin_tour()
                    return "True"
                else :
                    return "vous possedez deja cet etablissement"
            else:
                self.payer(etablissement._cout, jeu._banque)
                self._etablissements.append(etablissement)
                jeu._reserve.retirer(etablissement._nom)
                jeu.fin_tour()
                return "True"
        elif self._solde < etablissement._cout:
            return "vous n'avez pas assez de pieces"
        elif not jeu._reserve.est_disponible(etablissement._nom):
            return "l'etablissement n'est plus disponible dans la reserve"
            
    def acheter_monument(self, monument, jeu : Jeu):
        if (self._solde >= monument._cout and monument._nom not in [m._nom for m in self._monuments]):
            self.payer(monument._cout, jeu._banque)
            self._monuments.append(monument)
            jeu.fin_tour()
            return "True"
        elif self._solde < monument._cout:
            return "vous n'avez pas assez de pieces"
        elif monument._nom in [m._nom for m in self._monuments]:
            return "vous possedez deja ce monument"

    def echanger_etablissement(self,joueur : Joueur, etab1 : Etablissement, etab2 : Etablissement):
        if etab1 in self._etablissements and etab2 in joueur._etablissements and etab1._type != "croix" and etab2._type != "croix":
            joueur._etablissements.remove(etab2)
            self._etablissements.append(etab2)
            self._etablissements.remove(etab1)
            joueur._etablissements.append(etab1)
        else :
            raise ValueError("vous pouvez pas echanger")

    def etablissement_achetable(self, jeu : Jeu):
        l = []
        for i in jeu._reserve._etablissement_dispo.keys():
            if jeu._reserve.est_disponible(i) and Etablissement(i)._cout <= self._solde:
                l.append(i)
        return l

    def monument_achetable(self):
        l = []
        for i in monuments.keys():
            if i not in self._monuments and Monument(i)._cout <= self._solde:
                l.append(i)
        return l

    def choisir_etablissement(self, jeu : Jeu):
        l = self.etablissement_achetable(jeu) + ["non"]
        r = npr.randint(0,len(l))
        return l[r]

    def choisir_monument(self):
        l = self.monument_achetable() + ["non"]
        r = npr.randint(0,len(l))
        return l[r]

    def choisir_taxe(self,jeu):
        l=jeu._joueurs.copy()
        l.remove(jeu._joueur_actuel)
        j = npr.randint(0,len(l))
        return l[j]

    def choix_de_des(self):
        n=npr.randint(0,2)
        return n

    def bot_echanger_etablissement(self,jeu):
        j2 = self.choisir_taxe(jeu)
        liste1 = []
        for i in jeu._joueur_actuel._etablissements:
            if i._type != "croix":
                liste1.append(i._nom)

        choix1 = npr.randint(0,len(liste1))
        etab1 = liste1[choix1]

        liste2=[]
        for i in j2._etablissements:
            if i._type != "croix":
                liste2.append(i._nom)
        choix2 = npr.randint(0,len(liste2))
        etab2 = liste2[choix2]
        return j2._nom, etab1, etab2
            



    
######################################################

    # def choisir_etablissement(self, jeu : Jeu):
    #     l = self.etablissement_achetable(jeu) + ["non"]
    #     r = npr.randint(0,len(l))
    #     return l[r]

    # def choisir_monument(self):
    #     l = self.monument_achetable() + ["non"]
    #     r = npr.randint(0,len(l))
    #     return l[r]

    
######################################################

class Carte(ABC):
    def __init__(self,nom:str):
        self._nom=nom

#################################################

class Monument(Carte):
    def __init__(self,nom:str):
        super().__init__(nom)
        self._cout = monuments[self._nom]

    def effet(self,jeu,joueur,lancer_2_des =0,relance = 0):
        if self._nom=="Gare":
            joueur.lancer_de(lancer_2_des)
            
        if self._nom=="Centre Commercial":
            for i in joueur._etablissements:
                if i._type in ["café","magasin"]:
                    joueur.recevoir_piece(1,jeu._banque)

        if self._nom=="Parc d'attractions":
            if joueur._de1 != joueur._de2 or jeu._num_tour == 1:
                jeu._num_tour = 0
                jeu.joueur_suivant()
            else:
                jeu._num_tour = 1

        if self._nom == "Tour radio" :
            
            if relance == 1 and jeu._num_tour == 0:
                jeu._num_tour = 1
            if jeu._num_tour == 1:
                jeu._num_tour = 0
                jeu.joueur_suivant()

#####################################################################

class Etablissement(Carte):
    def __init__(self,nom:str):
        super().__init__(nom)
        self._numero = etablissements[self._nom][0]
        self._cout = etablissements[self._nom][1]
        self._couleur = etablissements[self._nom][2]
        self._type = etablissements[self._nom][3]

    def declencher_effet(self,jeu,joueur,j:str,j2: str,eta1:str,eta2:str): #joueur est celui qui possede la carte

        #cartes bleues
        if self._nom in ["Champ de blé" , "Ferme", "Foret"]:
            joueur.recevoir_piece(1,jeu._banque)
        elif self._nom == "Mine":
            joueur.recevoir_piece(5,jeu._banque)
        elif self._nom == "Verger":
            joueur.recevoir_piece(3,jeu._banque)

        #cartes rouges
        if self._nom == "Cafe":
            res = jeu._joueur_actuel.payer(1, jeu._banque)
            joueur.recevoir_piece(res,jeu._banque)
        elif self._nom == "Restaurant":
            res = jeu._joueur_actuel.payer(2, jeu._banque)
            joueur.recevoir_piece(res,jeu._banque)

        #cartes vertes
        if self._nom == "Boulangerie":
            joueur.recevoir_piece(1,jeu._banque)
        if self._nom == "Superette":
            joueur.recevoir_piece(3,jeu._banque)
        if self._nom == "Fromagerie":
            for i in joueur._etablissements:
                if i._type == "vache":
                    joueur.recevoir_piece(3,jeu._banque)
        if self._nom == "Fabrique de meubles":
            for i in joueur._etablissements:
                if i._type == "gear":
                    joueur.recevoir_piece(3,jeu._banque)
        if self._nom == "Marché de fruits et legumes":
            for i in joueur._etablissements:
                if i._type == "blé":
                    joueur.recevoir_piece(2,jeu._banque)

        #cartes violetes
        if self._nom == "Stade":
            for i in jeu._joueurs:
                if i != joueur:
                    res = i.payer(2, jeu._banque)
                    joueur.recevoir_piece(res,jeu._banque)
        if self._nom == "Chaine de television":
            for i in jeu._joueurs:
                if i._nom == j and j != jeu._joueur_actuel:
                    res = i.payer(5, jeu._banque)
            joueur.recevoir_piece(res,jeu._banque)
        if self._nom == "Centre d'affaires":
            
            for i in jeu._joueurs:
                if i._nom == j2:
                    joueur_a_taxer : Joueur = i
            
            for i in joueur._etablissements:
                if i._nom == eta1:
                    etab1 : Etablissement = i
            
            for i in joueur_a_taxer._etablissements:
                if i._nom == eta2:
                    etab2 : Etablissement = i
            joueur.echanger_etablissement(joueur_a_taxer,etab1, etab2)
            
################################################

class Reserve:
    def __init__(self):
        self._etablissement_dispo={"Champ de blé":6,
                "Ferme":6,
                "Boulangerie":6,
                "Cafe":6,
                "Superette":6,
                "Foret":6,
                "Fromagerie":6,
                "Fabrique de meubles":6,
                "Mine":6,
                "Restaurant":6,
                "Verger":6,
                "Marché de fruits et legumes":6,
                "Centre d'affaires":4,
                "Stade":4,
                "Chaine de television":4
                }

    def est_disponible(self,nom_etablissement):
        if self._etablissement_dispo[nom_etablissement] > 0 : return True
        else : return False

    def retirer(self,nom_etablissement):
        if self.est_disponible(nom_etablissement):
            self._etablissement_dispo[nom_etablissement] -= 1
        else:
            raise ValueError("la carte n'est pas disponible")

########################################

class Banque:
    def __init__(self):
        self._solde : int = 171

    def payer(self, montant : int):
        self._solde -= montant

    def recevoir(self, montant : int):
        self._solde += montant
