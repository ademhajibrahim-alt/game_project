import random

MOTS = [
    "GITHUB",
    "PYTHON",
    "BRANCHE",
    "COMMIT",
    "TERMINAL",
    "ALGORITHME",
    "VARIABLE",
    "FONCTION",
    "LOGICIEL",
    "RESEAU",
]


def choisir_mot():
    """Choisit un mot aléatoire en majuscules dans la liste."""
    return random.choice(MOTS)


def masquer_mot(mot_secret, lettres_proposees):
    """Retourne le mot avec des tirets bas pour les lettres non trouvées."""
    return " ".join(
        lettre if lettre in lettres_proposees else "_" for lettre in mot_secret
    )


def est_gagne(mot_secret, lettres_proposees):
    """Vérifie si toutes les lettres du mot secret ont été trouvées."""
    return all(lettre in lettres_proposees for lettre in mot_secret)


def calculer_score(mot_secret, erreurs):
    """Calcule le score final selon la longueur du mot et les erreurs."""
    points_base = len(mot_secret) * 10
    penalite = erreurs * 5
    return max(10, points_base - penalite)
