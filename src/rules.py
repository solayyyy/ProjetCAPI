from collections import Counter
from dataclasses import dataclass
from typing import Callable, Optional


@dataclass(frozen=True)
class ResultatVote:
    statut: str  # "valide" ou "revote"
    valeur_retenue: Optional[str] = None


def regle_strict(votes: list[str]) -> ResultatVote:
    """
    Rôle : Verifie si tous les votes sont identiques pour valider la fonctionnalité.

    Paramètres :
    - votes (list[str]) : Liste des votes exprimés par les joueurs.

    Valeur de retour :
    - ResultatVote : Objet contenant le statut du vote et la valeur retenue si valide.

    Décision de la table appliquée :
    - Si tous les votes sont identiques, la fonctionnalité est validée avec cette valeur. Ligne 1 de la table R2.md.
    - Sinon, un revote est nécessaire. Ligne 2 de la table R2.md
    """
    if len(set(votes)) == 1:
        return ResultatVote(statut="valide", valeur_retenue=votes[0])
    return ResultatVote(statut="revote")


def regle_majorite(votes: list[str]) -> ResultatVote:
    """
    Rôle : Détermine la valeur majoritaire parmi les votes pour valider la fonctionnalité.

    Paramètres :
    - votes (list[str]) : Liste des votes exprimés par les joueurs.

    Valeur de retour :
    - ResultatVote : Objet contenant le statut du vote et la valeur retenue si valide.

    Décision de la table appliquée :
    - Si un vote a strictement plus de voix que les autres, la fonctionnalité est validée avec cette valeur. Ligne 5 de la table R2.md.
    - Sinon, un revote est nécessaire. Ligne 6 de la table R2.md
    """
    compteur = Counter(votes)
    top_votes = compteur.most_common(2)
    # Si un seul candidat ou le 1er a strictement plus de voix que le 2ème (pas d'égalité)
    if len(top_votes) == 1 or top_votes[0][1] > top_votes[1][1]:
        return ResultatVote(statut="valide", valeur_retenue=top_votes[0][0])
    return ResultatVote(statut="revote")


def _regle_mediane(votes: list[str]) -> ResultatVote:
    # Tri selon l'ordre des cartes numériques (hors 'cafe' et '?')
    ordre_cartes = ["0", "1", "2", "3", "5", "8", "13", "20", "40", "100"]
    votes_tries = sorted(votes, key=lambda c: ordre_cartes.index(c))
    milieu = len(votes_tries) // 2
    # En cas de nombre pair, on retient la carte supérieure (indice milieu)
    return ResultatVote(statut="valide", valeur_retenue=votes_tries[milieu])


# Registre extensible des règles (Open/Closed Principle)
REGLES_DISPONIBLES: dict[str, Callable[[list[str]], ResultatVote]] = {
    "strict": regle_strict,
    "majorite": regle_majorite,
    "mediane": _regle_mediane,
}


def evaluer_votes(votes: list[str], regle: str, tour: int) -> ResultatVote:
    """
        Rôle : Évalue les votes selon la règle spécifiée et le tour actuel pour déterminer si la fonctionnalité est validée ou si un revote est nécessaire.
    
        Paramètres :
        - votes (list[str]) : Liste des votes exprimés par les joueurs.
        - regle (str) : La règle de validation à appliquer ("strict", "majorite", "mediane").
        - tour (int) : Le numéro du tour actuel (1 pour le premier tour, 2 pour le second, etc.).
    
        Valeur de retour :
        - ResultatVote : Objet contenant le statut du vote ("valide" ou "revote") et la valeur retenue si valide.
    
        Décision de la table appliquée :
        - Au tour 1, l'unanimité est exigée quelle que soit la règle choisie (lignes 1 et 4 de R2.md).
        - Si un joueur joue la carte "?", un revote est déclenché après discussion (ligne 7 de R2.md).
    """
    if not votes:
        raise ValueError("La liste de votes ne peut pas être vide.")

    # Si un joueur joue '?' ou 'cafe', on interrompt pour discuter et revoter
    if "?" in votes or "cafe" in votes:
        return ResultatVote(statut="revote")

    # Règle métier : le premier tour se joue toujours à l'unanimité (strict)
    if tour == 1:
        return regle_strict(votes)

    if regle not in REGLES_DISPONIBLES:
        raise ValueError(f"Règle inconnue : {regle}")

    return REGLES_DISPONIBLES[regle](votes)