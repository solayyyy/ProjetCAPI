from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class ResultatVote:
    statut: str  # "valide" ou "revote"
    valeur_retenue: Optional[str] = None


def evaluer_votes(votes: list[str], regle: str, tour: int) -> ResultatVote:
    raise NotImplementedError("Le moteur de règles n'est pas encore codé.")