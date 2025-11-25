import random
from characters.magicien_blanc import MagicienBlanc
from characters.roi_sorcier import RoiSorcier

def main():
    gandalf = MagicienBlanc()
    angmar = RoiSorcier()

    gandalf.presentation()
    angmar.presentation()

    joueurs = [gandalf, angmar]

    print("⚡ Le combat commence ! ⚡\n")

    # BOUCLE DE COMBAT
    while gandalf.vie > 0 and angmar.vie > 0:
        attaquant = random.choice(joueurs)
        cible = angmar if attaquant == gandalf else gandalf
        frappe = random.choice(list(attaquant.frappes.keys()))

        attaquant.frappe(cible, frappe)

    # ---- FIN DU COMBAT ----
    print("🏁 Combat terminé !")

    if gandalf.vie <= 0:
        print("🎉 Victoire du Roi Sorcier d'Angmar !")
    else:
        print("🎉 Victoire de Gandalf le Blanc !")

if __name__ == "__main__":
    main()
