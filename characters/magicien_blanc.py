from .personnage import Personnage

class MagicienBlanc(Personnage):
    def __init__(self):
        frappes = {
            "Rayon de Lumière": (12, 3),
            "Explosion Sacrée": (18, 5),
        }
        super().__init__("Gandalf le Blanc", frappes, "joueur1")

    def presentation(self):
        print("🧙‍♂️ Gandalf le Blanc entre dans l'arène !\n")
