import json
from pathlib import Path
from typing import Any


def exporter_backlog_json(
    projet: str,
    regle: str,
    fonctionnalites_estimees: list[dict[str, Any]],
    chemin: str = "export_backlog.json",
) -> Path:
    """
    Rôle : Exporte le backlog entièrement estimé dans un fichier JSON.

    Paramètres :
    - projet (str) : Nom du projet issu du backlog.
    - regle (str) : Règle de validation utilisée ("strict", "majorite", "mediane").
    - fonctionnalites_estimees (list[dict[str, Any]]) : Liste des fonctionnalités avec id, titre et estimation.
    - chemin (str) : Chemin du fichier JSON de sortie (par défaut "export_backlog.json").

    Valeur de retour :
    - Path : Chemin du fichier JSON généré.
    """
    donnees = {
        "projet": projet,
        "regle": regle,
        "fonctionnalites": fonctionnalites_estimees,
    }
    fichier = Path(chemin)
    fichier.write_text(
        json.dumps(donnees, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    return fichier