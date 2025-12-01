from abc import abstractmethod, ABC

from Gestionnaire import Gestionnaire
from vendeur import Vendeur
from visiteur import Visiteur


class CompteFactory(ABC):
    @abstractmethod
    def createCompte(self, compte_type):
        pass


# Concrete Factory
class ConcreteCompteFactory(CompteFactory):
    def createCompte(self, compte_type):
        if compte_type == "Gestionnaire":
            return Gestionnaire()
        elif compte_type == "Vendeur":
            return Vendeur()
        elif compte_type == "Visiteur":
            return Visiteur()
        else:
            print(f"Type de compte inconnu: {compte_type}")
            return None
