from compte import Compte


class Gestionnaire(Compte):
    def stock(self):
        print("Gestionnaire: Gestion complète du stock")

    def achat(self):
        print("Gestionnaire: Achats fournisseurs et gestion des approvisionnements")

    def commande(self):
        print("Gestionnaire: Traitement et gestion des commandes clients")

    def voir_revenus(self):
        print("Gestionnaire: Consultation des revenus totaux")
