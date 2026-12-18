import sys
from src.models import Backlog, SessionPoker
from src.cli import (
    afficher_revelation,
    choisir_regle,
    saisir_joueurs,
    saisir_vote_masque,
)

from src.persistence import exporter_backlog_json
from src.rules import evaluer_votes


def main() -> None:
    joueurs = saisir_joueurs()
    session = SessionPoker(joueurs)
    regle = choisir_regle()

    try:
        backlog = Backlog.charger_depuis_fichier("exemples/backlog.json")
    except Exception as err:
        print(f"Erreur lors du chargement du backlog : {err}", file=sys.stderr)
        sys.exit(1)

    print(f"\nProjet actif : {backlog.projet}")

    fonctionnalites_estimees = []

    for feature in backlog.fonctionnalites:
        tour = 1
        while True:
            session.reinitialiser_votes()
            print(f"\n--- Fonctionnalité [{feature.id}] : {feature.titre} (Tour {tour}) ---")

            for joueur in session.joueurs:
                carte = saisir_vote_masque(joueur)
                session.enregistrer_vote(joueur, carte)

            afficher_revelation(session.votes_courants, feature, tour)

            votes_liste = list(session.votes_courants.values())
            resultat = evaluer_votes(votes_liste, regle, tour)

            if resultat.statut == "valide":
                print(f"Fonctionnalité [{feature.id}] validée avec l'estimation : {resultat.valeur_retenue}")
                fonctionnalites_estimees.append({
                    "id": feature.id,
                    "titre": feature.titre,
                    "estimation": resultat.valeur_retenue
                })
                break

            print("🔄 Pas de consensus (revote nécessaire). Discutez puis revotez !")
            tour += 1


    # Exporter le backlog estimé
    fichier_export = exporter_backlog_json(
        projet=backlog.projet,
        regle=regle,
        fonctionnalites_estimees=fonctionnalites_estimees,
        chemin="export_backlog.json"
    )
    print(f"Backlog estimé exporté dans {fichier_export}")

if __name__ == "__main__":
    main()