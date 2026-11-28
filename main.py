from regles import choisir_mot, masquer_mot, est_gagne, calculer_score
from affichage import ETAPES_PENDU, afficher_menu, afficher_etat_jeu, afficher_scores
from scores import charger_scores, sauvegarder_score


def jouer_partie():
    mot_secret = choisir_mot()
    lettres_proposees = set()
    erreurs = 0
    essais_max = len(ETAPES_PENDU) - 1

    while erreurs < essais_max:
        mot_masque = masquer_mot(mot_secret, lettres_proposees)
        afficher_etat_jeu(erreurs, mot_masque, lettres_proposees, essais_max)

        if est_gagne(mot_secret, lettres_proposees):
            points = calculer_score(mot_secret, erreurs)
            print(f"Bravo ! Vous avez trouvé le mot '{mot_secret}' (+{points} pts) ! - main.py:18")
            nom = input("Entrez votre pseudo pour le classement : ").strip() or "Joueur"
            sauvegarder_score(nom[:12], points, mot_secret)
            return

        proposition = input("Proposez une lettre : ").strip().upper()

        if len(proposition) != 1 or not proposition.isalpha():
            print("> Veuillez entrer une seule lettre valide (AZ). - main.py:26")
            continue

        if proposition in lettres_proposees:
            print(f"> Vous avez déjà proposé la lettre '{proposition}'. - main.py:30")
            continue

        lettres_proposees.add(proposition)

        if proposition not in mot_secret:
            erreurs += 1
            print(f"> Raté ! La lettre '{proposition}' n'est pas dans le mot. - main.py:37")

    print(ETAPES_PENDU[essais_max])
    print(f"Perdu ! Le mot secret était : {mot_secret} - main.py:40")


def main():
    while True:
        afficher_menu()
        choix = input("Choisissez une option (1-3) : ").strip()

        if choix == "1":
            jouer_partie()
        elif choix == "2":
            afficher_scores(charger_scores())
        elif choix == "3":
            print("À bientôt ! - main.py:53")
            break
        else:
            print("Choix invalide. Veuillez entrer 1, 2 ou 3. - main.py:56")


if __name__ == "__main__":
    main()