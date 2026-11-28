ETAPES_PENDU = [
    r"""
       +---+
       |   |
           |
           |
           |
           |
    =========
    """,
    r"""
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    r"""
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    r"""
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    r"""
       +---+
       |   |
       O   |
      /|\  |
           |
           |
    =========
    """,
    r"""
       +---+
       |   |
       O   |
      /|\  |
      /    |
           |
    =========
    """,
    r"""
       +---+
       |   |
       O   |
      /|\  |
      / \  |
           |
    =========
    """,
]


def afficher_menu():
    print("\n==============================")
    print("       JEU DU PENDU CLI       ")
    print("==============================")
    print("1. Nouvelle partie")
    print("2. Tableau des scores")
    print("3. Quitter")
    print("==============================")


def afficher_etat_jeu(erreurs, mot_masque, lettres_proposees, essais_max):
    print(ETAPES_PENDU[erreurs])
    print(f"Mot à trouver :   {mot_masque}")
    print(f"Essais restants : {essais_max - erreurs}")
    utilisees = ", ".join(sorted(lettres_proposees)) if lettres_proposees else "Aucune"
    print(f"Lettres jouées :  {utilisees}\n")


def afficher_scores(scores):
    print("\n======= MEILLEURS SCORES =======")
    if not scores:
        print("Aucun score enregistré pour le moment.")
    else:
        print(f"{'Rang':<6}{'Joueur':<15}{'Score':<8}{'Mot'}")
        print("-" * 38)
        for index, entree in enumerate(scores, start=1):
            print(
                f"{index:<6}{entree['nom']:<15}{entree['score']:<8}{entree['mot']}"
            )
    print("================================\n")
