from compte import Compte


class Vendeur(Compte):
    def stock(self):
        print("Vendeur: Consultation du stock disponible")

    def achat(self):
        print("Vendeur: Vente aux clients")

    def commande(self):
        print("Vendeur: Création de commandes clients")

