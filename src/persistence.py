import json
from pathlib import Path
from typing import Any

def sauvegarder_partie(
    projet: str,
    regle: str,
    joueurs: list[str],
    fonctionnalites_estimees: list[dict[str, Any]],
    index_courant: int,
    backlog_fonctionnalites: list[dict[str, str]],
    chemin: str = "sauvegarde.json",
) -> Path:
    """
    Rôle : Sauvegarde l'état complet de la session en cours dans un fichier JSON (carte 'cafe').

    Paramètres :
    - projet (str) : Nom du projet en cours.
    - regle (str) : Règle de validation choisie ("strict", "majorite", "mediane").
    - joueurs (list[str]) : Liste des pseudos des joueurs.
    - fonctionnalites_estimees (list[dict[str, Any]]) : Fonctionnalités déjà validées avec leur estimation.
    - index_courant (int) : Index de la fonctionnalité en cours dans le backlog.
    - backlog_fonctionnalites (list[dict[str, str]]) : Liste complète des fonctionnalités du backlog (id, titre).
    - chemin (str) : Chemin du fichier JSON de sauvegarde (par défaut "sauvegarde.json").

    Valeur de retour :
    - Path : Chemin du fichier JSON créé.
    """
    etat = {
        "projet": projet,
        "regle": regle,
        "joueurs": joueurs,
        "index_courant": index_courant,
        "backlog": backlog_fonctionnalites,
        "fonctionnalites_estimees": fonctionnalites_estimees,
    }
    fichier = Path(chemin)
    fichier.write_text(
        json.dumps(etat, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    return fichier

def charger_partie(chemin: str = "sauvegarde.json") -> dict[str, Any]:
    """
    Rôle : Recharge l'état complet d'une session sauvegardée depuis un fichier JSON.

    Paramètres :
    - chemin (str) : Chemin du fichier JSON de sauvegarde (par défaut "sauvegarde.json").

    Valeur de retour :
    - dict[str, Any] : Dictionnaire contenant projet, regle, joueurs, index_courant, backlog et fonctionnalites_estimees.
    """
    fichier = Path(chemin)
    if not fichier.is_file():
        raise FileNotFoundError(f"Sauvegarde introuvable : {chemin}")

    return json.loads(fichier.read_text(encoding="utf-8"))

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