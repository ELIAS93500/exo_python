from abc import ABC, abstractmethod
import random

class Personnage(ABC):
    def __init__(self, nom, frappes, tour):
        self._nom = nom
        self._vie = 100
        self._frappes = frappes
        self._experience = 0
        self._degats = 0

        # public seulement
        self.tour = tour  

    # ----- GETTERS & SETTERS -----

    @property
    def nom(self):
        return self._nom

    @nom.setter
    def nom(self, value):
        if not isinstance(value, str) or len(value) < 2:
            raise ValueError("Le nom doit être une chaîne valide.")
        self._nom = value

    @property
    def vie(self):
        return self._vie

    @vie.setter
    def vie(self, value):
        if value < 0:
            value = 0
        self._vie = value

    @property
    def frappes(self):
        return self._frappes

    @frappes.setter
    def frappes(self, value):
        if not isinstance(value, dict):
            raise ValueError("Les frappes doivent être un dictionnaire.")
        self._frappes = value

    @property
    def experience(self):
        return self._experience

    @experience.setter
    def experience(self, value):
        if value < 0:
            raise ValueError("L'expérience ne peut pas être négative.")
        self._experience = value

    @property
    def degats(self):
        return self._degats

    @degats.setter
    def degats(self, value):
        if value < 0:
            value = 0
        self._degats = value

    # ----- MÉTHODES -----

    def esquive(self):
        """30% de chance d'esquiver une attaque"""
        return random.random() < 0.3

    def frappe(self, cible, nom_frappe):
        """Le joueur effectue une frappe sur la cible"""
        if nom_frappe not in self.frappes:
            raise ValueError("Cette frappe n'existe pas.")

        force, increment_xp = self.frappes[nom_frappe]

        print(f"⚔️  {self.nom} utilise **{nom_frappe}** !")

        if cible.esquive():
            print(f"💨 {cible.nom} esquive l'attaque !\n")
            return

        self.experience += increment_xp
        cible.recoit_degats(self, force)

    def recoit_degats(self, adversaire, force):
        total = force + adversaire.experience
        self.degats += total
        self.vie -= total

        print(f"🩸 {self.nom} reçoit **{total} dégâts** !")
        print(f"❤️ Vie restante : {self.vie}")
        print(f"📈 Expérience de {adversaire.nom} : {adversaire.experience}\n")
    
    @abstractmethod
    def presentation(self):
        pass
