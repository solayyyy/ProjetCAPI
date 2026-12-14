from collections import Counter
from dataclasses import dataclass
from typing import Callable, Optional


@dataclass(frozen=True)
class ResultatVote:
    statut: str  # "valide" ou "revote"
    valeur_retenue: Optional[str] = None


def _regle_strict(votes: list[str]) -> ResultatVote:
    if len(set(votes)) == 1:
        return ResultatVote(statut="valide", valeur_retenue=votes[0])
    return ResultatVote(statut="revote")


def _regle_majorite(votes: list[str]) -> ResultatVote:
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
    "strict": _regle_strict,
    "majorite": _regle_majorite,
    "mediane": _regle_mediane,
}


def evaluer_votes(votes: list[str], regle: str, tour: int) -> ResultatVote:
    if not votes:
        raise ValueError("La liste de votes ne peut pas être vide.")

    # Si un joueur joue '?' ou 'cafe', on interrompt pour discuter et revoter
    if "?" in votes or "cafe" in votes:
        return ResultatVote(statut="revote")

    # Règle métier : le premier tour se joue toujours à l'unanimité (strict)
    if tour == 1:
        return _regle_strict(votes)

    if regle not in REGLES_DISPONIBLES:
        raise ValueError(f"Règle inconnue : {regle}")

    return REGLES_DISPONIBLES[regle](votes)