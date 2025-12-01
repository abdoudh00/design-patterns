from compte import Compte


class Visiteur(Compte):
    def stock(self):
        print("Visiteur: Consultation des produits en stock")

    def achat(self):
        print("Visiteur: Achat de produits")

    def commande(self):
        print("Visiteur: Passer des commandes")
