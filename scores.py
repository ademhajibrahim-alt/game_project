import json
import os

FICHIER_SCORES = "scores.json"


def charger_scores():
    """Charge les scores sauvegardés depuis le fichier JSON."""
    if not os.path.exists(FICHIER_SCORES):
        return []
    try:
        with open(FICHIER_SCORES, "r", encoding="utf-8") as fichier:
            return json.load(fichier)
    except (json.JSONDecodeError, IOError):
        return []


def sauvegarder_score(nom_joueur, score, mot):
    """Enregistre un nouveau score et conserve le top 10."""
    scores = charger_scores()
    scores.append({"nom": nom_joueur, "score": score, "mot": mot})
    scores.sort(key=lambda item: item["score"], reverse=True)
    scores = scores[:10]

    with open(FICHIER_SCORES, "w", encoding="utf-8") as fichier:
        json.dump(scores, fichier, indent=4, ensure_ascii=False)
