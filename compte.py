from abc import ABC, abstractmethod


class Compte(ABC):
    @abstractmethod
    def stock(self):
        pass

    @abstractmethod
    def achat(self):
        pass

    @abstractmethod
    def commande(self):
        pass




# Abstract Factory


# Test everything
