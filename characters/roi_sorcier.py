from .personnage import Personnage

class RoiSorcier(Personnage):
    def __init__(self):
        frappes = {
            "Lame Morgul": (10, 3),
            "Cri Nazgûl": (20, 6),
        }
        super().__init__("Roi Sorcier d'Angmar", frappes, "joueur2")

    def presentation(self):
        print("👑 Le Roi Sorcier d'Angmar surgit des ténèbres !\n")
